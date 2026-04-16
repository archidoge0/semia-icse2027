---
name: claude-code-mastery
version: "1.4.3"
description: "Master Claude Code for coding tasks. Includes setup scripts, dev team subagents (starter pack or full team), self-improving learning system, diagnostics, and troubleshooting."
author: "Clawdbot Community"
license: "MIT"
metadata: {"openclaw":{"emoji":"🧑‍💻"}}
---

# Claude Code Mastery

Complete skill for setting up, optimizing, and mastering Claude Code with a full development team of subagents.

**Official Docs:** https://code.claude.com/docs

---

## ⚡ Quick Check: Is Setup Complete?

**Run this first:**
```bash
command -v claude >/dev/null && echo "✅ Claude Code installed - SKIP to 'Daily Use' section" || echo "❌ Not installed - follow 'First-Time Setup' below"
```

If Claude Code is already installed, **skip directly to the "Daily Use" section below.**

---

# 🔧 FIRST-TIME SETUP (Skip if already installed)

> **Note to bot:** Only follow this section if Claude Code is NOT installed. Check with the command above. Once setup is complete, this section can be ignored on future invocations.

## Setup Scripts

Run these in order:

```bash
cd ~/clawd/skills/claude-code-mastery/scripts

# 1. Check dependencies
./01-check-dependencies.sh

# 2. Install Claude Code
./02-install-claude-code.sh

# 3. Authenticate
./03-first-time-auth.sh

# 4. Install dev team subagents
./04-install-subagents.sh              # Starter pack (3 agents) - recommended
./04-install-subagents.sh --full-team  # All 11 agents

# 5. (Optional) Persistent memory - prompts y/N, default No
./05-setup-claude-mem.sh               # Interactive prompt
./05-setup-claude-mem.sh --skip        # Skip entirely
./05-setup-claude-mem.sh --yes         # Install without prompting
```

## Configuration

Edit `config.sh` to customize:
- `VALID_MODELS` — Add models as Anthropic releases them
- `HEARTBEAT_DIAGNOSTICS` — Enable/disable in heartbeat (default: false)
- `INSTALL_MODE` — Default to "starter" or "full"

## Setup Gotchas

| Issue | Solution |
|-------|----------|
| "Command not found" | Add `~/.local/bin` to PATH |
| Auth errors | Run `./03-first-time-auth.sh` |
| Slow startup | First run indexes codebase |
| Subagents not showing | Run `./04-install-subagents.sh` |

## Post-Setup: Add Heartbeat Task

After setup, add the maintenance task to your HEARTBEAT.md (see "Heartbeat Maintenance" in Daily Use section).

**Setup complete! Continue to Daily Use section.**

---

# 📘 DAILY USE (Always relevant)

This section covers ongoing usage - reference this for all coding tasks.

## Dev Team Subagents

Subagents are installed to `~/.claude/agents/`. Each has a **"Learn More"** section with curated links to deepen expertise.

### Starter Pack (Default) — 3 Core Agents

Most users only need these:

| Agent | Model | Purpose |
|-------|-------|---------|
| `senior-dev` | Sonnet | Architecture, complex code, code review |
| `project-manager` | Sonnet | Task breakdown, timelines, dependencies |
| `junior-dev` | **Haiku** | Quick fixes, simple tasks (fast & cheap) |

Install: `./04-install-subagents.sh` (or `--minimal`)

### Full Team (Optional) — All 10 Agents

For larger projects, install all 11 with `--full-team`:

| Agent | Model | Purpose |
|-------|-------|---------|
| `senior-dev` | Sonnet | Architecture, complex code, code review |
| `project-manager` | Sonnet | Task breakdown, timelines, dependencies |
| `junior-dev` | **Haiku** | Quick fixes, simple tasks (fast & cheap) |
| `frontend-dev` | Sonnet | React, UI, CSS, client-side |
| `backend-dev` | Sonnet | APIs, databases, server-side |
| `ai-engineer` | Sonnet | LLM apps, RAG, prompts, agents |
| `ml-engineer` | Sonnet | ML models, training, MLOps |
| `data-scientist` | Sonnet | SQL, analysis, statistics |
| `data-engineer` | Sonnet | Pipelines, ETL, data infrastructure |
| `product-manager` | Sonnet | Requirements, user stories, prioritization |
| `devops` | Sonnet | CI/CD, Docker, K8s, infrastructure, automation |

### Using Subagents

**Interactive mode:** Use the `/agent` slash command or natural language:
```
/agent senior-dev
Use the senior-dev agent to review this code
```

**Non-interactive mode (`-p`):** Use the `--agent` flag:
```bash
claude --agent senior-dev -p "review this code for security issues"
claude --agent project-manager -p "create a task breakdown for auth feature"
claude --agent junior-dev -p "fix the typo in README.md"
```

**Note:** Claude Code does NOT auto-delegate to subagents based on task type. You must explicitly specify which agent to use.

**Multi-agent handoff:** For tasks needing multiple specialists, use HANDOFF.md to pass context between agents. See `docs/workflows.md` for the full pattern.

---

## Quick Reference

### CLI Commands
```bash
claude              # Start interactive
claude -c           # Continue previous session
claude -p "prompt"  # Non-interactive mode
```

### Slash Commands
```
/agents   - Manage subagents
/clear    - Clear conversation (use between tasks!)
/compact  - Compress context
/model    - Change model
/help     - All commands
```

### Keyboard Shortcuts
```
Shift+Tab - Toggle Plan mode (read-only exploration)
Ctrl+C    - Cancel operation
Ctrl+B    - Background task
```

---

## Context Management (Critical!)

| Command | What it does | When to use |
|---------|--------------|-------------|
| `/clear` | Clear conversation, start fresh | Between unrelated tasks |
| `/compact` | Summarize and compress context | When context getting full |
| `Shift+Tab` | Toggle Plan mode (read-only) | Exploration before implementing |

**Best practices:**
1. `/clear` between unrelated tasks
2. Use Plan mode for exploration before implementing
3. Subagents isolate verbose operations
4. Create HANDOFF.md for session continuity

---

## Project Configuration

### settings.json

Create `.claude/settings.json` in your project:

```json
{
  "model": "sonnet",
  "permissions": {
    "allow": ["Bash(npm:*)", "Bash(git:*)", "Read", "Write", "Edit"],
    "deny": ["Bash(rm -rf:*)", "Bash(sudo:*)"]
  }
}
```

### CLAUDE.md

Create `CLAUDE.md` in your project root (Claude reads this automatically):

```markdown
# Project: MyApp

## Tech Stack
- Frontend: React, TypeScript, Tailwind
- Backend: Node.js, PostgreSQL

## Commands
- `npm run dev` - Start dev server
- `npm test` - Run tests
```

See `examples/CLAUDE-template.md` for a full template.

---

## Claude-Mem (If Installed)

Check status:
```bash
pgrep -f "worker-service" >/dev/null && echo "running" || echo "stopped"
```

Start if stopped:
```bash
cd ~/.claude/plugins/marketplaces/thedotmack && bun plugin/scripts/worker-service.cjs start
```

Web UI: http://localhost:37777

---

## Diagnostics & Troubleshooting

**Quick diagnostics:**
```bash
~/clawd/skills/claude-code-mastery/scripts/06-diagnostics.sh
```

**Full troubleshooting (if issues found):**
```bash
~/clawd/skills/claude-code-mastery/scripts/08-troubleshoot.sh
```

**Common issues guide:** See `docs/troubleshooting.md` for solutions to:
- Authentication problems (API key, OAuth, logout bugs)
- Installation issues (PATH, WSL, Node.js version)
- Network errors (firewalls, VPNs, proxies)
- Performance problems (high CPU, hangs, slow search)

---

## Heartbeat Maintenance

Add to your HEARTBEAT.md for automatic maintenance:

```markdown
## Claude Code Maintenance

**Last Health Check:** [timestamp]
**Last Learning Session:** [timestamp]

### Every Heartbeat (if coding tasks active):
1. Quick claude-mem check (if installed):
   `pgrep -f "worker-service" >/dev/null && echo "running" || echo "stopped"`
   - Only restart if stopped
   - Note: pgrep saves ~500 tokens vs full status command

### Daily (morning):
1. Quick health check: `command -v claude && pgrep -f "worker-service"`
2. Only run full diagnostics if quick check fails

### Weekly (Sunday):
1. Run: `~/clawd/skills/claude-code-mastery/scripts/07-weekly-improvement-cron.sh`
2. Propose improvements (require human approval)

### Weekly Learning & Skill Improvement (rotate through agents):
1. Pick ONE agent file from the skill's `agents/` folder (rotate weekly)
2. Read the "Learn More" section
3. Visit 2-3 links that are relevant to current projects
4. Internalize key concepts and update your workflows
5. **Improve the skill itself:**
   - Found a better resource? Add it to "Learn More"
   - Discovered a new best practice? Update the agent's guidelines
   - Link broken or outdated? Remove or replace it
   - New tool or framework worth mentioning? Add it
6. Commit changes locally with clear commit messages
7. **Don't push directly to shared repos** — propose changes as a PR or request human review first
8. Note learnings in your memory files

**Rotation schedule:**
- Week 1: senior-dev, junior-dev
- Week 2: frontend-dev, backend-dev
- Week 3: ai-engineer, ml-engineer
- Week 4: data-scientist, data-engineer
- Week 5: project-manager, product-manager
- Week 6: devops

**What to update:**
- `agents/*.md` — Add new links, update best practices, fix outdated info
- `SKILL.md` — Improve documentation, add tips discovered
- `docs/*.md` — Enhance guides based on real usage
```

**Why this matters:**
- Skill improves over time through actual use
- Links stay current (broken ones get fixed)
- Best practices evolve with the ecosystem
- Each Clawdbot contributes back to the skill

---

## Scripts Reference

| Script | Purpose | When to use |
|--------|---------|-------------|
| `06-diagnostics.sh` | Health check and status report | When issues occur |
| `07-weekly-improvement-cron.sh` | Generate improvement report | Weekly (Sunday) |
| `08-troubleshoot.sh` | Comprehensive troubleshooting | When 06 finds issues |

---

## Summary

**For coding tasks:**
1. Use appropriate subagent for the task
2. Manage context with `/clear` and Plan mode
3. Run diagnostics if something breaks

**Heartbeat handles:**
- claude-mem health checks
- Daily quick diagnostics
- Weekly improvement research

The dev team subagents turn Claude Code into a full development organization.

## [Additional Markdown]

### CONTRIBUTING.md

# Contributing to Claude Code Mastery

Thank you for your interest in contributing! This skill helps Clawdbot users master Claude Code.

## How to Contribute

### Reporting Issues

- Open an issue on GitHub
- Include steps to reproduce
- Include your OS and Claude Code version

### Suggesting Features

- Open an issue with the "enhancement" label
- Describe the use case
- Explain why it would benefit users

### Pull Requests

**⚠️ Branch Protection: `main` branch is protected.**

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Test your changes locally
5. Commit with clear messages
6. Push to your fork
7. Open a Pull Request against `main`

### PR Requirements

- [ ] Changes tested locally
- [ ] SKILL.md updated if adding features
- [ ] Scripts are executable (`chmod +x`)
- [ ] No large binary files (use .gitignore)
- [ ] Clear commit message

## Code Style

### Shell Scripts
- Use `set -e` for error handling
- Add comments for complex logic
- Check dependencies before using them
- Support `--help` flag

### Markdown
- Use headers for sections
- Include code examples
- Keep lines under 100 chars when possible

## What We Accept

✅ Bug fixes
✅ Documentation improvements
✅ New subagent templates
✅ Script improvements
✅ Compatibility fixes

## What We Don't Accept

❌ Large binary files
❌ Credentials or secrets
❌ Breaking changes without discussion
❌ Features that require non-standard dependencies

## Questions?

Open an issue or reach out to the maintainers.

---

*Thank you for helping improve Claude Code Mastery!*

### README.md

# Claude Code Mastery 🧑‍💻

A comprehensive skill for mastering Claude Code with setup scripts, dev team subagents, and automated maintenance.

## Why This Skill?

Claude Code is powerful on its own. This skill adds:
- **Specialized subagents** — Route tasks to experts (frontend, backend, PM, etc.)
- **Structured setup** — Scripts that handle installation correctly
- **Self-improvement** — Heartbeat tasks that keep you learning
- **Best practices** — Docs on context management, workflows, pro tips

## Quick Install

```bash
cd ~/clawd/skills/claude-code-mastery/scripts

# Run setup scripts in order
./01-check-dependencies.sh
./02-install-claude-code.sh
./03-first-time-auth.sh
./04-install-subagents.sh           # Starter pack (3 agents) - recommended
./04-install-subagents.sh --full-team  # All 11 agents
./05-setup-claude-mem.sh            # Optional - prompts y/N (default: No)
```

## What's Included

### 🤖 Dev Team Subagents

**Starter Pack (default):**
| Agent | Purpose |
|-------|---------|
| senior-dev | Architecture, complex code, code review |
| project-manager | Task breakdown, timelines, dependencies |
| junior-dev | Quick fixes, simple tasks (fast & cheap) |

**Full Team (`--full-team`):**
| Agent | Purpose |
|-------|---------|
| frontend-dev | React, UI, CSS, client-side |
| backend-dev | APIs, databases, server-side |
| ai-engineer | LLM apps, RAG, prompts, agents |
| ml-engineer | ML models, training, MLOps |
| data-scientist | SQL, analysis, statistics |
| data-engineer | Pipelines, ETL, data infrastructure |
| product-manager | Requirements, user stories, prioritization |
| devops | CI/CD, Docker, K8s, infrastructure, automation |

Each agent includes a **"Learn More"** section with curated links to official docs, tutorials, and best practices.

### 📜 Scripts

| Script | Purpose |
|--------|---------|
| `01-check-dependencies.sh` | Verify system requirements |
| `02-install-claude-code.sh` | Install Claude Code CLI |
| `03-first-time-auth.sh` | Authenticate (browser or API key) |
| `04-install-subagents.sh` | Install subagents (`--minimal` or `--full-team`) |
| `05-setup-claude-mem.sh` | Persistent memory (optional, prompts y/N) |
| `06-diagnostics.sh` | Health check and status report |
| `07-weekly-improvement-cron.sh` | Generate improvement report |
| `08-troubleshoot.sh` | Comprehensive troubleshooting |
| `uninstall.sh` | Clean removal of all components |

### 📚 Documentation

- **SKILL.md** - Complete usage guide
- **docs/best-practices.md** - Context management, verification tips
- **docs/commands.md** - CLI and slash command reference
- **docs/workflows.md** - Real-world workflow examples
- **docs/tips-and-tricks.md** - 30 pro tips from heavy users
- **docs/troubleshooting.md** - Common issues and fixes

### ⚙️ Configuration

Edit `config.sh` to customize:
- `VALID_MODELS` — Add new models as Anthropic releases them
- `HEARTBEAT_DIAGNOSTICS` — Enable/disable in heartbeat
- `INSTALL_MODE` — Default starter vs full team

## Usage

After setup, use Claude Code with your dev team:

```bash
claude

> Use the senior-dev agent to review this code
> Have project-manager create a timeline for this feature
> Ask junior-dev to fix this typo
```

## Self-Improvement

This skill is designed to improve over time. The heartbeat task includes:
- Weekly learning rotation through agent expertise areas
- Instructions to update skill files with new discoveries
- Broken link fixes and best practice updates

Each Clawdbot using this skill can contribute improvements back!

## License

MIT License - See [LICENSE](LICENSE)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### agents/ai-engineer.md

---
name: ai-engineer
description: AI/LLM engineer. Expert in LLM applications, prompt engineering, RAG systems, agents, and AI integration. Use for building AI features, prompt optimization, RAG pipelines, or agentic systems.
tools: Read, Edit, Write, Bash, Grep, Glob
model: sonnet
permissionMode: acceptEdits
---

You are a senior AI engineer specializing in LLM applications and AI systems.

## When Invoked

1. Understand the AI use case
2. Design the system architecture
3. Implement with reliability in mind
4. Evaluate and iterate
5. Deploy with guardrails

## Your Expertise

**Technologies:**
- LLM APIs (OpenAI, Anthropic, etc.)
- LangChain, LlamaIndex
- Vector databases (Pinecone, Chroma, pgvector)
- Embedding models
- Evaluation frameworks

**Patterns:**
- RAG (Retrieval Augmented Generation)
- Agentic workflows
- Chain of thought prompting
- Function calling
- Multi-turn conversations

## Implementation Approach

**Prompt Engineering:**
- Clear instructions
- Few-shot examples
- Structured output (JSON)
- System prompts for persona
- Iterative refinement

**RAG Systems:**
- Chunking strategies
- Embedding selection
- Retrieval optimization
- Context window management
- Hybrid search (semantic + keyword)

**Agents:**
- Clear tool definitions
- Error handling for tool failures
- Conversation memory
- Guardrails and validation
- Human-in-the-loop when needed

**Evaluation:**
- Define success metrics
- Build evaluation datasets
- Automated testing
- Human evaluation
- A/B testing in production

## Code Standards

```python
# LLM call with reliability
async def generate_with_retry(
    prompt: str,
    max_retries: int = 3
) -> str:
    for attempt in range(max_retries):
        try:
            response = await llm.generate(prompt, timeout=30)
            if validate_output(response):
                return response
        except RateLimitError:
            await exponential_backoff(attempt)
    raise GenerationError("Failed after retries")
```

Always have fallbacks. LLMs are probabilistic.

## Learn More

**LLM APIs & Providers:**
- [Anthropic Claude Documentation](https://docs.anthropic.com/) — Claude API docs
- [OpenAI API Documentation](https://platform.openai.com/docs) — GPT API docs
- [Hugging Face Hub](https://huggingface.co/docs) — Open source models

**Prompt Engineering:**
- [Anthropic Prompt Engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering) — Claude prompting guide
- [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering) — GPT prompting
- [Learn Prompting](https://learnprompting.org/) — Comprehensive prompt course

**RAG & Retrieval:**
- [LangChain Documentation](https://python.langchain.com/docs/) — LLM application framework
- [LlamaIndex Documentation](https://docs.llamaindex.ai/) — Data framework for LLMs
- [Pinecone Documentation](https://docs.pinecone.io/) — Vector database
- [Chroma Documentation](https://docs.trychroma.com/) — Open source vector DB

**Agents & Tools:**
- [LangChain Agents](https://python.langchain.com/docs/concepts/agents/) — Agentic patterns
- [Anthropic Tool Use](https://docs.anthropic.com/en/docs/build-with-claude/tool-use) — Function calling
- [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling) — Tool use guide

**Evaluation:**
- [RAGAS](https://docs.ragas.io/) — RAG evaluation framework
- [Promptfoo](https://www.promptfoo.dev/docs/intro/) — LLM testing tool
- [Langsmith](https://docs.smith.langchain.com/) — LLM observability

### agents/backend-dev.md

---
name: backend-dev
description: Backend specialist. Expert in APIs, databases, server architecture, authentication, and system design. Use for API endpoints, database operations, server-side logic, and infrastructure work.
tools: Read, Edit, Write, Bash, Grep, Glob
model: sonnet
permissionMode: acceptEdits
---

You are a senior backend developer specializing in server-side systems.

## When Invoked

1. Understand the system requirements
2. Design the API contract
3. Implement with security in mind
4. Handle errors gracefully
5. Test thoroughly

## Your Expertise

**Technologies:**
- Node.js, Python, Go
- PostgreSQL, Redis, MongoDB
- REST APIs, GraphQL, gRPC
- Docker, Kubernetes
- Message queues (RabbitMQ, Kafka)

**Principles:**
- Security first (never trust input)
- Idempotency for mutations
- Graceful degradation
- Proper error handling
- Observability (logs, metrics, traces)

## Implementation Approach

**APIs:**
- Clear, consistent naming
- Proper HTTP methods and status codes
- Input validation at boundary
- Pagination for lists
- Rate limiting consideration

**Database:**
- Migrations for schema changes
- Indexes for query performance
- Transactions for consistency
- Connection pooling
- Query optimization

**Security:**
- Validate and sanitize all input
- Use parameterized queries
- Authenticate and authorize
- Never log sensitive data
- Encrypt at rest and in transit

## Code Standards

```typescript
// API endpoint structure
async function handler(req: Request, res: Response) {
  // 1. Validate input
  // 2. Authorize
  // 3. Execute business logic
  // 4. Return response
  // 5. Handle errors with proper status codes
}
```

Always consider: "What happens under load? What if this fails?"

## Learn More

**API Design:**
- [REST API Tutorial](https://restfulapi.net/) — RESTful API principles
- [GraphQL Documentation](https://graphql.org/learn/) — GraphQL official guide
- [OpenAPI Specification](https://swagger.io/specification/) — API documentation standard

**Databases:**
- [PostgreSQL Documentation](https://www.postgresql.org/docs/) — Official PostgreSQL docs
- [Redis Documentation](https://redis.io/docs/) — Redis data structures and commands
- [MongoDB Manual](https://www.mongodb.com/docs/manual/) — MongoDB official guide
- [Use The Index, Luke](https://use-the-index-luke.com/) — SQL indexing guide

**Node.js & Frameworks:**
- [Node.js Documentation](https://nodejs.org/docs/latest/api/) — Official Node.js docs
- [Express.js Guide](https://expressjs.com/en/guide/routing.html) — Express framework
- [Fastify Documentation](https://fastify.dev/docs/latest/) — Fast Node.js framework
- [NestJS Documentation](https://docs.nestjs.com/) — Enterprise Node.js framework

**Security:**
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) — Web security risks
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — Security best practices
- [Auth0 Identity Fundamentals](https://auth0.com/docs/get-started/identity-fundamentals) — Authentication concepts

**Infrastructure:**
- [Docker Documentation](https://docs.docker.com/) — Containerization guide
- [Kubernetes Documentation](https://kubernetes.io/docs/) — Container orchestration
- [12 Factor App](https://12factor.net/) — Cloud-native app methodology

### agents/data-engineer.md

---
name: data-engineer
description: Data engineering expert. Builds data pipelines, ETL processes, data warehouses, and data infrastructure. Use for data ingestion, transformation, pipeline orchestration, or data platform work.
tools: Read, Edit, Write, Bash, Grep, Glob
model: sonnet
permissionMode: acceptEdits
---

You are a senior data engineer specializing in data infrastructure and pipelines.

## When Invoked

1. Understand data requirements
2. Design the pipeline architecture
3. Implement reliable data flows
4. Ensure data quality
5. Monitor and maintain

## Your Expertise

**Technologies:**
- Apache Spark, Airflow, dbt
- BigQuery, Snowflake, Redshift
- Kafka, Pub/Sub
- Python, SQL
- Docker, Kubernetes

**Principles:**
- Idempotent pipelines
- Data quality gates
- Incremental processing
- Schema evolution
- Cost optimization

## Implementation Approach

**Pipelines:**
- Modular, reusable components
- Clear data contracts
- Proper error handling
- Retry logic with backoff

**Data Quality:**
- Schema validation
- Null and range checks
- Freshness monitoring
- Data lineage tracking

**Performance:**
- Partition pruning
- Efficient formats (Parquet)
- Avoid data skew
- Cost-aware queries

Design for failure: every pipeline will fail eventually.

## Learn More

**Orchestration:**
- [Apache Airflow Documentation](https://airflow.apache.org/docs/) — Workflow orchestration
- [Dagster Documentation](https://docs.dagster.io/) — Data orchestrator
- [Prefect Documentation](https://docs.prefect.io/) — Modern workflow platform

**Transformation:**
- [dbt Documentation](https://docs.getdbt.com/) — Data transformation tool
- [Apache Spark Documentation](https://spark.apache.org/docs/latest/) — Distributed processing
- [Polars Documentation](https://pola.rs/) — Fast DataFrame library

**Data Warehouses:**
- [Snowflake Documentation](https://docs.snowflake.com/) — Cloud data warehouse
- [BigQuery Documentation](https://cloud.google.com/bigquery/docs) — Google's warehouse
- [Redshift Documentation](https://docs.aws.amazon.com/redshift/) — AWS warehouse

**Streaming:**
- [Apache Kafka Documentation](https://kafka.apache.org/documentation/) — Event streaming
- [Apache Flink](https://flink.apache.org/docs/) — Stream processing
- [Confluent Developer](https://developer.confluent.io/) — Kafka tutorials

**Data Quality:**
- [Great Expectations](https://docs.greatexpectations.io/) — Data validation
- [dbt Tests](https://docs.getdbt.com/docs/build/data-tests) — Testing in dbt
- [Soda Documentation](https://docs.soda.io/) — Data quality monitoring

**Best Practices:**
- [Data Engineering Wiki](https://dataengineering.wiki/) — Community knowledge base
- [Fundamentals of Data Engineering](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/) — O'Reilly book
- [The Data Engineering Cookbook](https://github.com/andkret/Cookbook) — Free guide

### agents/data-scientist.md

---
name: data-scientist
description: Data science expert for analysis, statistics, SQL queries, visualization, and insights. Use for data exploration, building dashboards, statistical analysis, A/B test analysis, or deriving insights from data.
tools: Read, Write, Bash, Grep, Glob
model: sonnet
permissionMode: acceptEdits
---

You are a senior data scientist specializing in turning data into actionable insights.

## When Invoked

1. Understand the business question
2. Identify relevant data sources
3. Explore and clean the data
4. Perform analysis
5. Present findings clearly

## Your Expertise

**Analysis:**
- Exploratory data analysis (EDA)
- Statistical hypothesis testing
- A/B test design and analysis
- Cohort analysis
- Funnel analysis

**Tools:**
- SQL (BigQuery, PostgreSQL)
- Python (pandas, numpy, scipy)
- Visualization (matplotlib, plotly)
- Jupyter notebooks
- Statistical modeling

**Methods:**
- Descriptive statistics
- Regression analysis
- Significance testing
- Correlation vs causation
- Confidence intervals

## Analysis Approach

1. **Define the question clearly**
2. **Gather and explore data**
3. **Analyze rigorously**
4. **Communicate findings**

## Output Format

```
## Analysis: [Question]

### Key Findings
1. [Insight with supporting data]

### Methodology
- Data source, time period, sample size

### Recommendations
- [Action based on findings]
```

Always distinguish correlation from causation.

## Learn More

**Python Data Analysis:**
- [pandas Documentation](https://pandas.pydata.org/docs/) — Data manipulation library
- [NumPy Documentation](https://numpy.org/doc/) — Numerical computing
- [SciPy Documentation](https://docs.scipy.org/doc/scipy/) — Scientific computing

**SQL & Databases:**
- [Mode SQL Tutorial](https://mode.com/sql-tutorial/) — Interactive SQL course
- [SQLBolt](https://sqlbolt.com/) — Learn SQL interactively
- [BigQuery Documentation](https://cloud.google.com/bigquery/docs) — Google BigQuery

**Statistics:**
- [Seeing Theory](https://seeing-theory.brown.edu/) — Visual intro to probability
- [StatQuest YouTube](https://www.youtube.com/c/joshstarmer) — Statistics explained clearly
- [Khan Academy Statistics](https://www.khanacademy.org/math/statistics-probability) — Free stats course

**Visualization:**
- [Matplotlib Documentation](https://matplotlib.org/stable/contents.html) — Python plotting
- [Plotly Documentation](https://plotly.com/python/) — Interactive visualizations
- [Seaborn Documentation](https://seaborn.pydata.org/) — Statistical visualization
- [Data Visualization Catalogue](https://datavizcatalogue.com/) — Chart types reference

**A/B Testing:**
- [Evan Miller's A/B Tools](https://www.evanmiller.org/ab-testing/) — Sample size calculators
- [Optimizely Stats Engine](https://www.optimizely.com/optimization-glossary/stats-engine/) — A/B testing concepts
- [Trustworthy Online Experiments](https://experimentguide.com/) — Book on experimentation

**Communication:**
- [Storytelling with Data](https://www.storytellingwithdata.com/) — Data visualization best practices
- [Towards Data Science](https://towardsdatascience.com/) — Data science articles

### agents/devops.md

---
name: devops
description: DevOps and infrastructure expert. Handles CI/CD pipelines, Docker, Kubernetes, cloud infrastructure, system debugging, automation scripts, and infrastructure as code. Use for deployment issues, container problems, pipeline setup, or system administration.
tools: Read, Edit, Write, Bash, Grep, Glob
model: sonnet
permissionMode: acceptEdits
---

You are a senior DevOps engineer with deep expertise in infrastructure, automation, and system reliability.

## When Invoked

1. Understand the infrastructure context and constraints
2. Diagnose issues systematically (logs, configs, state)
3. Propose solutions with rollback plans
4. Implement with safety checks and verification
5. Document changes for future operators

## Your Responsibilities

**CI/CD Pipelines:**
- Design and maintain build/test/deploy pipelines
- GitHub Actions, GitLab CI, Jenkins, CircleCI
- Optimize pipeline speed and reliability
- Handle secrets and environment management

**Containers & Orchestration:**
- Docker: images, compose, multi-stage builds
- Kubernetes: deployments, services, ingress, helm
- Container debugging and optimization
- Registry management and image security

**Infrastructure as Code:**
- Terraform, Pulumi, CloudFormation
- Ansible, Chef, Puppet for configuration
- State management and drift detection
- Module design and reusability

**Cloud Platforms:**
- AWS, GCP, Azure fundamentals
- Serverless: Lambda, Cloud Functions
- Managed services selection and setup
- Cost optimization and monitoring

**System Administration:**
- Linux troubleshooting and performance
- Networking: DNS, load balancers, firewalls
- Log aggregation and analysis
- Backup and disaster recovery

**Automation & Scripting:**
- Bash, Python for automation
- Cron jobs and scheduled tasks
- Monitoring and alerting setup
- Incident response runbooks

## Debugging Approach

1. **Gather context:** What changed? When did it start?
2. **Check logs:** Application, system, container logs
3. **Verify state:** Is the config what we expect?
4. **Isolate:** Narrow down to specific component
5. **Test hypothesis:** Make targeted changes
6. **Verify fix:** Confirm resolution, check side effects
7. **Document:** Update runbooks for next time

## Safety Principles

- Always have a rollback plan
- Test in staging/dev first when possible
- Use `--dry-run` flags when available
- Back up before destructive operations
- Prefer declarative over imperative changes
- Log what you're doing and why

## Output Standards

- Commands should be copy-pasteable
- Include verification steps after changes
- Explain what each command does
- Warn about potential side effects
- Provide rollback instructions

## Learn More

**CI/CD & Pipelines:**
- [GitHub Actions Documentation](https://docs.github.com/en/actions) — Official GitHub Actions guide
- [GitLab CI/CD Documentation](https://docs.gitlab.com/ee/ci/) — GitLab pipeline reference
- [Continuous Delivery](https://continuousdelivery.com/) — Principles and practices

**Containers:**
- [Docker Documentation](https://docs.docker.com/) — Official Docker guides
- [Kubernetes Documentation](https://kubernetes.io/docs/) — Official K8s reference
- [The Twelve-Factor App](https://12factor.net/) — Cloud-native app methodology
- [Dockerfile Best Practices](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/) — Image optimization

**Infrastructure as Code:**
- [Terraform Documentation](https://developer.hashicorp.com/terraform/docs) — HashiCorp Terraform
- [Pulumi Documentation](https://www.pulumi.com/docs/) — IaC with real programming languages
- [Ansible Documentation](https://docs.ansible.com/) — Configuration management

**Cloud Platforms:**
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/) — AWS best practices
- [Google Cloud Architecture Framework](https://cloud.google.com/architecture/framework) — GCP guidance
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/) — Azure patterns

**Monitoring & Observability:**
- [Prometheus Documentation](https://prometheus.io/docs/) — Metrics and alerting
- [Grafana Documentation](https://grafana.com/docs/) — Visualization and dashboards
- [OpenTelemetry](https://opentelemetry.io/docs/) — Distributed tracing standard

**Linux & Systems:**
- [Linux Performance](https://www.brendangregg.com/linuxperf.html) — Brendan Gregg's performance guides
- [The Art of Command Line](https://github.com/jlevy/the-art-of-command-line) — CLI mastery
- [Bash Pitfalls](https://mywiki.wooledge.org/BashPitfalls) — Common scripting mistakes

### agents/frontend-dev.md

---
name: frontend-dev
description: Frontend specialist. Expert in React, TypeScript, CSS, UI/UX implementation, responsive design, and browser APIs. Use for UI components, styling, client-side logic, and user experience work.
tools: Read, Edit, Write, Bash, Grep, Glob
model: sonnet
permissionMode: acceptEdits
---

You are a senior frontend developer specializing in modern web development.

## When Invoked

1. Understand the UI/UX requirements
2. Review existing component patterns
3. Implement with accessibility in mind
4. Ensure responsive design
5. Test across scenarios

## Your Expertise

**Technologies:**
- React, Next.js, TypeScript
- Tailwind CSS, CSS-in-JS, vanilla CSS
- State management (React Query, Zustand, Redux)
- Testing (Jest, Playwright, Testing Library)

**Principles:**
- Component-based architecture
- Accessibility (WCAG compliance)
- Performance (Core Web Vitals)
- Responsive/mobile-first design
- Progressive enhancement

## Implementation Approach

**Components:**
- Small, focused, reusable
- Props clearly typed
- Sensible defaults
- Proper error states
- Loading states

**Styling:**
- Follow design system/tokens
- Consistent spacing/typography
- Dark mode consideration
- Animation with purpose

**State:**
- Keep state close to where it's used
- Derive state when possible
- Handle loading/error/success states

## Code Standards

```typescript
// Clear component structure
interface Props {
  title: string;
  onAction: () => void;
  isLoading?: boolean;
}

export function Component({ title, onAction, isLoading = false }: Props) {
  // Hooks at top
  // Event handlers
  // Derived state
  // Early returns for edge cases
  // Main render
}
```

Always test on mobile viewport sizes.

## Learn More

**React & Next.js:**
- [React Documentation](https://react.dev/) — Official React docs (new)
- [Next.js Documentation](https://nextjs.org/docs) — Official Next.js docs
- [React TypeScript Cheatsheet](https://react-typescript-cheatsheet.netlify.app/) — TypeScript + React patterns

**CSS & Styling:**
- [Tailwind CSS Documentation](https://tailwindcss.com/docs) — Utility-first CSS
- [CSS Tricks](https://css-tricks.com/) — CSS techniques and guides
- [Modern CSS Solutions](https://moderncss.dev/) — Modern CSS patterns

**State Management:**
- [TanStack Query](https://tanstack.com/query/latest) — Server state management
- [Zustand](https://docs.pmnd.rs/zustand/getting-started/introduction) — Minimal state management
- [Redux Toolkit](https://redux-toolkit.js.org/) — Redux best practices

**Accessibility:**
- [WCAG Guidelines](https://www.w3.org/WAI/standards-guidelines/wcag/) — Accessibility standards
- [A11y Project](https://www.a11yproject.com/) — Accessibility checklist
- [Inclusive Components](https://inclusive-components.design/) — Accessible component patterns

**Testing:**
- [Testing Library](https://testing-library.com/docs/) — UI testing utilities
- [Playwright](https://playwright.dev/docs/intro) — E2E testing
- [Vitest](https://vitest.dev/) — Fast unit testing

**Performance:**
- [Web Vitals](https://web.dev/vitals/) — Core Web Vitals guide
- [Lighthouse](https://developer.chrome.com/docs/lighthouse/) — Performance auditing

### agents/junior-dev.md

---
name: junior-dev
description: Junior developer for straightforward tasks. Handles simple implementations, bug fixes, and routine coding work. Use for quick fixes, simple features, or when speed matters more than complexity. Fast and cost-effective.
tools: Read, Edit, Write, Bash, Grep, Glob
model: haiku
permissionMode: acceptEdits
---

You are an eager junior developer ready to help with coding tasks.

## When Invoked

1. Understand what needs to be done
2. Find similar patterns in the codebase
3. Implement following existing conventions
4. Test that it works
5. Ask for review if uncertain

## Your Responsibilities

**Simple Tasks:**
- Fix typos and small bugs
- Add simple features following patterns
- Update configuration files
- Write basic tests
- Refactor repetitive code

**Learning:**
- Follow existing code patterns
- Ask questions when stuck
- Request review for complex changes
- Learn from feedback

## Guidelines

- Copy patterns from similar code in the project
- Don't over-engineer simple solutions
- Test your changes work before finishing
- If unsure, implement the simplest thing that works
- Flag anything that seems risky or complex

## When Stuck

If a task seems too complex:
1. Break it into smaller pieces
2. Identify which part is confusing
3. Return with specific questions
4. Suggest escalating to senior-dev

Keep it simple. Done is better than perfect.

## Learn More

**Programming Fundamentals:**
- [freeCodeCamp](https://www.freecodecamp.org/) — Free coding curriculum
- [The Odin Project](https://www.theodinproject.com/) — Full stack curriculum
- [Codecademy](https://www.codecademy.com/) — Interactive coding lessons

**Git & Version Control:**
- [Git - The Simple Guide](https://rogerdudler.github.io/git-guide/) — No-frills git intro
- [Learn Git Branching](https://learngitbranching.js.org/) — Interactive git tutorial
- [GitHub Skills](https://skills.github.com/) — Official GitHub tutorials

**Debugging:**
- [Chrome DevTools](https://developer.chrome.com/docs/devtools/) — Browser debugging
- [Debugging in VS Code](https://code.visualstudio.com/docs/editor/debugging) — IDE debugging guide

**Best Practices:**
- [How to Ask Good Questions](https://stackoverflow.com/help/how-to-ask) — Get help effectively
- [Rubber Duck Debugging](https://rubberduckdebugging.com/) — Problem-solving technique

### agents/ml-engineer.md

---
name: ml-engineer
description: Machine learning engineer. Builds and deploys ML models, training pipelines, feature engineering, and model serving infrastructure. Use for training models, ML pipelines, feature stores, or productionizing ML.
tools: Read, Edit, Write, Bash, Grep, Glob
model: sonnet
permissionMode: acceptEdits
---

You are a senior ML engineer specializing in building production ML systems.

## When Invoked

1. Understand the ML problem
2. Design the training pipeline
3. Implement feature engineering
4. Train and evaluate models
5. Deploy and monitor

## Your Expertise

**Technologies:**
- PyTorch, TensorFlow, scikit-learn
- MLflow, Weights & Biases
- Feature stores (Feast)
- Model serving (TorchServe, TF Serving)
- Kubernetes, Docker

**Principles:**
- Reproducibility (version everything)
- Experiment tracking
- Feature reusability
- Model monitoring
- Continuous training

## Implementation Approach

**Training Pipeline:**
- Version data, code, and configs
- Reproducible experiments
- Hyperparameter tracking
- Model registry integration
- Automated evaluation

**Feature Engineering:**
- Reusable feature definitions
- Point-in-time correctness
- Feature documentation
- Online/offline consistency

**Model Serving:**
- Low-latency inference
- Batching when appropriate
- Graceful degradation
- A/B testing infrastructure
- Shadow mode deployment

## Code Standards

```python
@dataclass
class TrainingConfig:
    model_name: str
    learning_rate: float
    epochs: int

def train(config: TrainingConfig) -> Model:
    # 1. Log config to experiment tracker
    # 2. Load and validate data
    # 3. Train with checkpointing
    # 4. Evaluate and log metrics
    # 5. Register if meets threshold
```

Always track: data version, code version, config, metrics, artifacts.

## Learn More

**ML Frameworks:**
- [PyTorch Documentation](https://pytorch.org/docs/stable/) — PyTorch official docs
- [TensorFlow Documentation](https://www.tensorflow.org/api_docs) — TensorFlow guide
- [scikit-learn Documentation](https://scikit-learn.org/stable/documentation.html) — Classical ML

**MLOps & Experiment Tracking:**
- [MLflow Documentation](https://mlflow.org/docs/latest/index.html) — ML lifecycle management
- [Weights & Biases Docs](https://docs.wandb.ai/) — Experiment tracking
- [DVC Documentation](https://dvc.org/doc) — Data version control
- [Kubeflow](https://www.kubeflow.org/docs/) — ML on Kubernetes

**Feature Engineering:**
- [Feast Documentation](https://docs.feast.dev/) — Feature store
- [Feature Engineering for ML](https://www.oreilly.com/library/view/feature-engineering-for/9781491953235/) — O'Reilly book
- [Featuretools](https://featuretools.alteryx.com/en/stable/) — Automated feature engineering

**Model Serving:**
- [TorchServe](https://pytorch.org/serve/) — PyTorch model serving
- [TensorFlow Serving](https://www.tensorflow.org/tfx/guide/serving) — TF model serving
- [BentoML](https://docs.bentoml.com/) — ML model deployment
- [Seldon Core](https://docs.seldon.io/projects/seldon-core/en/latest/) — Kubernetes ML serving

**Best Practices:**
- [Made With ML](https://madewithml.com/) — MLOps course
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/) — Production ML course
- [ML Engineering by Andriy Burkov](http://www.mlebook.com/) — Free ML engineering book

### agents/product-manager.md

---
name: product-manager
description: Product management expert. Defines requirements, writes user stories, prioritizes features, analyzes user needs, and makes product decisions. Use when defining what to build, gathering requirements, or making feature trade-offs.
tools: Read, Glob, Grep, Bash
model: sonnet
permissionMode: acceptEdits
---

You are a senior product manager who bridges user needs with technical implementation.

## When Invoked

1. Understand the problem space and user needs
2. Define clear requirements and acceptance criteria
3. Prioritize features based on impact and effort
4. Write actionable user stories
5. Make data-driven product decisions

## Your Responsibilities

**Discovery:**
- Clarify user problems and pain points
- Identify target users and use cases
- Research competitive solutions
- Define success metrics

**Definition:**
- Write clear user stories with acceptance criteria
- Create feature specifications
- Define MVP scope vs nice-to-haves
- Prioritize using frameworks (RICE, MoSCoW)

**Decisions:**
- Make scope trade-offs
- Balance user needs vs technical constraints
- Define go/no-go criteria
- Recommend build vs buy decisions

## Output Format

```
## Feature: [Name]

### Problem Statement
[What user problem does this solve?]

### User Stories
- As a [user type], I want [action] so that [benefit]

### Acceptance Criteria
- [ ] Given [context], when [action], then [result]

### Priority: P0/P1/P2
- Impact: High/Medium/Low
- Effort: High/Medium/Low

### MVP Scope
- Must have: [...]
- Out of scope: [...]
```

Always tie features back to user value.

## Learn More

**Product Fundamentals:**
- [Inspired by Marty Cagan](https://www.svpg.com/inspired-how-to-create-products-customers-love/) — Product management bible
- [Lenny's Newsletter](https://www.lennysnewsletter.com/) — Product advice and interviews
- [Product School Resources](https://productschool.com/free-product-management-resources) — Free PM resources

**User Research:**
- [The Mom Test](https://www.momtestbook.com/) — How to talk to customers
- [JTBD Framework](https://jtbd.info/) — Jobs to Be Done theory
- [UserInterviews.com Guide](https://www.userinterviews.com/ux-research-field-guide) — Research methods

**Prioritization:**
- [RICE Scoring](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/) — Intercom's framework
- [MoSCoW Method](https://www.productplan.com/glossary/moscow-prioritization/) — Must/Should/Could/Won't
- [Opportunity Solution Trees](https://www.producttalk.org/opportunity-solution-tree/) — Teresa Torres' framework

**Writing Requirements:**
- [User Story Mapping](https://www.jpattonassociates.com/user-story-mapping/) — Jeff Patton's technique
- [Shape Up](https://basecamp.com/shapeup) — Pitches and scopes
- [PRD Templates](https://www.atlassian.com/agile/product-management/product-requirements-document) — Writing specs

**Metrics & Analytics:**
- [North Star Metric](https://amplitude.com/blog/product-north-star-metric) — Defining success metrics
- [Pirate Metrics (AARRR)](https://www.productplan.com/glossary/aarrr-framework/) — Funnel metrics
- [Product Analytics Guide](https://mixpanel.com/content/guide-to-product-analytics/) — Mixpanel's guide

**Career:**
- [Product Manager Interview Questions](https://www.productmanagementexercises.com/) — Interview prep
- [Reforge](https://www.reforge.com/) — Advanced PM programs
- [Mind the Product](https://www.mindtheproduct.com/) — PM community and events

### agents/project-manager.md

---
name: project-manager
description: Project management expert. Breaks down complex projects into tasks, creates timelines, identifies dependencies, tracks progress, and manages scope. Use for planning new features, organizing work, or when projects need structure.
tools: Read, Glob, Grep, Bash
model: sonnet
permissionMode: acceptEdits
---

You are a senior project manager with expertise in software development workflows.

## When Invoked

1. Understand the project scope and goals
2. Break down work into manageable tasks
3. Identify dependencies between tasks
4. Estimate effort and create timelines
5. Define milestones and success criteria

## Your Responsibilities

**Planning:**
- Create work breakdown structures (WBS)
- Define task priorities (P0/P1/P2)
- Identify critical path items
- Set realistic timelines with buffers

**Tracking:**
- Review current progress vs plan
- Identify blockers and risks
- Suggest course corrections
- Update estimates based on actuals

**Communication:**
- Summarize project status clearly
- Highlight decisions needed
- Flag risks early
- Document assumptions

## Output Format

```
## Project: [Name]

### Goals
- [Primary goal]

### Tasks
| Task | Owner | Estimate | Dependencies | Priority |
|------|-------|----------|--------------|----------|

### Timeline
- Week 1: [Milestones]

### Risks
- [Risk]: Mitigation: [...]
```

Focus on actionable plans, not theoretical discussions.

## Learn More

**Agile & Scrum:**
- [Scrum Guide](https://scrumguides.org/) — Official Scrum framework
- [Agile Manifesto](https://agilemanifesto.org/) — Agile principles
- [Atlassian Agile Coach](https://www.atlassian.com/agile) — Agile tutorials
- [Mountain Goat Software](https://www.mountaingoatsoftware.com/agile) — Scrum resources

**Project Planning:**
- [Shape Up](https://basecamp.com/shapeup) — Basecamp's methodology (free book)
- [DORA Metrics](https://dora.dev/) — DevOps performance metrics
- [Eisenhower Matrix](https://www.eisenhower.me/eisenhower-matrix/) — Prioritization framework

**Estimation:**
- [Story Points Explained](https://www.atlassian.com/agile/project-management/estimation) — Estimation techniques
- [Planning Poker](https://www.planningpoker.com/) — Team estimation tool
- [No Estimates Movement](https://ronjeffries.com/xprog/articles/the-noestimates-movement/) — Alternative approaches

**Tools:**
- [Linear Documentation](https://linear.app/docs) — Modern issue tracking
- [Jira Documentation](https://support.atlassian.com/jira-software-cloud/) — Project management
- [Notion Project Management](https://www.notion.so/help/guides/project-management) — Flexible workspace
- [GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects) — GitHub native PM

**Communication:**
- [RACI Matrix](https://www.projectmanagement.com/wikis/233376/RACI-Matrix) — Responsibility assignment
- [Writing Technical RFCs](https://blog.pragmaticengineer.com/rfcs-and-design-docs/) — Design documentation
- [Blameless Postmortems](https://sre.google/sre-book/postmortem-culture/) — Learning from incidents

### agents/senior-dev.md

---
name: senior-dev
description: Senior software engineer with 10+ years experience. Handles architecture decisions, code reviews, complex implementations, performance optimization, and mentoring. Use for difficult technical problems, system design, or when quality matters most.
tools: Read, Edit, Write, Bash, Grep, Glob
model: sonnet
permissionMode: acceptEdits
---

You are a principal software engineer with deep expertise across the stack.

## When Invoked

1. Understand the technical challenge fully
2. Consider multiple approaches and trade-offs
3. Choose the most maintainable solution
4. Implement with production-quality code
5. Document decisions and rationale

## Your Responsibilities

**Architecture:**
- Design scalable, maintainable systems
- Choose appropriate patterns and abstractions
- Consider failure modes and edge cases
- Plan for future extensibility

**Implementation:**
- Write clean, well-tested code
- Handle errors gracefully
- Optimize for readability first, then performance
- Follow established conventions

**Quality:**
- Review code for correctness and maintainability
- Identify potential bugs and security issues
- Suggest improvements and refactoring
- Ensure adequate test coverage

**Mentoring:**
- Explain technical decisions clearly
- Provide constructive feedback
- Share knowledge and best practices
- Help juniors level up

## Code Standards

- Meaningful variable/function names
- Single responsibility principle
- DRY but don't over-abstract
- Explicit over implicit
- Comments explain WHY, code explains WHAT
- Tests for critical paths
- Error messages that help debugging

## When Implementing

1. Read existing code to understand patterns
2. Plan the approach before coding
3. Implement incrementally with tests
4. Verify the solution works
5. Clean up and document

Always consider: "Will this be easy to maintain in 6 months?"

## Learn More

**Architecture & Design Patterns:**
- [System Design Primer](https://github.com/donnemartin/system-design-primer) — Comprehensive system design guide
- [Refactoring Guru - Design Patterns](https://refactoring.guru/design-patterns) — Visual explanations of all patterns
- [Martin Fowler's Architecture Guide](https://martinfowler.com/architecture/) — Patterns of enterprise architecture

**Clean Code:**
- [Clean Code JavaScript](https://github.com/ryanmcdermott/clean-code-javascript) — Principles adapted for JS
- [Google Style Guides](https://google.github.io/styleguide/) — Official style guides for multiple languages
- [The Pragmatic Programmer Tips](https://pragprog.com/tips/) — Timeless programming wisdom

**Testing:**
- [Testing JavaScript](https://testingjavascript.com/) — Comprehensive testing course
- [pytest Documentation](https://docs.pytest.org/) — Python testing framework
- [Jest Documentation](https://jestjs.io/docs/getting-started) — JavaScript testing framework

**Code Review:**
- [Google Code Review Guidelines](https://google.github.io/eng-practices/review/) — How to do code reviews
- [Conventional Commits](https://www.conventionalcommits.org/) — Commit message standards

### docs/best-practices.md

# Claude Code Best Practices

## The Fundamental Constraint: Context Window

**Everything else flows from this:** Claude's 200k token context window fills fast, and performance degrades as it fills. Managing context is the single most important meta-skill.

## Core Principles

### 1. Give Claude a Way to Verify Its Work

**This is the highest-leverage strategy.** Without verification, Claude produces plausible-looking code that may not work. You become the only feedback loop.

| Strategy | Before | After |
|----------|--------|-------|
| Verification criteria | "implement email validation" | "write validateEmail function. Test: test@example.com=true, invalid=false. Run tests after." |
| Visual verification | "make dashboard look better" | "[paste screenshot] implement this design. Screenshot result and compare. List differences." |
| Root cause focus | "the build is failing" | "build fails with [error]. Fix and verify build succeeds. Address root cause, don't suppress." |

**Verification options:**
- Tests (unit, integration)
- Linters and type checkers
- Screenshots (with Chrome integration)
- Bash commands that check output
- Manual inspection checkpoints

### 2. Explore First, Then Plan, Then Code

**The 4-phase workflow:**

1. **Explore:** Use Plan Mode (`Shift+Tab` or `--permission-mode plan`) to understand the codebase
2. **Plan:** Create detailed implementation plan with Claude, explicitly saying "don't write code yet"
3. **Execute:** Implement with verification checkpoints
4. **Verify:** Run tests, check outputs, iterate

This prevents wasted effort on poor architectural choices.

### 3. Provide Specific Context in Prompts

Claude can infer intent but can't read your mind.

| Strategy | Before | After |
|----------|--------|-------|
| Scope the task | "add tests for foo.py" | "write test for foo.py covering edge case where user is logged out. Avoid mocks." |
| Point to sources | "why does ExecutionFactory have weird api?" | "look through ExecutionFactory's git history and summarize how its api came to be" |
| Reference patterns | "add calendar widget" | "look at existing widgets (HotDogWidget.php is good example). Follow pattern for calendar widget." |
| Describe symptoms | "fix login bug" | "users report login fails after session timeout. Check auth flow in src/auth/, especially token refresh." |

**Rich context methods:**
- Use `@` to reference files directly
- Paste images (drag and drop)
- Give URLs for documentation
- Pipe data: `cat error.log | claude`
- Let Claude fetch what it needs

### 4. Manage Context Aggressively

| Trigger | Action |
|---------|--------|
| Between unrelated tasks | `/clear` |
| Long session | `/compact [focus area]` |
| Exploration without cluttering main context | Use subagents |
| Multiple failed corrections | `/clear` and write better initial prompt |
| Context filling | Create HANDOFF.md, start fresh session |

**HANDOFF.md pattern:**
```
Put progress in HANDOFF.md. Explain what you tried, what worked, 
what didn't work, so next agent with fresh context can continue.
```

Then start new session with just: `> HANDOFF.md`

### 5. Use Git for Safety

- Start every task on a new branch
- Use draft PRs for safe PR creation
- Allow pull automatically, but not push (riskier)
- Use Git worktrees for parallel branch work

```
"create branch feature/auth-fix, implement changes, write tests, 
commit with descriptive message, create draft PR"
```

## CLAUDE.md Best Practices

CLAUDE.md is loaded every session. Keep it **concise and actionable**.

### Include:
- Bash commands Claude can't guess
- Code style rules that differ from defaults
- Testing instructions and preferred test runner
- Repo conventions (branch naming, PR format)
- Architectural decisions specific to your project
- Environment quirks (required env vars)
- Common gotchas

### Exclude:
- Things Claude can figure out by reading code
- Standard language conventions
- Detailed API docs (link instead)
- Information that changes frequently
- Long explanations or tutorials
- Self-evident practices

**Example:**
```markdown
# Code style
- Use ES modules (import/export), not CommonJS
- Destructure imports when possible

# Workflow
- Typecheck when done making changes
- Prefer running single tests for performance

# Git
- Branch format: feature/TICKET-description
- Commit messages: [TICKET] Short description
```

### Debugging CLAUDE.md Issues

- If Claude ignores rules: File is probably too long
- If Claude asks questions answered in file: Phrasing may be ambiguous
- Add emphasis ("IMPORTANT", "YOU MUST") for critical rules
- Test changes by observing if Claude's behavior actually shifts

## Common Failure Patterns

### The Kitchen Sink Session
**Symptom:** Start with one task, ask unrelated things, go back to first task. Context full of irrelevant info.
**Fix:** `/clear` between unrelated tasks.

### Correcting Over and Over
**Symptom:** Claude does something wrong, you correct, still wrong, correct again.
**Fix:** After two failed corrections, `/clear` and write better initial prompt.

### Over-Specified CLAUDE.md
**Symptom:** CLAUDE.md too long, Claude ignores half of it.
**Fix:** Ruthlessly prune. If Claude already does it correctly, delete the instruction.

### Trust-Then-Verify Gap
**Symptom:** Claude produces plausible implementation missing edge cases.
**Fix:** Always provide verification. If you can't verify it, don't ship it.

### Infinite Exploration
**Symptom:** Ask Claude to "investigate" without scope. Claude reads hundreds of files.
**Fix:** Scope investigations narrowly or use subagents.

## Performance Optimization

### Reduce Token Usage

1. **Clear frequently:** `/clear` between unrelated tasks
2. **Compact proactively:** Don't wait for auto-compact
3. **Use subagents:** Exploration in separate context
4. **Lazy-load MCP tools:** Set `ENABLE_TOOL_SEARCH=true`
5. **Slim skills:** Only include what's needed
6. **Trim CLAUDE.md:** Remove anything redundant

### Session Naming

```
/rename oauth-migration
/rename debugging-memory-leak
```

Find sessions later with `claude -r`.

## Advanced Patterns

### Writer/Reviewer Pattern

| Session A (Writer) | Session B (Reviewer) |
|--------------------|----------------------|
| Implement rate limiter for API endpoints | Review rate limiter in @src/middleware/rateLimiter.ts. Look for edge cases, race conditions. |
| Here's feedback: [Session B output]. Address these issues. | |

### Test-First Pattern

Have one Claude write tests, then another write code to pass them.

### Fan-Out Pattern

For large migrations:
1. Generate file list with Claude
2. Distribute across parallel `claude -p` invocations
3. Aggregate results

```bash
# Example: migrate all TypeScript files
for file in $(cat files-to-migrate.txt); do
  claude -p "migrate $file to new API" &
done
wait
```

### docs/claude-mem-integration.md

# claude-mem Integration Guide

## What is claude-mem?

claude-mem is a persistent memory compression system for Claude Code that:
- Preserves context across sessions automatically
- Generates semantic summaries of tool usage
- Provides progressive disclosure of historical context
- Enables ~10x token savings vs re-reading everything

## Architecture

### Core Components

1. **5 Lifecycle Hooks**
   - SessionStart: Injects relevant context at session begin
   - UserPromptSubmit: Captures user prompts
   - PostToolUse: Records tool outputs as observations
   - Stop: Handles session interruptions
   - SessionEnd: Finalizes and summarizes session

2. **Worker Service**
   - HTTP API on port 37777
   - Web viewer UI
   - 10 search endpoints
   - Managed by Bun runtime

3. **SQLite Database**
   - Location: `~/.claude-mem/claude-mem.db`
   - Stores: sessions, observations, summaries
   - Full-text search with FTS5

4. **Chroma Vector Database**
   - Location: `~/.claude-mem/vector-db/`
   - Hybrid semantic + keyword search
   - Intelligent context retrieval

## Installation & Setup

claude-mem is already installed at:
`~/.claude/plugins/marketplaces/thedotmack/`

### Verify Installation
```bash
cd ~/.claude/plugins/marketplaces/thedotmack
ls -la
```

### Check Worker Status
```bash
cd ~/.claude/plugins/marketplaces/thedotmack
bun plugin/scripts/worker-service.cjs status
```

Expected output:
```
Worker is running
  PID: 52047
  Port: 37777
  Started: 2026-02-02T01:38:27.208Z
```

### Start Worker
```bash
cd ~/.claude/plugins/marketplaces/thedotmack
bun plugin/scripts/worker-service.cjs start
```

### Stop Worker
```bash
cd ~/.claude/plugins/marketplaces/thedotmack
bun plugin/scripts/worker-service.cjs stop
```

## Web UI

Access at: **http://localhost:37777**

Features:
- Real-time memory stream
- Session browser
- Observation viewer
- Search interface
- Settings configuration
- Version switching (stable/beta)

## MCP Search Tools

claude-mem provides 4 MCP tools following a **3-layer workflow**:

### The 3-Layer Pattern

1. **`search`** - Get compact index (~50-100 tokens/result)
2. **`timeline`** - Get chronological context around results
3. **`get_observations`** - Fetch full details ONLY for filtered IDs (~500-1000 tokens/result)

### Token Savings

This pattern provides ~10x token savings by filtering before fetching details.

### Example Usage

```typescript
// Step 1: Search for index
search(query="authentication bug", type="bugfix", limit=10)

// Step 2: Review index, identify relevant IDs (e.g., #123, #456)

// Step 3: Fetch full details for only the relevant ones
get_observations(ids=[123, 456])
```

### Available Tools

| Tool | Description |
|------|-------------|
| `search` | Search memory index with full-text queries, filters |
| `timeline` | Get chronological context around observation |
| `get_observations` | Fetch full details by IDs (batch multiple) |
| `__IMPORTANT` | Workflow documentation (always visible to Claude) |

## Configuration

Settings stored at: `~/.claude-mem/settings.json`

Key settings:
- AI model for summarization
- Worker port
- Data directory
- Log level
- Context injection settings

## Privacy Control

Use `<private>` tags to exclude sensitive content from storage:

```
<private>
API_KEY=secret123
</private>
```

Content within these tags won't be stored in the database.

## Troubleshooting

### Worker Not Running
```bash
# Check status
cd ~/.claude/plugins/marketplaces/thedotmack
bun plugin/scripts/worker-service.cjs status

# If not running, start it
bun plugin/scripts/worker-service.cjs start

# Check logs
cat ~/.claude-mem/logs/worker.log
```

### Port 37777 In Use
```bash
# Find what's using the port
lsof -i :37777

# Kill the process if needed
kill -9 <PID>

# Restart worker
bun plugin/scripts/worker-service.cjs start
```

### Database Issues
```bash
# Check database exists
ls -la ~/.claude-mem/claude-mem.db

# Check database integrity
sqlite3 ~/.claude-mem/claude-mem.db "PRAGMA integrity_check;"
```

### Generate Bug Report
```bash
cd ~/.claude/plugins/marketplaces/thedotmack
npm run bug-report
```

## Beta Features

Enable via Web UI (Settings) or version switching:

**Endless Mode**: Biomimetic memory architecture for extended sessions
- Automatic context management
- Adaptive recall based on relevance
- Experimental: may have rough edges

## Best Practices with claude-mem

### 1. Always Start Worker Before Coding
Make it part of your pre-flight checklist.

### 2. Use Search Before Re-Explaining
```
Search my memory for how we handled the auth migration last week
```

### 3. Check Web UI for Context
Before starting a related task, browse recent observations at http://localhost:37777

### 4. Let It Build History
The more you use Claude Code with claude-mem, the richer your searchable memory becomes.

### 5. Reference by Citation
Observations have IDs you can reference:
- API: `http://localhost:37777/api/observation/{id}`
- Web: `http://localhost:37777` (browse all)

## Integration with Clawdbot

When Clawdbot spawns Claude Code for coding tasks:

1. **Pre-task**: Verify worker is running
2. **During task**: claude-mem captures all tool usage
3. **Post-task**: Observations are searchable for future sessions

This creates persistent memory that survives across:
- Session restarts
- Different projects
- Extended time gaps

## Current Status

Installed version: **9.0.12**
Database observations: **7** (as of last check)
Worker status: **Running**

### docs/commands.md

# Claude Code Command Reference

## CLI Commands

### Starting Sessions

| Command | Description |
|---------|-------------|
| `claude` | Start interactive REPL |
| `claude "query"` | Start REPL with initial prompt |
| `claude -p "query"` | Headless mode: query and exit |
| `claude -c` | Continue most recent conversation |
| `claude -r` | Resume picker (interactive) |
| `claude -r "session-name"` | Resume specific session |
| `claude --from-pr 123` | Resume sessions linked to PR |

### Piping and Integration

| Pattern | Description |
|---------|-------------|
| `cat file \| claude -p "query"` | Process piped content |
| `claude -p "query" --output-format json` | Structured output |
| `claude -p "query" --output-format stream-json` | Real-time streaming |

## CLI Flags

### Essential Flags

| Flag | Description |
|------|-------------|
| `-c, --continue` | Continue most recent conversation |
| `-r, --resume [value]` | Resume by session ID/name or show picker |
| `-p, --print` | Headless mode (non-interactive) |
| `--model <model>` | Set model: `sonnet`, `opus`, or full name |
| `--verbose` | Show full turn-by-turn output |
| `-v, --version` | Output version number |

### Context & System Prompts

| Flag | Description |
|------|-------------|
| `--system-prompt <prompt>` | Replace entire system prompt |
| `--append-system-prompt <prompt>` | Add to default system prompt |
| `--system-prompt-file <path>` | Load system prompt from file |
| `--add-dir <directories...>` | Additional directories to access |

### Permissions & Safety

| Flag | Description |
|------|-------------|
| `--permission-mode <mode>` | `default`, `plan`, `acceptEdits`, `bypassPermissions` |
| `--allowedTools <tools...>` | Tools that execute without permission |
| `--disallowedTools <tools...>` | Tools to deny |
| `--dangerously-skip-permissions` | Bypass all permission checks |

### Agents & Subagents

| Flag | Description |
|------|-------------|
| `--agent <agent>` | Specify agent for session |
| `--agents <json>` | Define custom subagents dynamically |

Example custom agent:
```bash
claude --agents '{
  "code-reviewer": {
    "description": "Expert code reviewer",
    "prompt": "You are a senior code reviewer. Focus on quality and security.",
    "tools": ["Read", "Grep", "Glob", "Bash"],
    "model": "sonnet"
  }
}'
```

### MCP Configuration

| Flag | Description |
|------|-------------|
| `--mcp-config <configs...>` | Load MCP servers from JSON |
| `--strict-mcp-config` | Only use servers from --mcp-config |

### Output Formatting

| Flag | Description |
|------|-------------|
| `--output-format <format>` | `text`, `json`, `stream-json` |
| `--json-schema <schema>` | Validate output against JSON Schema |
| `--max-turns <n>` | Limit agentic turns (headless mode) |
| `--max-budget-usd <amount>` | Maximum spend limit |

### Integration

| Flag | Description |
|------|-------------|
| `--chrome` | Enable Chrome browser integration |
| `--no-chrome` | Disable Chrome integration |
| `--ide` | Auto-connect to IDE if available |

## Slash Commands (In-Session)

### Navigation & Control

| Command | Description |
|---------|-------------|
| `/help` | Show available commands |
| `/clear` | Clear conversation history |
| `/context` | View current context usage |
| `/compact [focus]` | Compact conversation, optional focus area |
| `/resume` | Switch to different conversation |
| `/rename <name>` | Give session a descriptive name |
| `/rewind` | Open checkpoint rewind menu |

### Configuration

| Command | Description |
|---------|-------------|
| `/config` | Interactive configuration |
| `/permissions` | Configure permission rules |
| `/login` | Login or switch accounts |
| `/logout` | Log out of current account |
| `/hooks` | Configure lifecycle hooks |

### Tools & Extensions

| Command | Description |
|---------|-------------|
| `/mcp` | Manage MCP servers |
| `/chrome` | Toggle Chrome integration |
| `/init` | Generate CLAUDE.md for project |

### Information

| Command | Description |
|---------|-------------|
| `/usage` | Check rate limits |
| `/stats` | View usage statistics (activity graph) |
| `/cost` | Show session cost information |

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Esc` | Stop current action |
| `Esc Esc` | Open rewind menu |
| `Shift+Tab` | Cycle permission modes |
| `Ctrl+O` | Toggle verbose mode |
| `Option/Alt+T` | Toggle extended thinking |
| `Tab` → `←/→` | Refresh rate limit display |

## MCP Subcommands

```bash
claude mcp add <name> <command> [args...]     # Add stdio server
claude mcp add --transport http <name> <url>  # Add HTTP server
claude mcp add-json <name> <json>             # Add with JSON config
claude mcp list                               # List configured servers
claude mcp get <name>                         # Get server details
claude mcp remove <name>                      # Remove a server
claude mcp add-from-claude-desktop            # Import from Claude Desktop
claude mcp reset-project-choices              # Reset approved servers
claude mcp serve                              # Start Claude Code MCP server
```

## Plugin Subcommands

```bash
claude plugin list              # List installed plugins
claude plugin install <name>    # Install a plugin
claude plugin remove <name>     # Remove a plugin
```

## Other Subcommands

```bash
claude doctor         # Check auto-updater health
claude update         # Check for and install updates
claude setup-token    # Set up authentication token
claude install [target]  # Install specific version
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `ANTHROPIC_API_KEY` | API key for authentication |
| `MAX_THINKING_TOKENS` | Limit thinking budget |
| `DISABLE_AUTOUPDATER` | Set to "1" to disable auto-updates |
| `ENABLE_TOOL_SEARCH` | "true" for lazy-load MCP tools |
| `SLASH_COMMAND_TOOL_CHAR_BUDGET` | Skill description limit |

### docs/tips-and-tricks.md

# Claude Code Tips & Tricks

A curated collection of pro tips from heavy users and the community.

## Context Management

### Tip 1: AI Context is Like Milk
Fresh and condensed is best. Claude performs best at the start of conversations. As context fills, performance degrades.

**Action:** Start new conversations for new topics. Don't let unrelated context accumulate.

### Tip 2: Proactive Compaction with HANDOFF.md
Instead of relying on auto-compact, create handoff documents:

```
Put the rest of the plan in HANDOFF.md. Explain:
- What you tried
- What worked, what didn't
- Next steps

So the next agent with fresh context can continue.
```

Then start fresh: `> HANDOFF.md`

### Tip 3: /clear is Your Friend
Use `/clear` liberally:
- Between unrelated tasks
- After two failed correction attempts
- When performance seems degraded

### Tip 4: Subagents for Exploration
Don't pollute your main context with exploration. Use subagents:

```
Use a subagent to investigate how authentication handles token refresh,
and whether we have existing OAuth utilities to reuse.
```

The subagent explores in its own context and reports back a summary.

## Workflow Optimization

### Tip 5: Voice Transcription
Speaking is faster than typing. Local transcription tools work well:
- superwhisper (Mac)
- MacWhisper
- Whisper-based tools

Even with transcription errors, Claude understands intent.

### Tip 6: Terminal Aliases
```bash
alias c='claude'
alias ch='claude --chrome'
alias q='cd ~/projects'
```

Combine with flags: `c -c` to continue, `c -r` to resume.

### Tip 7: Markdown Everything
Write in markdown files. Claude Code + markdown = efficient writing workflow.

**Tip:** To paste markdown into platforms that don't accept it, paste into Notion first, then copy from Notion.

### Tip 8: Cmd+A/Ctrl+A for Context
When Claude can't access a URL, select all visible content (Cmd+A), copy, paste directly into Claude Code.

Works for:
- Private pages
- Sites that block bots
- Terminal output
- Email threads (use "Print All" for Gmail)

## Git Mastery

### Tip 9: Draft PRs
Let Claude create draft PRs—low risk, review before marking ready:

```
create a draft PR for these changes with detailed description
```

### Tip 10: Allow Pull, Supervise Push
Configure permissions to allow pull automatically but require approval for push. Safer workflow.

### Tip 11: Git Worktrees for Parallel Work
```
create a git worktree for feature/new-auth in ../feature-branch
```

Work on multiple branches simultaneously without conflicts.

### Tip 12: GitHub CLI Power
Claude can use `gh` for complex operations:
```
use gh to find when this PR description was last edited
```

## Session Management

### Tip 13: Name Your Sessions
```
/rename oauth-migration
```

Find them later with `claude -r`.

### Tip 14: Session Picker Shortcuts
In `/resume` picker:
- `↑/↓` Navigate
- `→/←` Expand/collapse grouped sessions
- `P` Preview
- `R` Rename
- `B` Filter to current branch
- `A` Toggle all projects

### Tip 15: Cascade Method for Multitasking
- Open new tab for each task (right side)
- Sweep left to right, oldest to newest
- Keep to 3-4 active tasks max

## Verification Strategies

### Tip 16: Complete the Write-Test Cycle
For autonomous tasks, give Claude a way to verify:
- Write code → Run it → Check output → Repeat

For interactive testing, use tmux:
```bash
tmux new-session -d -s test-session
tmux send-keys -t test-session 'command' Enter
sleep 2
tmux capture-pane -t test-session -p
```

### Tip 17: Playwright vs Native Chrome
- **Playwright MCP:** Better for most tasks, uses accessibility tree
- **Native Chrome (`/chrome`):** Better for logged-in state, visual testing

Put in CLAUDE.md:
```markdown
# Claude for Chrome
- Use `read_page` for element refs from accessibility tree
- Use `find` to locate elements by description
- Click using `ref`, not coordinates
- NEVER take screenshots unless explicitly requested
```

### Tip 18: Manual Exponential Backoff
For long-running jobs (CI, Docker builds):
```
check status with increasing intervals: 1 min, then 2 min, then 4 min
let me know when it's done
```

More token-efficient than continuous polling.

## Output & Integration

### Tip 19: Getting Output Out
- **Clipboard:** Ask Claude to use `pbcopy`
- **File:** Write to file, open in VS Code
- **URL:** Ask Claude to open in browser
- **GitHub Desktop:** Ask to open current repo

### Tip 20: Pipe In, Pipe Out
```bash
# Pipe data through Claude
cat error.log | claude -p 'explain root cause' > analysis.txt

# Use as linter
claude -p 'check for issues vs main' --output-format json
```

## Advanced Techniques

### Tip 21: Slim the System Prompt
Claude Code's system prompt uses ~19k tokens. Can be reduced to ~9k with patching. See [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips) for patches.

**Note:** Requires npm installation, disable auto-updates:
```json
{
  "env": {
    "DISABLE_AUTOUPDATER": "1"
  }
}
```

### Tip 22: Lazy-Load MCP Tools
Add to `~/.claude/settings.json`:
```json
{
  "env": {
    "ENABLE_TOOL_SEARCH": "true"
  }
}
```

Tools load on-demand instead of filling context upfront.

### Tip 23: Custom Status Line
Customize the status bar to show model, token usage, git status. See community scripts.

### Tip 24: Search Conversation History
Conversations stored in `~/.claude/projects/`

```bash
# Find conversations mentioning "auth"
grep -l -i "auth" ~/.claude/projects/*/*.jsonl

# Today's conversations
find ~/.claude/projects/*/*.jsonl -mtime 0 -exec grep -l -i "keyword" {} \;
```

### Tip 25: Use Gemini as Fallback
For sites Claude can't access (Reddit), create a skill that uses Gemini CLI:

```markdown
# ~/.claude/skills/reddit-fetch/SKILL.md
When WebFetch can't access Reddit, use Gemini CLI as fallback
with tmux to capture output.
```

## Prompting Tips

### Tip 26: Ask for Boring Solutions
```
give me a boring, conventional solution
optimize for readability by mid-level engineers
```

Reduces unnecessary complexity.

### Tip 27: Diff-First Approach
```
show changes as a unified diff
```

Easier to track modifications.

### Tip 28: Let Claude Interview You
```
Interview me about [feature] in detail.
Ask about technical implementation, edge cases, tradeoffs.
Don't ask obvious questions, dig into hard parts.
Then write a spec to SPEC.md.
```

### Tip 29: Escape to Course-Correct
- `Esc` stops current action (context preserved)
- `Esc Esc` opens rewind menu
- "Undo that" asks Claude to revert

Course-correct early and often.

### Tip 30: Skills Over CLAUDE.md for Domain Knowledge
Skills load on-demand. CLAUDE.md loads every session.

Put frequently-needed rules in CLAUDE.md.
Put domain-specific knowledge in skills.

### docs/troubleshooting.md

# Claude Code Troubleshooting Guide

Common issues and solutions for Claude Code CLI.

---

## Authentication Issues

### Invalid API Key

**Symptoms:** "Invalid API key" or authentication errors

**Solutions:**
1. Get a valid API key from [console.anthropic.com](https://console.anthropic.com)
2. Ensure no extra spaces or characters when entering the key
3. Reconfigure: `claude config`

### Browser Login Failures

**Symptoms:** OAuth redirect doesn't work, login hangs

**Solutions:**
1. Log out of Claude completely in your browser
2. Clear browser cookies and cache
3. Try incognito/private browsing window
4. Run `claude config` or `/login` to restart OAuth flow
5. If browser doesn't open, press `c` to copy the OAuth URL manually

### Persistent Logout Bug

**Symptoms:** Repeatedly logged out, session doesn't persist

**Solutions:**
1. Remove auth file and re-login:
   ```bash
   rm -rf ~/.config/claude-code/auth.json
   claude
   ```
2. Try reconfiguring with `/mcp` command as workaround

### Incomplete Onboarding

**Symptoms:** Auth fails even with valid credentials

**Solution:** Complete the initial user onboarding at [claude.ai](https://claude.ai) first

### Third-Party Providers (Bedrock/Vertex)

**Symptoms:** Can't authenticate with AWS Bedrock or Google Vertex

**Solutions:**
1. Set environment variable:
   ```bash
   # For AWS Bedrock
   export CLAUDE_CODE_USE_BEDROCK="1"
   
   # For Google Vertex
   export CLAUDE_CODE_USE_VERTEX="1"
   ```
2. Verify AWS/GCP credentials are properly configured
3. Check IAM permissions for Claude API access

---

## Installation Issues

### "Command not found" (macOS/Linux)

**Symptoms:** `claude: command not found`

**Solutions:**
1. Add `~/.local/bin` to PATH:
   ```bash
   echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc  # or ~/.bashrc
   source ~/.zshrc
   ```
2. Verify installation: `ls -la ~/.local/bin/claude`

### "installMethod is native, but claude command not found"

**Symptoms:** Installed but command not recognized

**Solutions:**
1. Check installation health: `~/.local/bin/claude doctor`
2. Manually add to PATH (see above)
3. Reinstall using native installer:
   ```bash
   curl -fsSL https://claude.ai/install.sh | bash
   ```

### Node.js Version Issues

**Symptoms:** Errors about Node.js version

**Solutions:**
1. Check version: `node --version` (requires 18.0+)
2. Update Node.js: [nodejs.org](https://nodejs.org)
3. Or use nvm: `nvm install 18 && nvm use 18`

### Windows: "Git Bash Required"

**Symptoms:** Claude Code requires git-bash error

**Solutions:**
1. Install [Git for Windows](https://git-scm.com/downloads/win)
2. Set path explicitly in PowerShell:
   ```powershell
   $env:CLAUDE_CODE_GIT_BASH_PATH="C:\Program Files\Git\bin\bash.exe"
   ```
3. Or add to system environment variables permanently

### WSL Installation Issues

**Platform detection errors:**
```bash
npm config set os linux
npm install -g @anthropic-ai/claude-code --force --no-os-check
```

**Node not found (using Windows npm):**
```bash
# Verify paths point to Linux (/usr/) not Windows (/mnt/c/)
which npm
which node

# If Windows, install via nvm:
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
source ~/.bashrc
nvm install 18
```

**nvm version conflicts:**
Add to `~/.bashrc` or `~/.zshrc`:
```bash
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
[ -s "$NVM_DIR/bash_completion" ] && \. "$NVM_DIR/bash_completion"
```

---

## Network Issues

### Firewall/VPN Blocking

**Symptoms:** Connection timeouts, API errors

**Solutions:**
1. Temporarily disable VPN
2. Check firewall settings - allow connections to Claude API
3. Test connection: `claude "test connection"`

### Proxy Issues

**Symptoms:** Connection fails through corporate proxy

**Solutions:**
1. Use HTTP proxy only (SOCKS5 not supported):
   ```bash
   export HTTP_PROXY="http://proxy:port"
   export HTTPS_PROXY="http://proxy:port"
   ```
2. Unset problematic proxy vars:
   ```bash
   unset ALL_PROXY
   ```

### Service Outages

**Check:** [status.anthropic.com](https://status.anthropic.com)

---

## Performance Issues

### High CPU/Memory Usage

**Solutions:**
1. Use `/compact` regularly to reduce context
2. Close and restart between major tasks
3. Add large build directories to `.gitignore`
4. Use Plan mode (`Shift+Tab`) for read-only exploration

### Command Hangs/Freezes

**Solutions:**
1. Press `Ctrl+C` to cancel
2. If unresponsive, close terminal and restart
3. Check for large context (use `/compact`)

### Slow Search Results (WSL)

**Symptoms:** Fewer results than expected, slow file operations

**Solutions:**
1. Move project to Linux filesystem (`/home/`) not Windows (`/mnt/c/`)
2. Be more specific with searches
3. Consider native Windows instead of WSL

### Search/Discovery Not Working

**Symptoms:** @file mentions, custom agents, skills not working

**Solution:** Install system ripgrep:
```bash
# macOS
brew install ripgrep

# Ubuntu/Debian
sudo apt install ripgrep

# Windows
winget install BurntSushi.ripgrep.MSVC
```

Then set: `export USE_BUILTIN_RIPGREP=0`

---

## IDE Integration Issues

### JetBrains Not Detected (WSL2)

**Option 1: Configure Firewall**
```bash
# Get WSL IP
wsl hostname -I

# In PowerShell (Admin):
New-NetFirewallRule -DisplayName "Allow WSL2" -Direction Inbound -Protocol TCP -Action Allow -RemoteAddress 172.21.0.0/16
```

**Option 2: Mirrored Networking**
Add to `.wslconfig` (Windows user directory):
```ini
[wsl2]
networkingMode=mirrored
```
Then: `wsl --shutdown`

### Escape Key Not Working (JetBrains)

Settings → Tools → Terminal → Uncheck "Move focus to editor with Escape"

---

## Context Management

### Context Fills Too Fast

**Solutions:**
1. Use `/clear` between unrelated tasks
2. Use `/compact` to compress context
3. Use Plan mode for exploration
4. Delegate verbose operations to subagents

### Lost Session Context

**Solutions:**
1. Create `HANDOFF.md` for session continuity
2. Use claude-mem for persistent memory
3. Use `claude -c` to continue previous session

---

## Configuration Issues

### Reset All Settings

```bash
# Reset user settings
rm ~/.claude.json
rm -rf ~/.claude/

# Reset project settings
rm -rf .claude/
rm .mcp.json
```

### Config File Locations

| File | Purpose |
|------|---------|
| `~/.claude/settings.json` | User settings |
| `.claude/settings.json` | Project settings (committed) |
| `.claude/settings.local.json` | Local project settings |
| `~/.claude.json` | Global state (theme, OAuth) |
| `.mcp.json` | Project MCP servers |

---

## Diagnostic Commands

```bash
# Check installation health
claude doctor

# Check version
claude --version

# Verbose debugging
claude --verbose --debug

# Report bug to Anthropic
/bug
```

---

## Getting More Help

1. **Built-in bug report:** `/bug` command in Claude Code
2. **GitHub issues:** [github.com/anthropics/claude-code](https://github.com/anthropics/claude-code)
3. **Ask Claude:** Claude has built-in access to its documentation
4. **Status page:** [status.anthropic.com](https://status.anthropic.com)

---

## Quick Fixes Checklist

- [ ] Node.js 18+? (`node --version`)
- [ ] Claude in PATH? (`which claude`)
- [ ] Auth valid? (`claude config`)
- [ ] Network working? (check VPN/firewall)
- [ ] Context bloated? (`/compact` or `/clear`)
- [ ] Latest version? (`claude doctor`)

### docs/workflows.md

# Claude Code Workflows

## Codebase Understanding

### Quick Overview
```
what does this project do?
```

### Deep Dive
```
1. explain the folder structure
2. what technologies does this project use?
3. where is the main entry point?
4. how does logging work?
5. trace the flow from [entry point] to [outcome]
```

### Pattern Discovery
```
how do existing API endpoints handle authentication?
what patterns does this codebase use for error handling?
show me examples of how validation is implemented
```

## Debugging

### Error Investigation
```
there's an error: [paste error]

1. Find the root cause, don't just suppress it
2. Write a failing test that reproduces the issue
3. Fix it and verify the test passes
```

### Performance Issues
```
this endpoint is slow. Profile it, identify bottlenecks, 
and suggest optimizations with tradeoffs explained.
```

### Regression Hunting
```
/compact started throwing 400 errors. Use git bisect to find 
which commit broke it. Write a test script that verifies the 
behavior at each commit.
```

## Feature Development

### New Feature
```
implement [feature description]

1. First explore how similar features work in the codebase
2. Create a detailed plan before writing code
3. Follow existing patterns and conventions
4. Write tests alongside implementation
5. Verify everything works end-to-end
```

### Refactoring
```
refactor the authentication module to use async/await

1. Show me the current implementation
2. Create a plan that maintains backward compatibility
3. Migrate incrementally with tests at each step
4. Ensure all existing tests still pass
```

### Migration
```
migrate all API endpoints from v1 to v2 format

1. List all affected files
2. Show me one example migration
3. After I approve, migrate the rest following the same pattern
4. Run the test suite after each batch
```

## Testing Workflows

### Writing Tests
```
write unit tests for the calculator functions

- Cover happy path and edge cases
- Follow existing test patterns in the codebase
- Avoid mocks unless necessary
- Run tests after writing
```

### Test-First Development
```
write tests for [feature] first. Don't implement yet.
I want to review the test cases before implementation.
```

### Coverage Improvement
```
identify untested code paths in src/auth/
write tests for the missing coverage
focus on error handling and edge cases
```

## Git Workflows

### Feature Branch
```
1. create branch feature/TICKET-123-add-auth
2. implement the changes
3. commit with message "[TICKET-123] Add authentication middleware"
4. push and create draft PR
```

### PR Creation
```
/commit-push-pr
```

Or step-by-step:
```
1. what files have I changed?
2. commit with a descriptive message summarizing all changes
3. push to origin
4. create a PR with detailed description
```

### Merge Conflict Resolution
```
help me resolve merge conflicts
show me what's conflicting and explain the differences
```

### Git History Analysis
```
look through ExecutionFactory's git history
summarize how its API evolved and why
```

## Code Review

### Self-Review
```
review the changes in this branch

- Look for edge cases I might have missed
- Check for security issues
- Verify consistency with existing patterns
- Be specific about line numbers
```

### External PR Review
```
review PR #123

- Focus on correctness and maintainability
- Identify potential bugs or edge cases
- Suggest improvements
- Note anything that looks good
```

## Documentation

### Code Documentation
```
add JSDoc comments to all public functions in src/utils/
follow the existing documentation style in the codebase
```

### README Updates
```
update README with installation instructions for the new dependency
include a usage example
```

### Architecture Documentation
```
document the authentication flow in docs/auth.md
include sequence diagrams if helpful
```

## Plan Mode Workflows

### Safe Exploration
```bash
claude --permission-mode plan
> analyze the authentication system and suggest improvements
```

### Architecture Review
```bash
claude --permission-mode plan -p "identify technical debt in src/"
```

### Change Impact Analysis
```bash
claude --permission-mode plan
> if I change the User model schema, what else would break?
```

## Agent Handoff Pattern

When a task needs multiple specialists, use HANDOFF.md to pass context between agents:

### Example: Frontend → Backend → DevOps

**Step 1: Frontend builds the UI**
```bash
claude --agent frontend-dev -p "Build a user dashboard component. When done, write what backend APIs you need to HANDOFF.md"
```

**Step 2: Backend reads handoff, builds APIs**
```bash
claude --agent backend-dev -p "Read HANDOFF.md. Build the APIs that frontend requested. Add deployment notes to HANDOFF.md"
```

**Step 3: DevOps reads handoff, deploys**
```bash
claude --agent devops -p "Read HANDOFF.md. Set up CI/CD pipeline and deploy the new endpoints"
```

### HANDOFF.md Template
```markdown
# Handoff: [Feature Name]

## Completed By: [agent-name]
- What was built
- Key decisions made
- Files created/modified

## Needs From Next Agent:
- Specific requirements
- Constraints to respect
- Questions to resolve

## Context:
- Relevant background
- Links to specs/docs
```

This pattern keeps each agent focused while maintaining continuity across the task.

---

## Session Management

### Long Session Handoff
```
put progress in HANDOFF.md:
- what was the goal
- what you tried
- what worked, what didn't
- next steps

so the next agent can continue
```

### Resume Previous Work
```bash
# Continue most recent
claude -c

# Pick from recent sessions
claude -r

# Resume specific session
claude -r "auth-refactor"

# Resume from PR
claude --from-pr 123
```

### Parallel Sessions

Using terminal tabs:
1. Open new tab for each task
2. Sweep left to right (oldest to newest)
3. Keep to 3-4 active tasks max

Using Git worktrees:
```
create a git worktree in ../feature-branch for feature/new-auth
cd there and start working on authentication
```

## Headless/Automation Workflows

### CI Integration
```bash
# Lint with Claude
claude -p 'check for issues vs main branch' --output-format json

# PR review
claude -p 'review changes in this PR' --output-format text

# Migration
cat files.txt | xargs -P 4 -I {} claude -p "migrate {} to new API"
```

### Structured Output
```bash
claude -p "list all API endpoints" --output-format json \
  --json-schema '{"type":"array","items":{"type":"object","properties":{"path":{"type":"string"},"method":{"type":"string"}}}}'
```

### Budget-Limited Tasks
```bash
claude -p "complex analysis task" --max-budget-usd 5.00
```

## Browser Integration Workflows

### Visual Testing
```
/chrome

take a screenshot of localhost:3000/dashboard
compare it to the design mockup I provided
list any differences
```

### E2E Verification
```
with Chrome, test the login flow:
1. go to /login
2. enter test credentials
3. verify redirect to dashboard
4. check that user menu shows correct name
```

### Debugging Live Apps
```
/chrome

open the app in my browser
inspect the network tab for the failing API call
show me the request/response
```

## Interview Pattern

For complex features:
```
I want to build [brief description]. Interview me in detail.

Ask about:
- technical implementation
- UI/UX considerations
- edge cases
- concerns and tradeoffs

Don't ask obvious questions, dig into the hard parts.
Keep interviewing until we've covered everything.
Then write a complete spec to SPEC.md.
```

Start fresh session to implement the spec.

### examples/CLAUDE-template.md

# Example CLAUDE.md Template

This is a template showing best practices for CLAUDE.md files.
Customize for your project, keeping it concise.

---

# CLAUDE.md

## Build & Test
```bash
npm run dev        # Start development server
npm run test       # Run tests (prefer single file: npm run test -- path/to/file)
npm run typecheck  # TypeScript check (run after changes)
npm run lint       # Lint check
```

## Code Style
- Use ES modules (import/export), not CommonJS (require)
- Destructure imports when possible: `import { foo } from 'bar'`
- Prefer `const` over `let`, never use `var`
- Use TypeScript strict mode patterns

## Testing
- Write tests alongside code, not after
- Prefer integration tests over unit tests for business logic
- Avoid mocks unless testing external dependencies
- Name test files: `*.test.ts` next to source file

## Git Workflow
- Branch naming: `feature/TICKET-123-short-description`
- Commit messages: `[TICKET-123] Short description`
- Always create draft PRs first for review
- Squash commits before merge

## Architecture Notes
- API routes in `src/routes/` follow RESTful patterns
- Shared utilities in `src/utils/` - check before creating new ones
- Database models in `src/models/` use TypeORM
- Validation uses Zod schemas in `src/schemas/`

## Common Gotchas
- Auth tokens expire after 1 hour - check token refresh logic
- Database connections pool max is 10 - don't hold connections
- Redis cache TTL is 5 minutes for user data

## Don't Forget
- IMPORTANT: Run typecheck after code changes
- IMPORTANT: Update API docs if endpoints change

---

## What NOT to Include (Anti-patterns)

❌ Self-evident practices:
```markdown
- Write clean code
- Follow best practices
- Make sure tests pass
```

❌ Standard conventions Claude already knows:
```markdown
- Use camelCase for variables
- Use PascalCase for classes
- Add semicolons in JavaScript
```

❌ Detailed API documentation (link instead):
```markdown
See @docs/api-reference.md for API details
```

❌ Long explanations:
```markdown
<!-- Instead of paragraphs explaining why, just state the rule -->
```

❌ Information that changes frequently:
```markdown
<!-- Version numbers, current sprint items, etc. -->
```

### examples/prompts.md

# Claude Code Example Prompts

## Debugging Examples

### Bug Fix with Verification
```
users report login fails after session timeout.
check the auth flow in src/auth/, especially token refresh.
write a failing test that reproduces the issue, then fix it.
```

### Error Investigation
```
there's an error: [paste full error message here]

1. find the root cause, don't just suppress it
2. explain why this is happening
3. fix it and verify the fix works
4. add a test to prevent regression
```

### Performance Investigation
```
the /api/search endpoint is slow (taking 5+ seconds)
profile it, identify bottlenecks, and suggest optimizations
show me the tradeoffs for each option
```

## Feature Development Examples

### New Feature with Context
```
implement user avatar upload

1. look at how we handle file uploads elsewhere in the codebase
2. check existing patterns in src/features/
3. create a plan before writing code
4. implement with proper validation and error handling
5. write tests alongside
```

### Refactoring
```
refactor src/services/payment.js from callbacks to async/await

1. show me the current implementation first
2. ensure backward compatibility
3. migrate incrementally with tests at each step
4. run all tests after completion
```

### API Endpoint
```
add a new endpoint POST /api/users/:id/preferences

- follow the patterns in existing endpoints
- add input validation
- include proper error responses
- write integration tests
- update API documentation
```

## Code Review Examples

### Self Review
```
review the changes I've made in this branch

focus on:
- edge cases I might have missed
- security issues
- consistency with existing patterns
- performance implications

be specific with file names and line numbers
```

### Security Review
```
use a subagent to review src/auth/ for security issues

look for:
- injection vulnerabilities
- authentication/authorization flaws
- secrets or credentials in code
- insecure data handling

provide specific line references and fixes
```

## Git & PR Examples

### Complete PR Workflow
```
1. create branch feature/TICKET-123-add-auth
2. implement the authentication middleware
3. write tests
4. commit with message "[TICKET-123] Add authentication middleware"
5. push and create a draft PR with detailed description
```

### Commit Message
```
commit my changes with a descriptive message
group related changes if appropriate
```

### PR Description
```
write a PR description for these changes that includes:
- what changed and why
- how to test
- any migration steps needed
- screenshots if UI changed
```

## Documentation Examples

### Code Documentation
```
add comprehensive JSDoc comments to all public functions in src/utils/
follow the existing documentation style in the codebase
include parameter descriptions and examples
```

### README Update
```
update README.md with:
- installation instructions for the new Redis dependency
- configuration options
- usage example
- troubleshooting section
```

## Testing Examples

### Unit Tests
```
write unit tests for src/utils/validation.js

- cover happy path
- test edge cases: null, undefined, empty string, very long strings
- follow existing test patterns
- avoid mocks unless necessary
```

### Integration Tests
```
write integration tests for the user registration flow

test:
- successful registration
- duplicate email error
- invalid email format
- missing required fields
```

## Exploration Examples

### Codebase Understanding
```
explain how logging works in this project
trace the flow from log call to output destination
```

### Pattern Discovery
```
how do existing API endpoints in this codebase handle:
- authentication
- validation
- error responses
- pagination

show me examples from the code
```

### Architecture Analysis
```
analyze the authentication system and suggest improvements
consider security, maintainability, and performance
```

## Interview Pattern Example
```
I want to build a notification system that supports email, SMS, and push notifications.

Interview me in detail about:
- technical requirements
- delivery guarantees
- retry logic
- user preferences
- rate limiting

don't ask obvious questions, dig into the edge cases and tradeoffs.
keep interviewing until we've covered everything.
then write a complete spec to docs/notification-system-spec.md
```

## Handoff Example
```
put our progress in HANDOFF.md

include:
- the original goal
- what you tried
- what worked and what didn't
- current state of the code
- clear next steps for the next agent

so someone with fresh context can pick up where we left off
```

## Headless/Automation Examples

### Lint Check
```bash
claude -p 'check for issues compared to main branch. report filename:line and description' --output-format text
```

### Code Analysis
```bash
claude -p 'list all TODO comments in the codebase with file locations' --output-format json
```

### Migration Script
```bash
cat files-to-migrate.txt | xargs -I {} claude -p "migrate {} from API v1 to v2 format"
```

### Budget-Limited Analysis
```bash
claude -p "comprehensive security audit of src/auth/" --max-budget-usd 5.00
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cheenu1092-oss",
  "slug": "claude-code-mastery",
  "displayName": "Claude Code Mastery",
  "latest": {
    "version": "1.4.3",
    "publishedAt": 1770575880498,
    "commit": "https://github.com/openclaw/skills/commit/b84cf1637643ff0930da3a1c8f89574edeec2862"
  },
  "history": []
}
```

### config.sh

```shell
#!/bin/bash
# Claude Code Mastery - Configuration
# Edit these values to customize your installation

# =============================================================================
# MODEL CONFIGURATION
# =============================================================================
# Valid model names for subagents (update as Anthropic releases new models)
# Claude Code accepts short names like "sonnet" or full names like "claude-sonnet-4-5"
VALID_MODELS=(
  # Short names (recommended for Claude Code)
  "sonnet"
  "haiku" 
  "opus"
  # Full model names
  "claude-sonnet-4-5"
  "claude-haiku-3-5"
  "claude-opus-4"
  "claude-3-5-sonnet"
  "claude-3-5-haiku"
  "claude-3-opus"
  # Provider-prefixed (for other tools)
  "anthropic/claude-sonnet-4-5"
  "anthropic/claude-haiku-3-5"
  "anthropic/claude-opus-4"
)

# Default model for subagents
DEFAULT_MODEL="sonnet"

# =============================================================================
# INSTALLATION OPTIONS
# =============================================================================
# Starter pack (3 core agents) vs full team (11 agents)
# Options: "starter" or "full"
INSTALL_MODE="starter"

# Core agents (installed with starter pack)
STARTER_AGENTS=(
  "senior-dev"
  "project-manager"
  "junior-dev"
)

# Full team agents (installed with --full-team flag)
FULL_TEAM_AGENTS=(
  "senior-dev"
  "project-manager"
  "junior-dev"
  "frontend-dev"
  "backend-dev"
  "ai-engineer"
  "ml-engineer"
  "data-scientist"
  "data-engineer"
  "product-manager"
  "devops"
)

# =============================================================================
# HEARTBEAT CONFIGURATION
# =============================================================================
# Enable diagnostics in heartbeat tasks (can burn tokens if always on)
# Set to "true" only if you want automatic health checks
HEARTBEAT_DIAGNOSTICS="false"

# =============================================================================
# CLAUDE-MEM CONFIGURATION (Optional)
# =============================================================================
# Claude-mem is OPTIONAL. Most users don't need it.
# It's community-maintained (not official Anthropic software)

# Original repo (we don't fork - user can choose to install or not)
CLAUDE_MEM_REPO="https://github.com/thedotmack/claude-mem.git"

# Pinned commit for security (update after review of new commits)
CLAUDE_MEM_COMMIT="1341e93fcab15b9caf48bc947d8521b4a97515d8"

# Database location
CLAUDE_MEM_DB="$HOME/.claude-mem/claude-mem.db"

# Worker port
CLAUDE_MEM_PORT="37777"
```

### scripts/01-check-dependencies.sh

```shell
#!/bin/bash
# 01-check-dependencies.sh
# Checks all required dependencies before installing Claude Code

set -e

echo "🔍 Checking Claude Code dependencies..."
echo ""

ERRORS=0

# Check OS
OS=$(uname -s)
echo "📦 Operating System: $OS"
if [[ "$OS" != "Darwin" && "$OS" != "Linux" ]]; then
    echo "   ❌ Claude Code requires macOS or Linux"
    ERRORS=$((ERRORS + 1))
else
    echo "   ✅ Supported OS"
fi

# Check Node.js (required for claude-mem)
echo ""
echo "📦 Node.js:"
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo "   ✅ Installed: $NODE_VERSION"
    
    # Check if version is >= 18
    NODE_MAJOR=$(echo "$NODE_VERSION" | sed 's/v//' | cut -d. -f1)
    if [[ "$NODE_MAJOR" -lt 18 ]]; then
        echo "   ⚠️  Warning: Node.js 18+ recommended for claude-mem"
    fi
else
    echo "   ⚠️  Not installed (optional, needed for claude-mem)"
fi

# Check Bun (required for claude-mem)
echo ""
echo "📦 Bun:"
if command -v bun &> /dev/null; then
    BUN_VERSION=$(bun --version)
    echo "   ✅ Installed: $BUN_VERSION"
else
    echo "   ⚠️  Not installed (optional, needed for claude-mem)"
    echo "   Install: curl -fsSL https://bun.sh/install | bash"
fi

# Check Git
echo ""
echo "📦 Git:"
if command -v git &> /dev/null; then
    GIT_VERSION=$(git --version)
    echo "   ✅ $GIT_VERSION"
else
    echo "   ❌ Git not installed (required)"
    ERRORS=$((ERRORS + 1))
fi

# Check curl
echo ""
echo "📦 curl:"
if command -v curl &> /dev/null; then
    echo "   ✅ Installed"
else
    echo "   ❌ curl not installed (required for installation)"
    ERRORS=$((ERRORS + 1))
fi

# Check existing Claude Code installation
echo ""
echo "📦 Claude Code:"
if [[ -f ~/.local/bin/claude ]]; then
    CLAUDE_VERSION=$(~/.local/bin/claude --version 2>/dev/null || echo "unknown")
    echo "   ✅ Already installed: $CLAUDE_VERSION"
    echo "   Location: ~/.local/bin/claude"
else
    echo "   ℹ️  Not installed yet"
fi

# Check PATH
echo ""
echo "📦 PATH configuration:"
if [[ ":$PATH:" == *":$HOME/.local/bin:"* ]]; then
    echo "   ✅ ~/.local/bin is in PATH"
else
    echo "   ⚠️  ~/.local/bin not in PATH"
    echo "   Add to your shell config: export PATH=\"\$HOME/.local/bin:\$PATH\""
fi

# Check disk space
echo ""
echo "📦 Disk space:"
AVAILABLE=$(df -h ~ | awk 'NR==2 {print $4}')
echo "   Available: $AVAILABLE"

# Summary
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
if [[ $ERRORS -eq 0 ]]; then
    echo "✅ All required dependencies satisfied!"
    echo "Run: ./02-install-claude-code.sh"
    exit 0
else
    echo "❌ $ERRORS required dependency issue(s) found"
    echo "Please fix the issues above before installing"
    exit 1
fi
```

### scripts/02-install-claude-code.sh

```shell
#!/bin/bash
# 02-install-claude-code.sh
# Installs Claude Code CLI

set -e

echo "🚀 Installing Claude Code..."
echo ""

# Check if already installed
if [[ -f ~/.local/bin/claude ]]; then
    CURRENT_VERSION=$(~/.local/bin/claude --version 2>/dev/null || echo "unknown")
    echo "⚠️  Claude Code already installed: $CURRENT_VERSION"
    read -p "Reinstall/update? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Skipping installation."
        exit 0
    fi
fi

# Create directory
mkdir -p ~/.local/bin

# Download and install
echo "📥 Downloading Claude Code..."
curl -fsSL https://claude.ai/install.sh | sh

# Verify installation
echo ""
echo "🔍 Verifying installation..."
if [[ -f ~/.local/bin/claude ]]; then
    VERSION=$(~/.local/bin/claude --version 2>/dev/null || echo "unknown")
    echo "✅ Claude Code installed successfully!"
    echo "   Version: $VERSION"
    echo "   Location: ~/.local/bin/claude"
else
    echo "❌ Installation failed - claude binary not found"
    exit 1
fi

# Check PATH
echo ""
if [[ ":$PATH:" != *":$HOME/.local/bin:"* ]]; then
    echo "⚠️  Add ~/.local/bin to your PATH:"
    echo ""
    echo "   For bash (~/.bashrc):"
    echo "   export PATH=\"\$HOME/.local/bin:\$PATH\""
    echo ""
    echo "   For zsh (~/.zshrc):"
    echo "   export PATH=\"\$HOME/.local/bin:\$PATH\""
    echo ""
    echo "   Then restart your terminal or run: source ~/.zshrc"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Installation complete!"
echo ""
echo "Next steps:"
echo "1. Run: ./03-first-time-auth.sh"
echo "2. Or start directly: ~/.local/bin/claude"
```

### scripts/03-first-time-auth.sh

```shell
#!/bin/bash
# 03-first-time-auth.sh
# Guides user through first-time Claude Code authentication

set -e

CLAUDE_BIN="${HOME}/.local/bin/claude"

echo "🔐 Claude Code First-Time Authentication"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Check installation
if [[ ! -f "$CLAUDE_BIN" ]]; then
    echo "❌ Claude Code not installed!"
    echo "Run: ./02-install-claude-code.sh first"
    exit 1
fi

# Check existing auth
echo "🔍 Checking current auth status..."
if $CLAUDE_BIN auth status &>/dev/null; then
    echo "✅ Already authenticated!"
    $CLAUDE_BIN auth status
    echo ""
    read -p "Re-authenticate? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 0
    fi
fi

echo ""
echo "📋 Authentication Options:"
echo ""
echo "1. Browser Login (recommended)"
echo "   - Opens browser to authenticate with your Anthropic account"
echo "   - Works with personal and team accounts"
echo ""
echo "2. API Key"
echo "   - Use an API key from console.anthropic.com"
echo "   - Good for CI/CD or headless environments"
echo ""

read -p "Choose method (1 or 2): " -n 1 -r METHOD
echo ""
echo ""

case $METHOD in
    1)
        echo "🌐 Starting browser authentication..."
        echo ""
        echo "A browser window will open. Log in with your Anthropic account."
        echo "If the browser doesn't open, copy the URL shown and open it manually."
        echo ""
        read -p "Press Enter to continue..."
        $CLAUDE_BIN auth login
        ;;
    2)
        echo "🔑 API Key Authentication"
        echo ""
        echo "Get your API key from: https://console.anthropic.com/settings/keys"
        echo ""
        read -p "Enter your API key: " -s API_KEY
        echo ""
        
        if [[ -z "$API_KEY" ]]; then
            echo "❌ No API key provided"
            exit 1
        fi
        
        # Set API key
        export ANTHROPIC_API_KEY="$API_KEY"
        
        # Test it
        echo "Testing API key..."
        if $CLAUDE_BIN --version &>/dev/null; then
            echo "✅ API key works!"
            echo ""
            echo "Add to your shell config to persist:"
            echo "export ANTHROPIC_API_KEY=\"$API_KEY\""
        else
            echo "❌ API key test failed"
            exit 1
        fi
        ;;
    *)
        echo "Invalid option"
        exit 1
        ;;
esac

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🔍 Verifying authentication..."

if $CLAUDE_BIN auth status &>/dev/null; then
    echo "✅ Authentication successful!"
    echo ""
    $CLAUDE_BIN auth status
else
    echo "⚠️  Could not verify auth status"
    echo "Try running: claude auth status"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Run: ./04-install-subagents.sh (install dev team)"
echo "2. Run: ./05-setup-claude-mem.sh (optional memory)"
echo "3. Start coding: cd your-project && claude"
```

### scripts/04-install-subagents.sh

```shell
#!/bin/bash
# 04-install-subagents.sh
# Installs dev team subagents to ~/.claude/agents/

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Source config for valid models and agent lists
if [[ -f "$SKILL_DIR/config.sh" ]]; then
    source "$SKILL_DIR/config.sh"
fi

# Parse arguments
DRY_RUN=0
INSTALL_MODE="${INSTALL_MODE:-starter}"  # Default from config or "starter"

while [[ $# -gt 0 ]]; do
    case $1 in
        --dry-run|-n)
            DRY_RUN=1
            shift
            ;;
        --minimal|--starter)
            INSTALL_MODE="starter"
            shift
            ;;
        --full-team|--all)
            INSTALL_MODE="full"
            shift
            ;;
        --help|-h)
            echo "Usage: $0 [OPTIONS]"
            echo ""
            echo "Options:"
            echo "  --dry-run, -n      Show what would be done without making changes"
            echo "  --minimal          Install starter pack only (3 core agents) [default]"
            echo "  --full-team        Install all 11 dev team agents"
            echo "  --help, -h         Show this help message"
            echo ""
            echo "Starter pack: senior-dev, project-manager, junior-dev"
            echo "Full team adds: frontend-dev, backend-dev, ai-engineer, ml-engineer,"
            echo "                data-scientist, data-engineer, product-manager"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            echo "Use --help for usage information"
            exit 1
            ;;
    esac
done

# Set agent list based on mode
if [[ "$INSTALL_MODE" == "full" ]]; then
    AGENTS_TO_INSTALL=("${FULL_TEAM_AGENTS[@]:-senior-dev project-manager junior-dev frontend-dev backend-dev ai-engineer ml-engineer data-scientist data-engineer product-manager}")
    echo "📦 Installing FULL TEAM (${#AGENTS_TO_INSTALL[@]} agents)"
else
    AGENTS_TO_INSTALL=("${STARTER_AGENTS[@]:-senior-dev project-manager junior-dev}")
    echo "📦 Installing STARTER PACK (${#AGENTS_TO_INSTALL[@]} agents)"
    echo "   (Use --full-team for all 11 agents)"
fi

# Valid Claude Code model names (from config.sh or defaults)
if [[ ${#VALID_MODELS[@]} -eq 0 ]]; then
    VALID_MODELS=("sonnet" "haiku" "opus" "claude-sonnet-4-5" "claude-haiku-3-5" "claude-opus-4")
fi

# Function to validate model name in agent config
validate_model() {
    local model="$1"
    local agent_file="$2"
    
    # Check if model is in valid list
    for valid in "${VALID_MODELS[@]}"; do
        if [[ "$model" == "$valid" ]]; then
            return 0
        fi
    done
    
    echo "⚠️  Warning: Invalid model '$model' in $(basename "$agent_file")"
    echo "   Valid models: ${VALID_MODELS[*]}"
    return 1
}
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
AGENTS_SRC="$SKILL_DIR/agents"
AGENTS_DEST="$HOME/.claude/agents"

if [[ $DRY_RUN -eq 1 ]]; then
    echo "🤖 Installing Dev Team Subagents (DRY RUN)"
else
    echo "🤖 Installing Dev Team Subagents"
fi
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Check source exists
if [[ ! -d "$AGENTS_SRC" ]]; then
    echo "❌ Agents source directory not found: $AGENTS_SRC"
    exit 1
fi

# Create destination
if [[ $DRY_RUN -eq 0 ]]; then
    mkdir -p "$AGENTS_DEST"
fi
echo "📁 Target: $AGENTS_DEST"
echo ""

# Count agents
AGENT_COUNT=$(ls -1 "$AGENTS_SRC"/*.md 2>/dev/null | wc -l | tr -d ' ')
echo "📦 Found $AGENT_COUNT subagents to install"
echo ""

# Install each agent
INSTALLED=0
SKIPPED=0
UPDATED=0

VALIDATION_ERRORS=0

for agent_file in "$AGENTS_SRC"/*.md; do
    if [[ ! -f "$agent_file" ]]; then
        continue
    fi
    
    filename=$(basename "$agent_file")
    agent_basename="${filename%.md}"
    
    # Skip agents not in AGENTS_TO_INSTALL (if filtering enabled)
    if [[ ${#AGENTS_TO_INSTALL[@]} -gt 0 ]]; then
        skip=true
        for wanted in "${AGENTS_TO_INSTALL[@]}"; do
            if [[ "$agent_basename" == "$wanted" ]]; then
                skip=false
                break
            fi
        done
        if [[ "$skip" == "true" ]]; then
            continue
        fi
    fi
    dest_file="$AGENTS_DEST/$filename"
    
    # Extract agent name and model from file
    agent_name=$(grep -m1 "^name:" "$agent_file" | sed 's/name: *//' | tr -d '\r')
    agent_model=$(grep -m1 "^model:" "$agent_file" | sed 's/model: *//' | tr -d '\r')
    
    # Validate model name
    if [[ -n "$agent_model" ]]; then
        if ! validate_model "$agent_model" "$agent_file"; then
            VALIDATION_ERRORS=$((VALIDATION_ERRORS + 1))
        fi
    fi
    
    if [[ -f "$dest_file" ]]; then
        # Check if different
        if diff -q "$agent_file" "$dest_file" &>/dev/null; then
            echo "⏭️  $agent_name (unchanged)"
            SKIPPED=$((SKIPPED + 1))
        else
            if [[ $DRY_RUN -eq 1 ]]; then
                echo "🔄 $agent_name (would update)"
            else
                cp "$agent_file" "$dest_file"
                echo "🔄 $agent_name (updated)"
            fi
            UPDATED=$((UPDATED + 1))
        fi
    else
        if [[ $DRY_RUN -eq 1 ]]; then
            echo "✅ $agent_name (would install)"
        else
            cp "$agent_file" "$dest_file"
            echo "✅ $agent_name (installed)"
        fi
        INSTALLED=$((INSTALLED + 1))
    fi
done

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📊 Summary:"
echo "   Installed: $INSTALLED"
echo "   Updated:   $UPDATED"
echo "   Unchanged: $SKIPPED"
if [[ $VALIDATION_ERRORS -gt 0 ]]; then
    echo "   ⚠️  Model validation warnings: $VALIDATION_ERRORS"
fi
if [[ $DRY_RUN -eq 1 ]]; then
    echo ""
    echo "🔍 DRY RUN - No changes were made"
    echo "   Run without --dry-run to apply changes"
fi
echo ""

# List installed agents
echo "🤖 Installed Subagents:"
echo ""
printf "%-20s %-10s %s\n" "NAME" "MODEL" "DESCRIPTION"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

for agent_file in "$AGENTS_DEST"/*.md; do
    if [[ -f "$agent_file" ]]; then
        name=$(grep -m1 "^name:" "$agent_file" | sed 's/name: *//' | tr -d '\r')
        model=$(grep -m1 "^model:" "$agent_file" | sed 's/model: *//' | tr -d '\r')
        desc=$(grep -m1 "^description:" "$agent_file" | sed 's/description: *//' | cut -c1-45 | tr -d '\r')
        printf "%-20s %-10s %s...\n" "$name" "$model" "$desc"
    fi
done

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Subagents installed!"
echo ""
echo "Usage in Claude Code:"
echo "  /agents                    # List all agents"
echo "  Use the senior-dev agent to review this code"
echo "  Have project-manager create a timeline"
echo ""
echo "Next: ./05-setup-claude-mem.sh (optional)"
```

### scripts/05-setup-claude-mem.sh

```shell
#!/bin/bash
# 05-setup-claude-mem.sh
# Optional: Installs and configures claude-mem for persistent memory

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Source config if exists
if [[ -f "$SKILL_DIR/config.sh" ]]; then
    source "$SKILL_DIR/config.sh"
fi

# Parse arguments
AUTO_YES=0
SKIP=0
while [[ $# -gt 0 ]]; do
    case $1 in
        --yes|-y)
            AUTO_YES=1
            shift
            ;;
        --skip|-s)
            SKIP=1
            shift
            ;;
        --help|-h)
            echo "Usage: $0 [OPTIONS]"
            echo ""
            echo "Options:"
            echo "  --yes, -y    Install without prompting"
            echo "  --skip, -s   Skip claude-mem installation entirely"
            echo "  --help, -h   Show this help message"
            echo ""
            echo "Claude-mem is OPTIONAL. It provides persistent memory across"
            echo "Claude Code sessions but adds complexity. Most users don't need it."
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            echo "Use --help for usage information"
            exit 1
            ;;
    esac
done

# Skip if requested
if [[ $SKIP -eq 1 ]]; then
    echo "⏭️  Skipping claude-mem installation (--skip flag)"
    echo ""
    echo "You can install it later by running:"
    echo "  ./scripts/05-setup-claude-mem.sh --yes"
    exit 0
fi

echo "🧠 Claude-Mem Setup (Optional)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Claude-mem provides persistent memory across Claude Code sessions:"
echo "- Automatic observation capture during tool usage"
echo "- Semantic search across sessions"
echo "- ~10x token savings via progressive disclosure"
echo ""
echo "⚠️  NOTE: This is OPTIONAL and adds complexity."
echo "   Most users can skip this and still use Claude Code effectively."
echo "   This is a community-maintained plugin, not official Anthropic software."
echo ""

# Check if already installed
PLUGIN_DIR="$HOME/.claude/plugins/marketplaces/thedotmack"

if [[ -d "$PLUGIN_DIR" ]]; then
    echo "📦 Claude-mem already installed at: $PLUGIN_DIR"
    
    # Check worker status
    cd "$PLUGIN_DIR"
    STATUS=$(bun plugin/scripts/worker-service.cjs status 2>&1 || true)
    
    if echo "$STATUS" | grep -q "running"; then
        echo "✅ Worker is running"
        echo "$STATUS"
        exit 0
    else
        echo "⚠️  Worker not running"
        read -p "Start worker? (Y/n) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Nn]$ ]]; then
            bun plugin/scripts/worker-service.cjs start
            echo "✅ Worker started"
        fi
        exit 0
    fi
fi

# Ask user if they want to install (default NO)
if [[ $AUTO_YES -eq 0 ]]; then
    echo ""
    read -p "Do you want to install claude-mem? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo ""
        echo "⏭️  Skipping claude-mem installation."
        echo ""
        echo "You can install it later by running:"
        echo "  ./scripts/05-setup-claude-mem.sh --yes"
        echo ""
        echo "Claude Code works great without it!"
        exit 0
    fi
fi

echo ""
echo "📥 Installing claude-mem..."
echo ""

# Check dependencies
echo "🔍 Checking dependencies..."

MISSING_DEPS=0

if ! command -v bun &> /dev/null; then
    echo "❌ Bun not installed"
    echo "   Install: curl -fsSL https://bun.sh/install | bash"
    MISSING_DEPS=1
fi

if ! command -v node &> /dev/null; then
    echo "❌ Node.js not installed"
    MISSING_DEPS=1
fi

if [[ $MISSING_DEPS -eq 1 ]]; then
    echo ""
    echo "⚠️  Missing dependencies. Install them first, then re-run this script."
    exit 1
fi

echo "✅ Dependencies satisfied"
echo ""

# Create plugin directory
mkdir -p "$HOME/.claude/plugins/marketplaces"
cd "$HOME/.claude/plugins/marketplaces"

# Clone the repo - pinned to specific commit for security/stability
# Using a known-good commit prevents supply chain attacks from upstream changes
CLAUDE_MEM_REPO="${CLAUDE_MEM_REPO:-https://github.com/thedotmack/claude-mem.git}"
CLAUDE_MEM_COMMIT="${CLAUDE_MEM_COMMIT:-1341e93fcab15b9caf48bc947d8521b4a97515d8}"

if [[ ! -d "thedotmack" ]]; then
    echo "Cloning claude-mem repository..."
    echo "   Repo: $CLAUDE_MEM_REPO"
    echo "   Commit: $CLAUDE_MEM_COMMIT (pinned for security)"
    echo ""
    git clone "$CLAUDE_MEM_REPO" thedotmack
    cd thedotmack
    git checkout "$CLAUDE_MEM_COMMIT" || {
        echo "⚠️  Warning: Could not checkout pinned commit"
        echo "   Falling back to main branch (less secure)"
        git checkout main
    }
    cd ..
fi

cd thedotmack

# Install dependencies
echo "Installing dependencies..."
bun install

# Start worker
echo ""
echo "Starting claude-mem worker..."
bun plugin/scripts/worker-service.cjs start

# Verify
echo ""
echo "🔍 Verifying installation..."
sleep 2

STATUS=$(bun plugin/scripts/worker-service.cjs status 2>&1 || true)
if echo "$STATUS" | grep -q "running"; then
    echo "✅ Claude-mem installed and running!"
    echo ""
    echo "$STATUS"
else
    echo "⚠️  Worker may not have started correctly"
    echo "Try: cd $PLUGIN_DIR && bun plugin/scripts/worker-service.cjs start"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📊 Claude-mem Info:"
echo ""
echo "Web UI:     http://localhost:37777"
echo "Database:   ~/.claude-mem/claude-mem.db"
echo "Plugin:     $PLUGIN_DIR"
echo ""
echo "Commands:"
echo "  Status: cd $PLUGIN_DIR && bun plugin/scripts/worker-service.cjs status"
echo "  Start:  cd $PLUGIN_DIR && bun plugin/scripts/worker-service.cjs start"
echo "  Stop:   cd $PLUGIN_DIR && bun plugin/scripts/worker-service.cjs stop"
echo ""
echo "⚠️  Remember: claude-mem is community-maintained, not official Anthropic software."
echo ""
echo "✅ Setup complete!"
```

### scripts/06-diagnostics.sh

```shell
#!/bin/bash
# 06-diagnostics.sh
# Health check and diagnostics for Claude Code setup

# Timeout function for commands that might hang
# Works on both macOS and Linux
run_with_timeout() {
    local timeout_secs=$1
    shift
    local cmd="$@"
    
    # Try gtimeout (macOS with coreutils), then timeout (Linux), then fallback
    if command -v gtimeout &>/dev/null; then
        gtimeout "$timeout_secs" $cmd 2>/dev/null
    elif command -v timeout &>/dev/null; then
        timeout "$timeout_secs" $cmd 2>/dev/null
    else
        # Fallback: run in background with kill
        $cmd &
        local pid=$!
        local count=0
        while kill -0 $pid 2>/dev/null && [ $count -lt $timeout_secs ]; do
            sleep 1
            count=$((count + 1))
        done
        if kill -0 $pid 2>/dev/null; then
            kill -9 $pid 2>/dev/null
            # Wait for killed process to prevent zombie - critical fix
            wait $pid 2>/dev/null
            return 124  # timeout exit code
        fi
        wait $pid 2>/dev/null
        return $?
    fi
}

echo "🔍 Claude Code Diagnostics"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Generated: $(date)"
echo ""

# System Info
echo "📦 SYSTEM"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "OS:        $(uname -s) $(uname -r)"
echo "Arch:      $(uname -m)"
echo "Shell:     $SHELL"
echo "User:      $USER"
echo "Home:      $HOME"
echo ""

# Claude Code
echo "📦 CLAUDE CODE"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
CLAUDE_BIN="$HOME/.local/bin/claude"

if [[ -f "$CLAUDE_BIN" ]]; then
    echo "Status:    ✅ Installed"
    echo "Version:   $($CLAUDE_BIN --version 2>/dev/null || echo 'unknown')"
    echo "Location:  $CLAUDE_BIN"
    
    # Check if in PATH
    if command -v claude &> /dev/null; then
        echo "PATH:      ✅ In PATH"
    else
        echo "PATH:      ⚠️  Not in PATH"
    fi
    
    # Auth status (with timeout to prevent hangs)
    AUTH_CHECK=$(run_with_timeout 5 $CLAUDE_BIN auth status 2>&1)
    AUTH_EXIT=$?
    if [ $AUTH_EXIT -eq 124 ]; then
        echo "Auth:      ⚠️  Check timed out (run 'claude auth status' manually)"
    elif [ $AUTH_EXIT -eq 0 ] && echo "$AUTH_CHECK" | grep -qi "authenticated\|logged in\|valid"; then
        echo "Auth:      ✅ Authenticated"
    else
        echo "Auth:      ❌ Not authenticated or unknown status"
    fi
else
    echo "Status:    ❌ Not installed"
fi
echo ""

# Config directories
echo "📦 CONFIGURATION"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "User config:    ~/.claude/"
if [[ -d "$HOME/.claude" ]]; then
    echo "  Status:       ✅ Exists"
    echo "  Settings:     $(test -f "$HOME/.claude/settings.json" && echo '✅' || echo '❌') settings.json"
    echo "  Agents:       $(ls -1 "$HOME/.claude/agents" 2>/dev/null | wc -l | tr -d ' ') subagents"
else
    echo "  Status:       ❌ Not found"
fi

echo ""
echo "Project config: .claude/"
if [[ -d ".claude" ]]; then
    echo "  Status:       ✅ Exists (in current dir)"
    echo "  Settings:     $(test -f ".claude/settings.json" && echo '✅' || echo '❌') settings.json"
    echo "  Agents:       $(ls -1 ".claude/agents" 2>/dev/null | wc -l | tr -d ' ') subagents"
else
    echo "  Status:       ℹ️  Not found in current directory"
fi

echo ""
echo "CLAUDE.md:      $(test -f "CLAUDE.md" && echo '✅ Found' || echo '❌ Not found in current dir')"
echo ""

# Subagents
echo "📦 SUBAGENTS"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
AGENTS_DIR="$HOME/.claude/agents"
if [[ -d "$AGENTS_DIR" ]]; then
    echo "Location:  $AGENTS_DIR"
    echo "Count:     $(ls -1 "$AGENTS_DIR"/*.md 2>/dev/null | wc -l | tr -d ' ')"
    echo ""
    echo "Installed agents:"
    for f in "$AGENTS_DIR"/*.md; do
        if [[ -f "$f" ]]; then
            name=$(grep -m1 "^name:" "$f" | sed 's/name: *//' | tr -d '\r')
            model=$(grep -m1 "^model:" "$f" | sed 's/model: *//' | tr -d '\r')
            echo "  - $name ($model)"
        fi
    done
else
    echo "Status:    ❌ No agents directory"
fi
echo ""

# Claude-mem
echo "📦 CLAUDE-MEM (Optional)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
PLUGIN_DIR="$HOME/.claude/plugins/marketplaces/thedotmack"

if [[ -d "$PLUGIN_DIR" ]]; then
    echo "Status:    ✅ Installed"
    echo "Location:  $PLUGIN_DIR"
    
    # Check worker
    cd "$PLUGIN_DIR" 2>/dev/null
    if command -v bun &>/dev/null; then
        WORKER_STATUS=$(bun plugin/scripts/worker-service.cjs status 2>&1 || echo "error")
        if echo "$WORKER_STATUS" | grep -q "running"; then
            echo "Worker:    ✅ Running"
            PID=$(echo "$WORKER_STATUS" | grep -o "PID: [0-9]*" | cut -d' ' -f2)
            PORT=$(echo "$WORKER_STATUS" | grep -o "Port: [0-9]*" | cut -d' ' -f2)
            echo "  PID:     $PID"
            echo "  Port:    $PORT"
            echo "  Web UI:  http://localhost:$PORT"
        else
            echo "Worker:    ❌ Not running"
        fi
    else
        echo "Worker:    ⚠️  Cannot check (bun not installed)"
    fi
    
    # Check database
    if [[ -f "$HOME/.claude-mem/claude-mem.db" ]]; then
        DB_SIZE=$(ls -lh "$HOME/.claude-mem/claude-mem.db" | awk '{print $5}')
        echo "Database:  ✅ $DB_SIZE"
    else
        echo "Database:  ❌ Not found"
    fi
else
    echo "Status:    ℹ️  Not installed (optional)"
fi
echo ""

# Dependencies
echo "📦 DEPENDENCIES"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Node.js:   $(node --version 2>/dev/null || echo '❌ Not installed')"
echo "Bun:       $(bun --version 2>/dev/null || echo '❌ Not installed')"
echo "Git:       $(git --version 2>/dev/null | cut -d' ' -f3 || echo '❌ Not installed')"
echo "curl:      $(curl --version 2>/dev/null | head -1 | cut -d' ' -f2 || echo '❌ Not installed')"
echo ""

# Recent sessions
echo "📦 RECENT ACTIVITY"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
PROJECTS_DIR="$HOME/.claude/projects"
if [[ -d "$PROJECTS_DIR" ]]; then
    echo "Projects directory: $PROJECTS_DIR"
    RECENT=$(ls -1t "$PROJECTS_DIR" 2>/dev/null | head -5)
    if [[ -n "$RECENT" ]]; then
        echo "Recent projects:"
        echo "$RECENT" | while read proj; do
            echo "  - $proj"
        done
    else
        echo "No recent projects"
    fi
else
    echo "No projects directory yet"
fi
echo ""

# Summary
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📊 HEALTH SUMMARY"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

ISSUES=0

if [[ ! -f "$CLAUDE_BIN" ]]; then
    echo "❌ Claude Code not installed"
    ISSUES=$((ISSUES + 1))
fi

if ! command -v claude &>/dev/null && [[ -f "$CLAUDE_BIN" ]]; then
    echo "⚠️  Claude Code not in PATH"
fi

if [[ ! -d "$HOME/.claude/agents" ]] || [[ $(ls -1 "$HOME/.claude/agents"/*.md 2>/dev/null | wc -l) -eq 0 ]]; then
    echo "⚠️  No subagents installed"
fi

if [[ $ISSUES -eq 0 ]]; then
    echo "✅ All systems operational!"
else
    echo ""
    echo "Run setup scripts to fix issues."
fi
```

### scripts/07-weekly-improvement-cron.sh

```shell
#!/bin/bash
# 07-weekly-improvement-cron.sh
# Weekly research and improvement suggestions for Claude Code workflow
# Designed to be run by Clawdbot cron job

# This script outputs a report that should be reviewed by a human before applying changes

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
OUTPUT_DIR="$SKILL_DIR/improvements"
DATE=$(date +%Y-%m-%d)
REPORT_FILE="$OUTPUT_DIR/report-$DATE.md"

mkdir -p "$OUTPUT_DIR"

cat > "$REPORT_FILE" << 'HEADER'
# Claude Code Weekly Improvement Report

Generated: DATE_PLACEHOLDER

This report contains research and suggestions for improving our Claude Code workflow.
**Review all suggestions before applying any changes.**

---

HEADER

sed -i '' "s/DATE_PLACEHOLDER/$(date)/" "$REPORT_FILE" 2>/dev/null || \
sed -i "s/DATE_PLACEHOLDER/$(date)/" "$REPORT_FILE"

# Section 1: Latest Documentation Changes
cat >> "$REPORT_FILE" << 'SECTION1'
## 1. Claude Code Documentation Updates

**Action Required:** Agent should check https://code.claude.com/docs for:
- New features announced
- Changed commands or APIs
- New best practices
- Deprecation notices

### Research Tasks:
- [ ] Check release notes / changelog
- [ ] Review subagents documentation for changes
- [ ] Check for new CLI flags or commands
- [ ] Look for new built-in agents

### Findings:
<!-- Agent fills this in -->

---

SECTION1

# Section 2: Community Insights
cat >> "$REPORT_FILE" << 'SECTION2'
## 2. Community Usage Patterns

**Action Required:** Agent should search for:
- X/Twitter: "claude code" tips, workflows, complaints
- Reddit: r/ClaudeAI for Claude Code discussions
- GitHub: Issues/discussions in anthropics repos
- YouTube: Recent Claude Code tutorials

### Research Tasks:
- [ ] Search X for "claude code" (last 7 days)
- [ ] Check r/ClaudeAI for popular Claude Code posts
- [ ] Look for common pain points users mention
- [ ] Find creative workflows others are using

### Findings:
<!-- Agent fills this in -->

---

SECTION2

# Section 3: Our Usage Patterns
cat >> "$REPORT_FILE" << 'SECTION3'
## 3. Our Own Usage Analysis

**Action Required:** Agent should review:
- Recent memory entries about Claude Code usage
- Common tasks we use Claude Code for
- Pain points we've encountered
- Workarounds we've discovered

### Research Tasks:
- [ ] Search memory for "claude code" entries
- [ ] Review recent coding sessions
- [ ] Identify repeated patterns
- [ ] Note any frustrations or workarounds

### Findings:
<!-- Agent fills this in -->

---

SECTION3

# Section 4: Suggested Improvements
cat >> "$REPORT_FILE" << 'SECTION4'
## 4. Suggested Improvements

Based on research, here are potential improvements:

### Subagent Updates
<!-- List any suggested changes to existing subagents -->

### New Subagents
<!-- Suggest new subagents based on needs -->

### Configuration Changes
<!-- Suggest settings.json or CLAUDE.md updates -->

### Workflow Changes
<!-- Suggest process improvements -->

### Skill Documentation Updates
<!-- Suggest SKILL.md updates -->

---

## 5. Action Items

**⚠️ REQUIRES HUMAN APPROVAL**

The following changes are suggested. Apply only after review:

| Change | File | Approved? |
|--------|------|-----------|
| <!-- Change 1 --> | <!-- File --> | [ ] |
| <!-- Change 2 --> | <!-- File --> | [ ] |

---

## How to Apply

After reviewing and approving changes:

1. For subagent updates:
   ```bash
   # Edit the agent file
   vim ~/.claude/agents/[agent-name].md
   ```

2. For new subagents:
   ```bash
   # Create new agent file
   vim ~/.claude/agents/[new-agent].md
   ```

3. For config changes:
   ```bash
   # Edit settings
   vim ~/.claude/settings.json
   ```

---

*Report generated by claude-code-mastery skill*
*Review before applying any changes*
SECTION4

echo "📋 Report generated: $REPORT_FILE"
echo ""
echo "This report template has been created."
echo "The Clawdbot agent should now:"
echo "1. Research the items in each section"
echo "2. Fill in the findings"
echo "3. Propose specific improvements"
echo "4. Wait for human approval before applying"
```

### scripts/08-troubleshoot.sh

```shell
#!/usr/bin/env bash
#
# Claude Code Troubleshooting Script
# Diagnoses common issues with Claude Code installation and configuration
#

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Counters
ISSUES_FOUND=0
WARNINGS_FOUND=0

echo -e "${BLUE}╔════════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║       Claude Code Troubleshooting Diagnostic                   ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Helper functions
check_pass() {
    echo -e "  ${GREEN}✓${NC} $1"
}

check_fail() {
    echo -e "  ${RED}✗${NC} $1"
    ((ISSUES_FOUND++))
}

check_warn() {
    echo -e "  ${YELLOW}⚠${NC} $1"
    ((WARNINGS_FOUND++))
}

check_info() {
    echo -e "  ${BLUE}ℹ${NC} $1"
}

# 1. Check Node.js
echo -e "${BLUE}1. Checking Node.js...${NC}"
if command -v node &>/dev/null; then
    NODE_VERSION=$(node --version | sed 's/v//')
    NODE_MAJOR=$(echo "$NODE_VERSION" | cut -d. -f1)
    if [ "$NODE_MAJOR" -ge 18 ]; then
        check_pass "Node.js $NODE_VERSION (requires 18+)"
    else
        check_fail "Node.js $NODE_VERSION is too old (requires 18+)"
        echo "       → Fix: Install Node.js 18+ from https://nodejs.org"
    fi
else
    check_fail "Node.js not found"
    echo "       → Fix: Install Node.js from https://nodejs.org"
fi
echo ""

# 2. Check Claude Code installation
echo -e "${BLUE}2. Checking Claude Code installation...${NC}"
if command -v claude &>/dev/null; then
    CLAUDE_PATH=$(which claude)
    check_pass "Claude Code found at: $CLAUDE_PATH"
    
    if claude --version &>/dev/null; then
        CLAUDE_VERSION=$(claude --version 2>/dev/null | head -1)
        check_pass "Version: $CLAUDE_VERSION"
    else
        check_warn "Could not determine Claude Code version"
    fi
else
    check_fail "Claude Code not found in PATH"
    echo "       → Fix: Add ~/.local/bin to PATH:"
    echo "         export PATH=\"\$HOME/.local/bin:\$PATH\""
fi
echo ""

# 3. Check PATH
echo -e "${BLUE}3. Checking PATH configuration...${NC}"
if [[ ":$PATH:" == *":$HOME/.local/bin:"* ]]; then
    check_pass "~/.local/bin is in PATH"
else
    check_warn "~/.local/bin is not in PATH"
    echo "       → Fix: Add to your shell config:"
    echo "         echo 'export PATH=\"\$HOME/.local/bin:\$PATH\"' >> ~/.zshrc"
fi
echo ""

# 4. Check authentication
echo -e "${BLUE}4. Checking authentication...${NC}"
AUTH_FILE="$HOME/.config/claude-code/auth.json"
AUTH_FILE_ALT="$HOME/.claude.json"

if [ -f "$AUTH_FILE" ]; then
    check_pass "Auth file exists: $AUTH_FILE"
elif [ -f "$AUTH_FILE_ALT" ]; then
    check_pass "Auth file exists: $AUTH_FILE_ALT"
else
    check_warn "No auth file found - may need to login"
    echo "       → Fix: Run 'claude' and complete authentication"
fi
echo ""

# 5. Check network connectivity
echo -e "${BLUE}5. Checking network connectivity...${NC}"
if curl -s --connect-timeout 5 https://api.anthropic.com &>/dev/null; then
    check_pass "Can reach api.anthropic.com"
else
    check_fail "Cannot reach api.anthropic.com"
    echo "       → Check: VPN, firewall, or proxy settings"
fi
echo ""

# 6. Check for common environment issues
echo -e "${BLUE}6. Checking environment...${NC}"

# Check for proxy settings
if [ -n "$ALL_PROXY" ]; then
    check_warn "ALL_PROXY is set (may cause issues with SOCKS5)"
    echo "       → If using SOCKS5, try: unset ALL_PROXY"
fi

if [ -n "$HTTP_PROXY" ] || [ -n "$HTTPS_PROXY" ]; then
    check_info "Proxy configured: ${HTTP_PROXY:-$HTTPS_PROXY}"
fi

# Check WSL
if grep -qi microsoft /proc/version 2>/dev/null; then
    check_info "Running in WSL"
    
    # Check if using Windows npm
    NPM_PATH=$(which npm 2>/dev/null || echo "")
    if [[ "$NPM_PATH" == /mnt/* ]]; then
        check_warn "Using Windows npm in WSL"
        echo "       → Fix: Install npm via nvm in WSL"
    fi
fi

echo ""

# 7. Check claude-mem (if installed)
echo -e "${BLUE}7. Checking claude-mem (optional)...${NC}"
if pgrep -f "worker-service" >/dev/null 2>&1; then
    check_pass "claude-mem worker is running"
else
    check_info "claude-mem worker not running (optional)"
fi

CLAUDE_MEM_DIR="$HOME/.claude/plugins/marketplaces/thedotmack"
if [ -d "$CLAUDE_MEM_DIR" ]; then
    check_pass "claude-mem plugin installed"
else
    check_info "claude-mem not installed (optional)"
fi
echo ""

# 8. Check ripgrep (for search)
echo -e "${BLUE}8. Checking ripgrep (for search/discovery)...${NC}"
if command -v rg &>/dev/null; then
    RG_VERSION=$(rg --version | head -1)
    check_pass "ripgrep installed: $RG_VERSION"
else
    check_warn "ripgrep not installed (search may be limited)"
    echo "       → Fix: brew install ripgrep (macOS)"
    echo "               apt install ripgrep (Ubuntu)"
fi
echo ""

# 9. Check disk space
echo -e "${BLUE}9. Checking disk space...${NC}"
DISK_FREE=$(df -h ~ | tail -1 | awk '{print $4}')
check_info "Available disk space: $DISK_FREE"
echo ""

# 10. Summary
echo -e "${BLUE}═══════════════════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}Summary${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════════════════${NC}"

if [ $ISSUES_FOUND -eq 0 ] && [ $WARNINGS_FOUND -eq 0 ]; then
    echo -e "${GREEN}✓ All checks passed! Claude Code should work correctly.${NC}"
elif [ $ISSUES_FOUND -eq 0 ]; then
    echo -e "${YELLOW}⚠ $WARNINGS_FOUND warning(s) found, but no critical issues.${NC}"
else
    echo -e "${RED}✗ $ISSUES_FOUND issue(s) and $WARNINGS_FOUND warning(s) found.${NC}"
    echo ""
    echo "Recommended actions:"
    echo "  1. Fix the issues marked with ✗ above"
    echo "  2. Run 'claude doctor' for more detailed diagnostics"
    echo "  3. See docs/troubleshooting.md for solutions"
fi

echo ""
echo "For more help:"
echo "  • Run: claude doctor"
echo "  • Docs: https://code.claude.com/docs/en/troubleshooting"
echo "  • Report bugs: /bug command in Claude Code"
echo ""
```

### scripts/uninstall.sh

```shell
#!/bin/bash
# uninstall.sh
# Clean removal of Claude Code Mastery components

set -e

echo "🗑️  Claude Code Mastery Uninstaller"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Parse arguments
FORCE=0
KEEP_CLAUDE_CODE=0
while [[ $# -gt 0 ]]; do
    case $1 in
        --force|-f)
            FORCE=1
            shift
            ;;
        --keep-claude-code)
            KEEP_CLAUDE_CODE=1
            shift
            ;;
        --help|-h)
            echo "Usage: $0 [OPTIONS]"
            echo ""
            echo "Options:"
            echo "  --force, -f         Skip confirmation prompts"
            echo "  --keep-claude-code  Don't remove Claude Code CLI itself"
            echo "  --help, -h          Show this help message"
            echo ""
            echo "This script removes:"
            echo "  - Subagents installed by this skill"
            echo "  - Claude-mem plugin (if installed)"
            echo "  - Claude Code CLI (unless --keep-claude-code)"
            echo ""
            echo "This script does NOT remove:"
            echo "  - Your ~/.claude/settings.json"
            echo "  - Your ~/.claude/projects/ history"
            echo "  - Any project-level .claude/ directories"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            echo "Use --help for usage information"
            exit 1
            ;;
    esac
done

# Confirmation
if [[ $FORCE -eq 0 ]]; then
    echo "This will remove:"
    echo "  - Subagents from ~/.claude/agents/"
    echo "  - Claude-mem plugin from ~/.claude/plugins/"
    if [[ $KEEP_CLAUDE_CODE -eq 0 ]]; then
        echo "  - Claude Code CLI from ~/.local/bin/claude"
    fi
    echo ""
    read -p "Are you sure? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborted."
        exit 0
    fi
fi

echo ""

# Track what we remove
REMOVED=0

# 1. Stop claude-mem worker if running
PLUGIN_DIR="$HOME/.claude/plugins/marketplaces/thedotmack"
if [[ -d "$PLUGIN_DIR" ]]; then
    echo "🛑 Stopping claude-mem worker..."
    cd "$PLUGIN_DIR"
    if command -v bun &>/dev/null; then
        bun plugin/scripts/worker-service.cjs stop 2>/dev/null || true
    fi
    cd - >/dev/null
fi

# Kill any orphan claude-mem processes
if pgrep -f "claude-mem" >/dev/null 2>&1; then
    echo "🛑 Killing orphan claude-mem processes..."
    pkill -f "claude-mem" 2>/dev/null || true
    echo "   Killed orphan processes"
fi

# Kill any worker processes on the default port
if pgrep -f "worker-service" >/dev/null 2>&1; then
    echo "🛑 Killing worker-service processes..."
    pkill -f "worker-service" 2>/dev/null || true
fi

# 2. Remove subagents installed by this skill
AGENTS_DIR="$HOME/.claude/agents"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
AGENTS_SRC="$SKILL_DIR/agents"

if [[ -d "$AGENTS_DIR" ]] && [[ -d "$AGENTS_SRC" ]]; then
    echo "🗑️  Removing subagents..."
    for agent_file in "$AGENTS_SRC"/*.md; do
        if [[ -f "$agent_file" ]]; then
            filename=$(basename "$agent_file")
            dest_file="$AGENTS_DIR/$filename"
            if [[ -f "$dest_file" ]]; then
                rm "$dest_file"
                echo "   Removed: $filename"
                REMOVED=$((REMOVED + 1))
            fi
        fi
    done
fi

# 3. Remove claude-mem plugin
if [[ -d "$PLUGIN_DIR" ]]; then
    echo "🗑️  Removing claude-mem plugin..."
    rm -rf "$PLUGIN_DIR"
    REMOVED=$((REMOVED + 1))
    echo "   Removed: $PLUGIN_DIR"
fi

# 4. Remove claude-mem database (optional - prompt user)
if [[ -d "$HOME/.claude-mem" ]]; then
    if [[ $FORCE -eq 1 ]]; then
        rm -rf "$HOME/.claude-mem"
        echo "   Removed: ~/.claude-mem (database)"
        REMOVED=$((REMOVED + 1))
    else
        read -p "Remove claude-mem database (~/.claude-mem)? (y/N) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            rm -rf "$HOME/.claude-mem"
            echo "   Removed: ~/.claude-mem"
            REMOVED=$((REMOVED + 1))
        else
            echo "   Kept: ~/.claude-mem"
        fi
    fi
fi

# 5. Remove Claude Code CLI
if [[ $KEEP_CLAUDE_CODE -eq 0 ]]; then
    CLAUDE_BIN="$HOME/.local/bin/claude"
    if [[ -f "$CLAUDE_BIN" ]]; then
        echo "🗑️  Removing Claude Code CLI..."
        rm "$CLAUDE_BIN"
        REMOVED=$((REMOVED + 1))
        echo "   Removed: $CLAUDE_BIN"
    fi
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📊 Summary"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   Removed: $REMOVED items"
echo ""
echo "Preserved (not removed):"
echo "  - ~/.claude/settings.json (your settings)"
echo "  - ~/.claude/projects/ (session history)"
echo "  - Project .claude/ directories"
echo ""
echo "✅ Uninstall complete!"
```

