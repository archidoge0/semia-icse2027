---
name: unifai-trading-suite
description: "AI-powered trading insights suite: prediction markets (Polymarket/Kalshi) and social sentiment signals powered by UnifAI."
version: 1.0.0
homepage: https://github.com/zbruceli/trading
user-invocable: true
metadata: {"moltbot":{"emoji":"📈","requires":{"env":["UNIFAI_API_KEY","GOOGLE_API_KEY"]},"primaryEnv":"UNIFAI_API_KEY"}}
---

# UnifAI Trading Suite

A comprehensive suite for AI-driven trading analysis, aggregating prediction markets and social signals.

## 🛠️ Included Tools

### 1. Prediction Trader
Compare probabilities across Polymarket and Kalshi.
```bash
python3 {baseDir}/skills/prediction-trader/scripts/trader.py analyze "bitcoin"
```

### 2. Kalshi Trader
Regulated US economic indicators (Fed Rates, CPI).
```bash
python3 {baseDir}/skills/kalshi-trader/scripts/kalshi.py fed
```

### 3. Social Signals
Analyze KOL mentions and sentiment via UnifAI.
```bash
python3 {baseDir}/skills/social-signals/scripts/signals.py trending
```

## 🔐 Setup
Requires `UNIFAI_API_KEY` (from unifAI) and `GOOGLE_API_KEY` (for analysis).

## 🚀 Installation
```bash
clawdhub install unifai-trading-suite
```

## [Additional Markdown]

### CLAUDE.md

# AI Trader for Prediction Market

## Project Overview

An AI-powered trading agent for prediction markets that leverages LLMs (Google Gemini 3.0 Flash) to create and execute trading strategies based on social network signals and on-chain analysis.

## Project Phases

### Phase 1: UnifAI SDK Experimentation
- Evaluate UnifAI SDK for dynamic tool discovery and agent-to-agent communication
- Build trading strategy creation workflows using Google Gemini 3.0 Flash
- Integrate social network signal processing (Twitter/X, Discord, Telegram)
- Implement on-chain data analysis for market sentiment
- Create reusable toolkits for market data retrieval and trade execution

### Phase 2: Moltbot Skills Integration ✅
- Package trading strategies as Moltbot-compatible Skills
- Create SKILL.md files with proper YAML frontmatter
- Implement skill gating for API keys and dependencies
- Deploy skills to workspace or managed skill directories

**Implemented Skills:**
- `prediction-trader` - Main trading assistant across platforms
- `kalshi-trader` - Kalshi-specific prediction markets
- `polymarket-trader` - Polymarket-specific prediction markets
- `social-signals` - Social signal analysis (KOLs, sentiment, news)

## Technology Stack

- **LLM**: Google Gemini 3.0 Flash (via LiteLLM/OpenRouter)
- **Agent Framework**: UnifAI SDK (`unifai-sdk`)
- **Skills Platform**: Moltbot (AgentSkills-compatible)
- **Language**: Python 3.10+

## Directory Structure

```
trading/
├── CLAUDE.md              # This file
├── src/
│   ├── agents/            # UnifAI agent implementations
│   │   ├── trading_agent.py   # Main trading agent with social signals
│   │   └── basic_agent.py     # Simple agent example
│   ├── api/               # Web API and frontend
│   │   ├── server.py          # FastAPI server
│   │   └── static/            # HTML/JS frontend
│   ├── markets/           # Prediction market clients
│   │   ├── kalshi.py          # Kalshi API client
│   │   └── polymarket.py      # Polymarket via UnifAI
│   ├── toolkits/          # Custom UnifAI toolkits
│   ├── strategies/        # Trading strategy logic
│   ├── signals/           # Social & on-chain signal processors
│   │   └── social.py          # Social signal processor
│   └── utils/             # Shared utilities
├── skills/                # Moltbot skill definitions (Phase 2)
│   ├── prediction-trader/ # Main trading skill
│   │   ├── SKILL.md
│   │   └── scripts/trader.py
│   ├── kalshi-trader/     # Kalshi markets skill
│   │   ├── SKILL.md
│   │   └── scripts/kalshi.py
│   ├── polymarket-trader/ # Polymarket skill
│   │   ├── SKILL.md
│   │   └── scripts/polymarket.py
│   └── social-signals/    # Social analysis skill
│       ├── SKILL.md
│       └── scripts/signals.py
├── tests/
├── config/
│   └── settings.py        # Pydantic configuration
└── requirements.txt
```

## Key Dependencies

```
unifai-sdk>=0.3.3
litellm
google-generativeai
aiohttp
web3  # for on-chain analysis
```

## UnifAI SDK Usage Patterns

### Dynamic Tools for Strategy Discovery
```python
import unifai

tools = unifai.Tools(api_key=os.getenv('UNIFAI_AGENT_API_KEY'))
dynamic_tools = await tools.get_tools(dynamic_tools=True)
```

### Creating Trading Toolkits
```python
toolkit = unifai.Toolkit(api_key=os.getenv('UNIFAI_TOOLKIT_API_KEY'))

@toolkit.action(
    action="execute_trade",
    action_description='Execute a prediction market trade',
    payload_description={
        "market_id": {"type": "string"},
        "position": {"type": "string", "enum": ["yes", "no"]},
        "amount": {"type": "number"}
    },
)
async def execute_trade(ctx: unifai.ActionContext, payload={}):
    # Trade execution logic
    pass

await toolkit.run()
```

### LLM Integration with Gemini 3
```python
# Model is configurable via LLM_MODEL environment variable
DEFAULT_MODEL = os.getenv("LLM_MODEL", "gemini/gemini-3-flash-preview")

response = await litellm.acompletion(
    model=DEFAULT_MODEL,
    messages=[{"content": query, "role": "user"}],
    tools=await tools.get_tools(),
    temperature=1.0,  # Required for Gemini 3 to avoid looping
)
results = await tools.call_tools(response.choices[0].message.tool_calls)
```

### Gemini 3 Requirements

**Thought Signatures**: Gemini 3 requires "thought signatures" for multi-turn function calling. LiteLLM 1.80.5+ handles this automatically by:
- Storing signatures in `tool_call.id` (format: `call_xxx__thought__<signature>`)
- Preserving signatures when using `message.model_dump()` in conversation history

**Temperature**: Always use `temperature=1.0` (default for Gemini 3). Lower values can cause infinite loops or degraded reasoning.

**LiteLLM Version**: Requires LiteLLM >= 1.80.5 for Gemini 3 thought signature support.

## Moltbot Skill Structure

Skills should follow this format in `skills/<skill-name>/SKILL.md`:

```markdown
---
name: prediction-trader
description: AI-powered prediction market trading assistant
homepage: https://github.com/zbruceli/trading
user-invocable: true
---

# Prediction Trader Skill

Instructions for the agent on how to use trading tools...
```

### Skill Metadata (JSON in SKILL.md)
```json
{
  "moltbot": {
    "requires": {
      "env": ["UNIFAI_AGENT_API_KEY", "PREDICTION_MARKET_API_KEY"]
    },
    "primaryEnv": "UNIFAI_AGENT_API_KEY"
  }
}
```

## Environment Variables

```bash
# UnifAI
UNIFAI_AGENT_API_KEY=       # For using toolkits in agents
UNIFAI_TOOLKIT_API_KEY=     # For creating toolkits

# LLM
LLM_MODEL=gemini/gemini-3-flash-preview  # LiteLLM model identifier
GOOGLE_API_KEY=             # Gemini API key
OPENROUTER_API_KEY=         # Alternative: OpenRouter

# Prediction Markets
POLYMARKET_API_KEY=         # If using Polymarket
MANIFOLD_API_KEY=           # If using Manifold Markets

# On-chain
ALCHEMY_API_KEY=            # Or Infura for blockchain data
```

## Development Guidelines

### Code Style
- Use async/await for all I/O operations
- Type hints required for all function signatures
- Follow PEP 8 with 100 char line limit
- Use pydantic for data validation

### Testing
- Unit tests for strategy logic
- Integration tests for API interactions
- Mock external services in tests

### Error Handling
- Graceful degradation when signals unavailable
- Retry logic for transient API failures
- Position limits to prevent runaway losses

## Current Implementation

### Trading Agent (`src/agents/trading_agent.py`)
Two-phase workflow agent with social signal integration:

```python
from src.agents import TradingAgent

agent = TradingAgent()

# Comprehensive token analysis (price + social + news)
analysis = await agent.analyze_token("SOL")

# Get trending tokens from KOL discussions
trending = await agent.get_trending_signals()

# Market sentiment for a topic
sentiment = await agent.get_market_sentiment("Bitcoin ETF")

# Custom queries
response = await agent.chat("Get ETH price and recent news")
```

### Social Signal Processor (`src/signals/social.py`)
Dedicated processor for social signals via UnifAI:

```python
from src.signals import SocialSignalProcessor

processor = SocialSignalProcessor()

# Get token sentiment
sentiment = await processor.get_token_sentiment("ETH")

# Get trending tokens from KOLs
trending = await processor.get_trending_tokens(time_window="24h")

# Search crypto news
news = await processor.get_crypto_news("Polymarket prediction")

# Get event summary from social mentions
events = await processor.get_event_summary("Bitcoin", time_window="24h")
```

### Available UnifAI Tools for Signals

| Tool | Description |
|------|-------------|
| `Birdeye--174--RetrieveTheLatestPrice` | Token prices on Solana, Ethereum, BSC, etc. |
| `TokenAnalysis--25--analyzeToken` | Comprehensive analysis with social metrics |
| `Elfa--18--getTrendingTokens` | Trending tokens from KOL discussions on X |
| `Elfa--18--getEventSummary` | Event summaries from social mentions |
| `SerpAPI--21--newsSearch` | Google News search for crypto topics |
| `polymarket--127--getEventsByCategory` | Prediction market events |

## Key Concepts

### Signal Sources
1. **Social Signals**: KOL mentions (Elfa), token sentiment (TokenAnalysis)
2. **News Signals**: Google News via SerpAPI
3. **Market Signals**: Price data (Birdeye), prediction markets (Polymarket)
4. **On-chain Signals**: Wallet movements, smart contract interactions (planned)

### Agent Workflow
1. **Tool Discovery**: Search UnifAI for relevant tools
2. **Signal Collection**: Fetch price, social, and news data
3. **Signal Synthesis**: LLM combines signals into analysis
4. **Response**: Structured output with signal sources

### Strategy Components
1. **Signal Aggregator**: Combines multiple signal sources
2. **Risk Manager**: Position sizing and stop-loss logic
3. **Executor**: Trade execution with slippage protection

## Prediction Market Integrations

### Polymarket (via UnifAI)

Polymarket tools are available through UnifAI SDK with full trading capabilities:

```python
from src.agents.trading_agent import TradingAgent

agent = TradingAgent()

# Get trending prediction markets
response = await agent.chat("Get trending events on Polymarket")

# Search for specific markets
response = await agent.chat("Search Polymarket for Bitcoin price predictions")

# Get crypto markets
response = await agent.chat("Get crypto prediction markets on Polymarket")
```

**Available Polymarket Tools (via UnifAI):**

| Tool | Description |
|------|-------------|
| `polymarket--127--search` | Search markets by text query |
| `polymarket--127--searchPolymarketMarkets` | Filter markets with options |
| `polymarket--127--searchPolymarketEvents` | Search events with filters |
| `polymarket--127--getEventsByCategory` | Get events: trending, politics, crypto, etc. |
| `polymarket--127--getPrices` | Get prices for token IDs |
| `polymarket--127--getOrderBooks` | Get orderbook data |
| `polymarket--127--limitOrderBuy/Sell` | Place limit orders |
| `polymarket--127--marketOrderBuy/Sell` | Place market orders |

### Kalshi (Direct API)

Kalshi is a CFTC-regulated prediction market. We have a direct API client since UnifAI doesn't have Kalshi tools:

```python
from src.markets import KalshiClient

client = KalshiClient()

# Get Fed interest rate markets
fed_markets = await client.get_fed_markets(limit=10)

# Get GDP/economics markets
econ_markets = await client.get_economics_markets(limit=10)

# Search markets
results = await client.search_markets("bitcoin", limit=5)

# Get all available series
series = await client.get_all_series()

await client.close()
```

**Kalshi API Endpoints:**
- Base URL: `https://api.elections.kalshi.com/trade-api/v2`
- Public endpoints (no auth): `/markets`, `/events`, `/series`, `/orderbook`
- Trading endpoints require API key

**Key Kalshi Series:**
| Series | Description |
|--------|-------------|
| `KXFED` | Federal Reserve interest rate decisions |
| `KXGDP` | US GDP predictions |
| `KXCPI` | Consumer Price Index |
| `KXBTC` | Bitcoin price markets |

### Comparison

| Feature | Polymarket | Kalshi |
|---------|------------|--------|
| Regulation | Offshore (Polygon) | CFTC-regulated (US) |
| UnifAI Support | Full tools available | No (direct API) |
| Market Types | Crypto, politics, sports | Economics, politics, events |
| Trading | USDC.e on Polygon | USD |
| API Auth | Required for trading | Required for trading |

## Running the Agent

```bash
# Activate virtual environment
source venv/bin/activate

# Run demo with social signals
python -m src.agents.trading_agent --demo

# Interactive mode
python -m src.agents.trading_agent

# Test social signal processor
python -m src.signals.social

# Test Kalshi client
python -m src.markets.kalshi

# Start web frontend (port 8080)
uvicorn src.api.server:app --port 8080
```

## Web Frontend

A simple web interface is available at `http://localhost:8080`:

```bash
uvicorn src.api.server:app --port 8080
```

Features:
- Chat interface for trading queries
- Quick actions: trending tokens, available tools
- Token analyzer with price and social signals
- Example queries for common use cases

## Moltbot Skills (Phase 2)

Skills are packaged as AgentSkills-compatible SKILL.md files with Python scripts.

### Installation

Copy skills to your Moltbot skills directory:
```bash
# Per-workspace
cp -r skills/* <workspace>/skills/

# Shared (all workspaces)
cp -r skills/* ~/.clawdbot/skills/
```

### Available Skills

#### prediction-trader
Main trading assistant with cross-platform analysis.
```bash
# Compare markets across platforms
python3 skills/prediction-trader/scripts/trader.py compare "bitcoin"

# Get trending markets
python3 skills/prediction-trader/scripts/trader.py trending

# Full topic analysis
python3 skills/prediction-trader/scripts/trader.py analyze "Fed rates"
```

#### kalshi-trader
CFTC-regulated prediction market queries.
```bash
# Fed interest rate markets
python3 skills/kalshi-trader/scripts/kalshi.py fed

# Economics (GDP, CPI)
python3 skills/kalshi-trader/scripts/kalshi.py economics

# Search markets
python3 skills/kalshi-trader/scripts/kalshi.py search "inflation"
```

#### polymarket-trader
Polymarket prediction market queries.
```bash
# Trending events
python3 skills/polymarket-trader/scripts/polymarket.py trending

# Crypto markets
python3 skills/polymarket-trader/scripts/polymarket.py crypto

# Search markets
python3 skills/polymarket-trader/scripts/polymarket.py search "election"
```

#### social-signals
Social signal analysis for crypto.
```bash
# Trending tokens from KOLs
python3 skills/social-signals/scripts/signals.py trending

# Token sentiment
python3 skills/social-signals/scripts/signals.py sentiment "SOL"

# Crypto news
python3 skills/social-signals/scripts/signals.py news "Bitcoin ETF"
```

### Skill Requirements

| Skill | Required Env Vars |
|-------|-------------------|
| prediction-trader | UNIFAI_AGENT_API_KEY, GOOGLE_API_KEY |
| kalshi-trader | (none - public API) |
| polymarket-trader | UNIFAI_AGENT_API_KEY, GOOGLE_API_KEY |
| social-signals | UNIFAI_AGENT_API_KEY, GOOGLE_API_KEY |

### SKILL.md Format

Skills follow the AgentSkills specification:
```markdown
---
name: skill-name
description: Brief description
homepage: https://github.com/zbruceli/trading
user-invocable: true
metadata: {"moltbot":{"emoji":"📈","requires":{"env":["API_KEY"]},"primaryEnv":"API_KEY"}}
---

# Skill Name

Instructions and command documentation...
```

## References

- [UnifAI SDK Documentation](https://github.com/unifai-network/unifai-sdk-py)
- [Moltbot Skills Documentation](https://docs.molt.bot/tools/skills)
- [AgentSkills Specification](https://github.com/agentskills/agentskills)
- [LiteLLM Documentation](https://docs.litellm.ai/)
- [Google Gemini API](https://ai.google.dev/docs)
- [Kalshi API Documentation](https://docs.kalshi.com)
- [Polymarket Documentation](https://docs.polymarket.com)

### README.md

# AI Trader for Prediction Markets

An AI-powered trading agent for prediction markets that leverages LLMs to create and execute trading strategies based on social network signals and on-chain analysis.

## Features

- **Multi-Platform Support**: Trade on Polymarket and Kalshi prediction markets
- **Social Signal Analysis**: Track KOL mentions, sentiment, and trending tokens
- **LLM-Powered Strategies**: Uses Google Gemini 3.0 Flash for intelligent analysis
- **UnifAI Integration**: Dynamic tool discovery and agent-to-agent communication
- **Web Interface**: Simple chat-based frontend for trading queries
- **Moltbot Skills**: Packaged as reusable skills for AI agents

## Quick Start

### Prerequisites

- Python 3.10+
- UnifAI API key (for social signals and Polymarket)
- Google API key (for Gemini LLM)

### Installation

```bash
# Clone the repository
git clone https://github.com/zbruceli/trading.git
cd trading

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Environment Variables

```bash
export UNIFAI_AGENT_API_KEY="your-unifai-key"
export GOOGLE_API_KEY="your-google-key"
export LLM_MODEL="gemini/gemini-3-flash-preview"
```

### Running

```bash
# Run the trading agent demo
python -m src.agents.trading_agent --demo

# Interactive mode
python -m src.agents.trading_agent

# Start web interface
uvicorn src.api.server:app --port 8080
```

## Usage

### Trading Agent

```python
from src.agents import TradingAgent

agent = TradingAgent()

# Analyze a token with price + social + news signals
analysis = await agent.analyze_token("SOL")

# Get trending tokens from KOL discussions
trending = await agent.get_trending_signals()

# Natural language queries
response = await agent.chat("Get ETH price and recent news")
```

### Kalshi Markets

```python
from src.markets import KalshiClient

client = KalshiClient()

# Get Fed interest rate markets
fed_markets = await client.get_fed_markets(limit=10)

# Search markets
results = await client.search_markets("bitcoin", limit=5)
```

### Social Signals

```python
from src.signals import SocialSignalProcessor

processor = SocialSignalProcessor()

# Get token sentiment
sentiment = await processor.get_token_sentiment("ETH")

# Get trending tokens from KOLs
trending = await processor.get_trending_tokens(time_window="24h")
```

## Prediction Market Integrations

| Platform | Integration | Market Types |
|----------|-------------|--------------|
| **Polymarket** | UnifAI SDK | Crypto, politics, sports |
| **Kalshi** | Direct API | Economics, politics, events |

## Project Structure

```
trading/
├── src/
│   ├── agents/        # Trading agents
│   ├── api/           # Web API & frontend
│   ├── markets/       # Market clients (Kalshi, Polymarket)
│   ├── signals/       # Social signal processors
│   └── strategies/    # Trading strategies
├── skills/            # Moltbot skill definitions
└── tests/
```

## Moltbot Skills

Pre-packaged skills for AI agent platforms:

- `prediction-trader` - Cross-platform trading assistant
- `kalshi-trader` - Kalshi market queries
- `polymarket-trader` - Polymarket integration
- `social-signals` - Social signal analysis

See [CLAUDE.md](CLAUDE.md) for detailed skill documentation.

## Technology Stack

- **LLM**: Google Gemini 3.0 Flash (via LiteLLM)
- **Agent Framework**: UnifAI SDK
- **Skills Platform**: Moltbot (AgentSkills-compatible)
- **Language**: Python 3.10+

## License

MIT

## References

- [UnifAI SDK](https://github.com/unifai-network/unifai-sdk-py)
- [LiteLLM](https://docs.litellm.ai/)
- [Kalshi API](https://docs.kalshi.com)
- [Polymarket](https://docs.polymarket.com)

### skills/kalshi-trader/SKILL.md

---
name: kalshi-trader
description: Query Kalshi prediction markets - Fed rates, GDP, CPI, economics, and regulated event contracts
homepage: https://kalshi.com
user-invocable: true
metadata: {"moltbot":{"emoji":"🏛️","requires":{}}}
---

# Kalshi Trader

Query Kalshi, the CFTC-regulated US prediction market for economics, politics, and event contracts.

## About Kalshi

Kalshi is the first legal, regulated prediction market in the United States, approved by the CFTC. It offers event contracts on:
- Federal Reserve interest rate decisions
- GDP and economic indicators
- Inflation (CPI) data
- Political events
- Weather and natural events

## Commands

### Federal Reserve Markets
```bash
python3 {baseDir}/scripts/kalshi.py fed [limit]
```
Get Fed interest rate prediction markets (KXFED series).

### Economics Markets
```bash
python3 {baseDir}/scripts/kalshi.py economics [limit]
```
Get GDP, CPI, and other economics markets.

### Trending Markets
```bash
python3 {baseDir}/scripts/kalshi.py trending [limit]
```
Get high-volume trending markets.

### Search Markets
```bash
python3 {baseDir}/scripts/kalshi.py search "<query>" [limit]
```
Search markets by keyword.

### Get All Series
```bash
python3 {baseDir}/scripts/kalshi.py series
```
List all available market series.

## Output Format

Results include:
- Market title/question
- YES price (probability)
- Trading volume
- Market ticker
- Status (open/closed)

## Key Market Series

| Series | Description |
|--------|-------------|
| KXFED | Federal Reserve interest rate decisions |
| KXGDP | US GDP predictions |
| KXCPI | Consumer Price Index / Inflation |
| KXBTC | Bitcoin price brackets |

## Example Usage

**User**: "What are the Fed rate predictions?"

**Assistant**: I'll fetch the Federal Reserve markets from Kalshi.

```bash
python3 {baseDir}/scripts/kalshi.py fed
```

**User**: "Search for inflation markets"

**Assistant**: Let me search Kalshi for inflation-related markets.

```bash
python3 {baseDir}/scripts/kalshi.py search "inflation"
```

## API Information

- **Base URL**: `https://api.elections.kalshi.com/trade-api/v2`
- **Authentication**: Not required for read operations
- **Rate Limits**: Standard API rate limits apply
- **Documentation**: https://docs.kalshi.com

## Notes

- This tool is read-only (trading requires API key authentication)
- Prices shown as decimals (0.75 = 75% probability)
- Volume represents total contracts traded
- Markets settle to $1.00 (YES) or $0.00 (NO)
- US-regulated, available to US residents

### skills/polymarket-trader/SKILL.md

---
name: polymarket-trader
description: Query Polymarket prediction markets - trending events, crypto, politics, sports, and search
homepage: https://polymarket.com
user-invocable: true
metadata: {"moltbot":{"emoji":"🔮","requires":{"env":["UNIFAI_AGENT_API_KEY","GOOGLE_API_KEY"]},"primaryEnv":"UNIFAI_AGENT_API_KEY"}}
---

# Polymarket Trader

Query Polymarket, the leading decentralized prediction market on Polygon blockchain.

## About Polymarket

Polymarket is a decentralized prediction market platform where users can trade on the outcomes of real-world events. It operates on the Polygon blockchain using USDC.e for settlements.

## Commands

### Trending Events
```bash
python3 {baseDir}/scripts/polymarket.py trending
```
Get currently trending prediction events.

### Crypto Markets
```bash
python3 {baseDir}/scripts/polymarket.py crypto
```
Get cryptocurrency-related prediction markets.

### Politics Markets
```bash
python3 {baseDir}/scripts/polymarket.py politics
```
Get political prediction markets.

### Search Markets
```bash
python3 {baseDir}/scripts/polymarket.py search "<query>"
```
Search markets by keyword.

### Category Markets
```bash
python3 {baseDir}/scripts/polymarket.py category <name>
```
Get markets by category (trending, new, politics, crypto, tech, culture, sports, world, economy).

## Output Format

Results include:
- Event/market title
- YES/NO prices (probability)
- Trading volume
- Liquidity
- End date

## Categories

| Category | Description |
|----------|-------------|
| trending | Most popular markets |
| new | Recently created markets |
| politics | Political events and elections |
| crypto | Cryptocurrency predictions |
| tech | Technology sector events |
| culture | Entertainment and culture |
| sports | Sports outcomes |
| world | Global events |
| economy | Economic indicators |

## Example Usage

**User**: "What's trending on Polymarket?"

**Assistant**: I'll fetch the trending events from Polymarket.

```bash
python3 {baseDir}/scripts/polymarket.py trending
```

**User**: "Search for Bitcoin markets"

**Assistant**: Let me search Polymarket for Bitcoin-related markets.

```bash
python3 {baseDir}/scripts/polymarket.py search "bitcoin"
```

## Requirements

- `UNIFAI_AGENT_API_KEY` - UnifAI SDK key for Polymarket tools
- `GOOGLE_API_KEY` - Gemini API key for LLM processing

## API Information

- **Data Source**: UnifAI Polymarket tools (toolkit ID: 127)
- **Available Tools**: search, getEventsByCategory, getPrices, getOrderBooks
- **Rate Limits**: UnifAI API rate limits apply

## Notes

- This tool is read-only (trading requires wallet authentication)
- Prices shown as decimals (0.75 = 75% probability)
- Markets settle on Polygon blockchain
- USDC.e used for trading
- Not available in restricted jurisdictions

### skills/prediction-trader/SKILL.md

---
name: prediction-trader
description: AI-powered prediction market analysis across Polymarket and Kalshi with social signals
homepage: https://github.com/your-repo/trading
user-invocable: true
metadata: {"moltbot":{"emoji":"📈","requires":{"env":["UNIFAI_AGENT_API_KEY","GOOGLE_API_KEY"]},"primaryEnv":"UNIFAI_AGENT_API_KEY"}}
---

# Prediction Trader

AI-powered prediction market analysis assistant that aggregates data from multiple platforms and social signals.

## Supported Platforms

- **Polymarket**: Offshore prediction market on Polygon (crypto, politics, sports, world events)
- **Kalshi**: CFTC-regulated US prediction market (Fed rates, GDP, CPI, economics)

## Commands

### Compare Markets
```bash
python3 {baseDir}/scripts/trader.py compare "[topic]"
```
Compare prediction markets across both platforms for a given topic.

### Get Trending
```bash
python3 {baseDir}/scripts/trader.py trending
```
Get trending prediction markets from both platforms.

### Analyze Topic
```bash
python3 {baseDir}/scripts/trader.py analyze "[topic]"
```
Full analysis including market data and social signals.

### Platform-Specific

```bash
# Polymarket
python3 {baseDir}/scripts/trader.py polymarket trending
python3 {baseDir}/scripts/trader.py polymarket crypto
python3 {baseDir}/scripts/trader.py polymarket search "[query]"

# Kalshi
python3 {baseDir}/scripts/trader.py kalshi fed
python3 {baseDir}/scripts/trader.py kalshi economics
python3 {baseDir}/scripts/trader.py kalshi search "[query]"
```

## Output Format

Results include:
- Market question/title
- YES/NO prices (probability)
- Trading volume
- Platform source
- Resolution date (if available)

## Requirements

- `UNIFAI_AGENT_API_KEY` - UnifAI SDK key for Polymarket tools and social signals
- `GOOGLE_API_KEY` - Gemini API key for LLM analysis

## Example Usage

**User**: "Compare Bitcoin prediction markets"

**Assistant**: I'll compare Bitcoin markets across Polymarket and Kalshi.

```bash
python3 {baseDir}/scripts/trader.py compare "bitcoin"
```

**User**: "What are the Fed rate predictions?"

**Assistant**: Let me fetch the Federal Reserve interest rate markets from Kalshi.

```bash
python3 {baseDir}/scripts/trader.py kalshi fed
```

## Notes

- Polymarket data accessed via UnifAI tools (may have rate limits)
- Kalshi data accessed via direct public API (no auth for read)
- This tool is read-only; trading requires platform authentication
- All prices shown as decimals (0.75 = 75% probability)

### skills/social-signals/SKILL.md

---
name: social-signals
description: Analyze crypto social signals - KOL mentions, sentiment, trending tokens, and news
homepage: https://github.com/your-repo/trading
user-invocable: true
metadata: {"moltbot":{"emoji":"📡","requires":{"env":["UNIFAI_AGENT_API_KEY","GOOGLE_API_KEY"]},"primaryEnv":"UNIFAI_AGENT_API_KEY"}}
---

# Social Signals

Analyze cryptocurrency social signals from Twitter/X, news sources, and KOL (Key Opinion Leader) discussions.

## Data Sources

- **Elfa**: Trending tokens from web3 KOLs on X/Twitter
- **TokenAnalysis**: Comprehensive token analysis with social metrics
- **SerpAPI**: Google News search for crypto topics
- **Twitter**: Direct tweet search and user timelines

## Commands

### Get Trending Tokens
```bash
python3 {baseDir}/scripts/signals.py trending
```
Get tokens currently trending among crypto KOLs.

### Token Sentiment
```bash
python3 {baseDir}/scripts/signals.py sentiment "<token>"
```
Get social sentiment analysis for a specific token (e.g., BTC, ETH, SOL).

### Search News
```bash
python3 {baseDir}/scripts/signals.py news "<query>"
```
Search recent crypto news for a topic.

### Event Summary
```bash
python3 {baseDir}/scripts/signals.py events "<keyword>"
```
Get event summary from social mentions for a keyword.

### Full Analysis
```bash
python3 {baseDir}/scripts/signals.py analyze "<token>"
```
Comprehensive analysis combining price, social, and news signals.

## Output Format

Results include:
- Token symbol and current metrics
- Sentiment score (-1 to 1) and label (bullish/bearish/neutral)
- Mention counts and social volume
- Key discussion topics
- Recent news headlines

## Requirements

- `UNIFAI_AGENT_API_KEY` - UnifAI SDK key for social signal tools
- `GOOGLE_API_KEY` - Gemini API key for analysis

## Example Usage

**User**: "What's the social sentiment on Solana?"

**Assistant**: I'll analyze the social signals for SOL.

```bash
python3 {baseDir}/scripts/signals.py sentiment "SOL"
```

**User**: "What tokens are KOLs talking about?"

**Assistant**: Let me check what's trending among crypto KOLs.

```bash
python3 {baseDir}/scripts/signals.py trending
```

## Signal Types

| Signal | Source | Description |
|--------|--------|-------------|
| Sentiment | TokenAnalysis | Overall social sentiment score |
| Trending | Elfa | KOL-driven trending tokens |
| News | SerpAPI | Recent news articles |
| Mentions | Twitter | Tweet volume and engagement |

## Notes

- Social signals are lagging indicators - use with caution
- KOL sentiment can shift rapidly
- News sentiment may not reflect market direction
- Best used in combination with market data


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zbruceli",
  "slug": "unifai-trading-suite",
  "displayName": "UnifAI Trading Suite",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769731232918,
    "commit": "https://github.com/clawdbot/skills/commit/701454cf707f0b4b21da24b4e6366bbb6e035eda"
  },
  "history": []
}
```

### config/__init__.py

```python
"""Configuration module."""

from .settings import settings, Settings

__all__ = ["settings", "Settings"]
```

### config/settings.py

```python
"""Configuration settings for AI Trader."""

import os
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()


class UnifAIConfig(BaseModel):
    """UnifAI SDK configuration."""
    agent_api_key: str = Field(default_factory=lambda: os.getenv("UNIFAI_AGENT_API_KEY", ""))
    toolkit_api_key: str = Field(default_factory=lambda: os.getenv("UNIFAI_TOOLKIT_API_KEY", ""))


class LLMConfig(BaseModel):
    """LLM configuration."""
    google_api_key: str = Field(default_factory=lambda: os.getenv("GOOGLE_API_KEY", ""))
    openrouter_api_key: str = Field(default_factory=lambda: os.getenv("OPENROUTER_API_KEY", ""))
    default_model: str = Field(default_factory=lambda: os.getenv("LLM_MODEL", "gemini/gemini-3-flash-preview"))


class MarketConfig(BaseModel):
    """Prediction market configuration."""
    polymarket_api_key: str = Field(default_factory=lambda: os.getenv("POLYMARKET_API_KEY", ""))
    manifold_api_key: str = Field(default_factory=lambda: os.getenv("MANIFOLD_API_KEY", ""))


class OnChainConfig(BaseModel):
    """On-chain analysis configuration."""
    alchemy_api_key: str = Field(default_factory=lambda: os.getenv("ALCHEMY_API_KEY", ""))


class Settings(BaseModel):
    """Application settings."""
    unifai: UnifAIConfig = Field(default_factory=UnifAIConfig)
    llm: LLMConfig = Field(default_factory=LLMConfig)
    market: MarketConfig = Field(default_factory=MarketConfig)
    onchain: OnChainConfig = Field(default_factory=OnChainConfig)


settings = Settings()
```

### pyproject.toml

```toml
[project]
name = "ai-trader-prediction-market"
version = "0.1.0"
description = "AI-powered trading agent for prediction markets"
requires-python = ">=3.10"
dependencies = [
    "unifai-sdk>=0.3.3",
    "litellm>=1.40.0",
    "google-generativeai>=0.5.0",
    "aiohttp>=3.9.0",
    "httpx>=0.27.0",
    "web3>=6.15.0",
    "pydantic>=2.6.0",
    "python-dotenv>=1.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "ruff>=0.3.0",
]

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]

[tool.ruff]
line-length = 100
target-version = "py310"

[tool.ruff.lint]
select = ["E", "F", "I", "W"]
```

### requirements.txt

```text
# UnifAI SDK
unifai-sdk>=0.3.3

# LLM Integration
litellm>=1.80.5  # Gemini 3 thought signature support
google-generativeai>=0.8.0  # Gemini 3 support

# Async HTTP
aiohttp>=3.9.0
httpx>=0.27.0

# On-chain Analysis
web3>=6.15.0

# Data Validation
pydantic>=2.6.0

# Utilities
python-dotenv>=1.0.0

# API Server
fastapi>=0.109.0
uvicorn>=0.27.0

# Testing
pytest>=8.0.0
pytest-asyncio>=0.23.0
```

### skills/kalshi-trader/scripts/kalshi.py

```python
#!/usr/bin/env python3
"""Kalshi CLI - Moltbot Skill Script.

Usage:
    python3 kalshi.py fed [limit]
    python3 kalshi.py economics [limit]
    python3 kalshi.py trending [limit]
    python3 kalshi.py search "<query>" [limit]
    python3 kalshi.py series
"""

import argparse
import asyncio
import sys
from pathlib import Path

# Add parent directories to path for imports
script_dir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(script_dir))

from dotenv import load_dotenv

load_dotenv()


def format_market(m, index: int = None):
    """Format a market for display."""
    prefix = f"{index}. " if index else "- "
    print(f"{prefix}**{m.title}**")
    print(f"   YES: ${m.yes_price:.2f} ({m.yes_price*100:.0f}% probability)")
    print(f"   Volume: {m.volume:,} contracts")
    if m.ticker:
        print(f"   Ticker: {m.ticker}")
    print()


async def get_fed_markets(limit: int = 10):
    """Get Fed interest rate markets."""
    from src.markets.kalshi import KalshiClient

    client = KalshiClient()
    try:
        markets = await client.get_fed_markets(limit=limit)
        if not markets:
            print("No Fed markets found")
            return

        print("## Federal Reserve Interest Rate Markets")
        print()
        print("*CFTC-regulated prediction markets on Fed interest rate decisions*")
        print()

        for i, m in enumerate(markets, 1):
            format_market(m, i)

        print(f"---")
        print(f"*Showing {len(markets)} markets from KXFED series*")
    finally:
        await client.close()


async def get_economics_markets(limit: int = 10):
    """Get economics markets (GDP, CPI)."""
    from src.markets.kalshi import KalshiClient

    client = KalshiClient()
    try:
        markets = await client.get_economics_markets(limit=limit)
        if not markets:
            print("No economics markets found")
            return

        print("## Economics Markets (GDP, CPI)")
        print()
        print("*CFTC-regulated prediction markets on US economic indicators*")
        print()

        for i, m in enumerate(markets, 1):
            format_market(m, i)

        print(f"---")
        print(f"*Showing {len(markets)} economics markets*")
    finally:
        await client.close()


async def get_trending_markets(limit: int = 10):
    """Get trending/high-volume markets."""
    from src.markets.kalshi import KalshiClient

    client = KalshiClient()
    try:
        markets = await client.get_trending_markets(limit=limit)
        if not markets:
            print("No trending markets found")
            return

        print("## Trending Markets (High Volume)")
        print()
        print("*Most actively traded markets on Kalshi*")
        print()

        for i, m in enumerate(markets, 1):
            format_market(m, i)

        print(f"---")
        print(f"*Showing top {len(markets)} by volume*")
    finally:
        await client.close()


async def search_markets(query: str, limit: int = 10):
    """Search Kalshi markets."""
    from src.markets.kalshi import KalshiClient

    client = KalshiClient()
    try:
        markets = await client.search_markets(query, limit=limit)
        if not markets:
            print(f"No markets found for: {query}")
            return

        print(f"## Kalshi Search: \"{query}\"")
        print()

        for i, m in enumerate(markets, 1):
            format_market(m, i)

        print(f"---")
        print(f"*Found {len(markets)} markets matching \"{query}\"*")
    finally:
        await client.close()


async def get_series():
    """Get all available series."""
    from src.markets.kalshi import KalshiClient

    client = KalshiClient()
    try:
        series_list = await client.get_all_series()
        if not series_list:
            print("No series found")
            return

        print("## Kalshi Market Series")
        print()

        for s in series_list[:30]:
            ticker = s.get("ticker", "N/A")
            title = s.get("title", s.get("category", "N/A"))
            print(f"- **{ticker}**: {title}")

        if len(series_list) > 30:
            print(f"\n*... and {len(series_list) - 30} more series*")

        print(f"\n---")
        print(f"*Total: {len(series_list)} series available*")
    finally:
        await client.close()


def main():
    parser = argparse.ArgumentParser(description="Kalshi Prediction Markets")
    parser.add_argument("command", help="Command to execute")
    parser.add_argument("args", nargs="*", help="Command arguments")

    args = parser.parse_args()
    cmd = args.command.lower()
    cmd_args = args.args

    # Parse limit if provided
    def get_limit(default=10):
        for arg in cmd_args:
            try:
                return int(arg)
            except ValueError:
                continue
        return default

    if cmd == "fed":
        asyncio.run(get_fed_markets(get_limit()))

    elif cmd in ("economics", "econ", "gdp", "cpi"):
        asyncio.run(get_economics_markets(get_limit()))

    elif cmd == "trending":
        asyncio.run(get_trending_markets(get_limit()))

    elif cmd == "search":
        if not cmd_args:
            print("Usage: kalshi.py search \"<query>\" [limit]")
            sys.exit(1)
        query = cmd_args[0]
        limit = get_limit() if len(cmd_args) > 1 else 10
        asyncio.run(search_markets(query, limit))

    elif cmd == "series":
        asyncio.run(get_series())

    else:
        print(f"Unknown command: {cmd}")
        print("Available: fed, economics, trending, search, series")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### skills/polymarket-trader/scripts/polymarket.py

```python
#!/usr/bin/env python3
"""Polymarket CLI - Moltbot Skill Script.

Usage:
    python3 polymarket.py trending
    python3 polymarket.py crypto
    python3 polymarket.py politics
    python3 polymarket.py search "<query>"
    python3 polymarket.py category <name>
"""

import argparse
import asyncio
import os
import sys
from pathlib import Path

# Add parent directories to path for imports
script_dir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(script_dir))

from dotenv import load_dotenv

load_dotenv()


async def get_trending():
    """Get trending events from Polymarket."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        response = await agent.get_polymarket_trending()
        print("## Polymarket Trending Events")
        print()
        print(response)
    finally:
        await agent.close()


async def get_crypto():
    """Get crypto markets from Polymarket."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        response = await agent.get_polymarket_crypto()
        print("## Polymarket Crypto Markets")
        print()
        print(response)
    finally:
        await agent.close()


async def get_politics():
    """Get politics markets from Polymarket."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        agent.clear_history()
        response = await agent.chat("Get the top political prediction markets from Polymarket with current prices")
        print("## Polymarket Politics Markets")
        print()
        print(response)
    finally:
        await agent.close()


async def search_markets(query: str):
    """Search Polymarket markets."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        response = await agent.search_polymarket(query)
        print(f"## Polymarket Search: \"{query}\"")
        print()
        print(response)
    finally:
        await agent.close()


async def get_category(category: str):
    """Get markets by category."""
    from src.agents.trading_agent import TradingAgent

    valid_categories = [
        "trending", "new", "politics", "crypto", "tech",
        "culture", "sports", "world", "economy", "trump", "elections"
    ]

    if category.lower() not in valid_categories:
        print(f"Invalid category: {category}")
        print(f"Valid categories: {', '.join(valid_categories)}")
        return

    agent = TradingAgent()
    try:
        agent.clear_history()
        response = await agent.chat(f"Get the top prediction markets from Polymarket in the {category} category with current prices and volumes")
        print(f"## Polymarket {category.title()} Markets")
        print()
        print(response)
    finally:
        await agent.close()


def main():
    parser = argparse.ArgumentParser(description="Polymarket Prediction Markets")
    parser.add_argument("command", help="Command to execute")
    parser.add_argument("args", nargs="*", help="Command arguments")

    args = parser.parse_args()
    cmd = args.command.lower()
    cmd_args = args.args

    # Check environment
    if not os.getenv("UNIFAI_AGENT_API_KEY"):
        print("Error: UNIFAI_AGENT_API_KEY not set")
        sys.exit(1)

    if cmd == "trending":
        asyncio.run(get_trending())

    elif cmd == "crypto":
        asyncio.run(get_crypto())

    elif cmd == "politics":
        asyncio.run(get_politics())

    elif cmd == "search":
        if not cmd_args:
            print("Usage: polymarket.py search \"<query>\"")
            sys.exit(1)
        asyncio.run(search_markets(cmd_args[0]))

    elif cmd == "category":
        if not cmd_args:
            print("Usage: polymarket.py category <name>")
            print("Categories: trending, new, politics, crypto, tech, culture, sports, world, economy")
            sys.exit(1)
        asyncio.run(get_category(cmd_args[0]))

    else:
        print(f"Unknown command: {cmd}")
        print("Available: trending, crypto, politics, search, category")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### skills/prediction-trader/scripts/trader.py

```python
#!/usr/bin/env python3
"""Prediction Trader CLI - Moltbot Skill Script.

Usage:
    python3 trader.py compare "<topic>"
    python3 trader.py trending
    python3 trader.py analyze "<topic>"
    python3 trader.py polymarket <command> [args]
    python3 trader.py kalshi <command> [args]
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

# Add parent directories to path for imports
script_dir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(script_dir))

from dotenv import load_dotenv

load_dotenv()


async def get_kalshi_fed():
    """Get Fed interest rate markets from Kalshi."""
    from src.markets.kalshi import KalshiClient

    client = KalshiClient()
    try:
        markets = await client.get_fed_markets(limit=10)
        if not markets:
            print("No Fed markets found")
            return

        print("## Federal Reserve Interest Rate Markets (Kalshi)")
        print()
        for m in markets:
            print(f"- {m.title}")
            print(f"  YES: ${m.yes_price:.2f} ({m.yes_price*100:.0f}%) | Volume: {m.volume:,}")
            print()
    finally:
        await client.close()


async def get_kalshi_economics():
    """Get economics markets from Kalshi."""
    from src.markets.kalshi import KalshiClient

    client = KalshiClient()
    try:
        markets = await client.get_economics_markets(limit=10)
        if not markets:
            print("No economics markets found")
            return

        print("## Economics Markets - GDP/CPI (Kalshi)")
        print()
        for m in markets:
            print(f"- {m.title}")
            print(f"  YES: ${m.yes_price:.2f} ({m.yes_price*100:.0f}%) | Volume: {m.volume:,}")
            print()
    finally:
        await client.close()


async def search_kalshi(query: str):
    """Search Kalshi markets."""
    from src.markets.kalshi import KalshiClient

    client = KalshiClient()
    try:
        markets = await client.search_markets(query, limit=10)
        if not markets:
            print(f"No Kalshi markets found for: {query}")
            return

        print(f"## Kalshi Search: {query}")
        print()
        for m in markets:
            print(f"- {m.title}")
            print(f"  YES: ${m.yes_price:.2f} ({m.yes_price*100:.0f}%) | Volume: {m.volume:,}")
            print()
    finally:
        await client.close()


async def get_polymarket_trending():
    """Get trending events from Polymarket."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        response = await agent.get_polymarket_trending()
        print(response)
    finally:
        await agent.close()


async def get_polymarket_crypto():
    """Get crypto markets from Polymarket."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        response = await agent.get_polymarket_crypto()
        print(response)
    finally:
        await agent.close()


async def search_polymarket(query: str):
    """Search Polymarket markets."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        response = await agent.search_polymarket(query)
        print(response)
    finally:
        await agent.close()


async def compare_markets(topic: str):
    """Compare markets across both platforms."""
    from src.markets.kalshi import KalshiClient
    from src.agents.trading_agent import TradingAgent

    print(f"## Prediction Markets: {topic}")
    print()

    # Kalshi
    print("### Kalshi (CFTC-Regulated)")
    print()
    kalshi = KalshiClient()
    try:
        markets = await kalshi.search_markets(topic, limit=5)
        if markets:
            for m in markets:
                print(f"- {m.title}")
                print(f"  YES: ${m.yes_price:.2f} | Volume: {m.volume:,}")
        else:
            print("No markets found")
    finally:
        await kalshi.close()

    print()

    # Polymarket
    print("### Polymarket")
    print()
    agent = TradingAgent()
    try:
        response = await agent.search_polymarket(topic)
        # Extract just the content part
        if "**Polymarket Search" in response:
            print(response.split("**Polymarket Search")[1].split("**")[1] if "**" in response else response)
        else:
            print(response)
    finally:
        await agent.close()


async def get_trending():
    """Get trending markets from both platforms."""
    from src.markets.kalshi import KalshiClient
    from src.agents.trading_agent import TradingAgent

    print("## Trending Prediction Markets")
    print()

    # Kalshi trending
    print("### Kalshi - High Volume Markets")
    print()
    kalshi = KalshiClient()
    try:
        markets = await kalshi.get_trending_markets(limit=5)
        if markets:
            for m in markets:
                print(f"- {m.title[:60]}")
                print(f"  YES: ${m.yes_price:.2f} | Volume: {m.volume:,}")
        else:
            print("No trending markets")
    finally:
        await kalshi.close()

    print()

    # Polymarket trending
    print("### Polymarket - Trending Events")
    print()
    agent = TradingAgent()
    try:
        response = await agent.get_polymarket_trending()
        print(response[:1000] if len(response) > 1000 else response)
    finally:
        await agent.close()


async def analyze_topic(topic: str):
    """Full analysis of a topic with social signals."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        agent.clear_history()
        response = await agent.chat(f"""Analyze prediction markets for: {topic}

1. Search both Polymarket and Kalshi for relevant markets
2. Compare the odds/probabilities across platforms
3. Note any significant differences in pricing
4. Summarize the market consensus

Be concise and data-driven.""")
        print(response)
    finally:
        await agent.close()


def main():
    parser = argparse.ArgumentParser(description="Prediction Market Trader")
    parser.add_argument("command", help="Command to execute")
    parser.add_argument("args", nargs="*", help="Command arguments")

    args = parser.parse_args()
    cmd = args.command.lower()
    cmd_args = args.args

    # Check environment
    if not os.getenv("UNIFAI_AGENT_API_KEY"):
        print("Error: UNIFAI_AGENT_API_KEY not set")
        sys.exit(1)

    if cmd == "compare":
        if not cmd_args:
            print("Usage: trader.py compare \"<topic>\"")
            sys.exit(1)
        asyncio.run(compare_markets(cmd_args[0]))

    elif cmd == "trending":
        asyncio.run(get_trending())

    elif cmd == "analyze":
        if not cmd_args:
            print("Usage: trader.py analyze \"<topic>\"")
            sys.exit(1)
        asyncio.run(analyze_topic(cmd_args[0]))

    elif cmd == "polymarket":
        if not cmd_args:
            print("Usage: trader.py polymarket <trending|crypto|search> [args]")
            sys.exit(1)

        subcmd = cmd_args[0].lower()
        if subcmd == "trending":
            asyncio.run(get_polymarket_trending())
        elif subcmd == "crypto":
            asyncio.run(get_polymarket_crypto())
        elif subcmd == "search" and len(cmd_args) > 1:
            asyncio.run(search_polymarket(cmd_args[1]))
        else:
            print("Usage: trader.py polymarket <trending|crypto|search \"query\">")
            sys.exit(1)

    elif cmd == "kalshi":
        if not cmd_args:
            print("Usage: trader.py kalshi <fed|economics|search> [args]")
            sys.exit(1)

        subcmd = cmd_args[0].lower()
        if subcmd == "fed":
            asyncio.run(get_kalshi_fed())
        elif subcmd in ("economics", "econ", "gdp", "cpi"):
            asyncio.run(get_kalshi_economics())
        elif subcmd == "search" and len(cmd_args) > 1:
            asyncio.run(search_kalshi(cmd_args[1]))
        else:
            print("Usage: trader.py kalshi <fed|economics|search \"query\">")
            sys.exit(1)

    else:
        print(f"Unknown command: {cmd}")
        print("Available: compare, trending, analyze, polymarket, kalshi")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### skills/social-signals/scripts/signals.py

```python
#!/usr/bin/env python3
"""Social Signals CLI - Moltbot Skill Script.

Usage:
    python3 signals.py trending
    python3 signals.py sentiment "<token>"
    python3 signals.py news "<query>"
    python3 signals.py events "<keyword>"
    python3 signals.py analyze "<token>"
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

# Add parent directories to path for imports
script_dir = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(script_dir))

from dotenv import load_dotenv

load_dotenv()


async def get_trending():
    """Get trending tokens from KOLs."""
    from src.signals.social import SocialSignalProcessor

    processor = SocialSignalProcessor()
    signal = await processor.get_trending_tokens(time_window="24h")

    print("## Trending Tokens (KOL Discussions)")
    print()
    print(f"Source: {signal.source}")
    print()

    data = signal.data
    if "tokens" in data:
        for token in data["tokens"][:10]:
            print(f"- **{token.get('symbol', 'N/A')}**")
            if token.get("mentions"):
                print(f"  Mentions: {token['mentions']}")
            if token.get("sentiment"):
                print(f"  Sentiment: {token['sentiment']}")
            print()
    else:
        print(json.dumps(data, indent=2)[:1000])


async def get_sentiment(token: str):
    """Get sentiment analysis for a token."""
    from src.signals.social import SocialSignalProcessor

    processor = SocialSignalProcessor()
    signal = await processor.get_token_sentiment(token)

    print(f"## Social Sentiment: {token}")
    print()
    print(f"Source: {signal.source}")
    print()

    data = signal.data
    if signal.sentiment_score is not None:
        print(f"**Sentiment Score**: {signal.sentiment_score:.2f}")
    if data.get("sentiment_label"):
        print(f"**Sentiment**: {data['sentiment_label']}")
    if data.get("social_volume"):
        print(f"**Social Volume**: {data['social_volume']}")
    if data.get("social_dominance"):
        print(f"**Social Dominance**: {data['social_dominance']}%")
    if data.get("key_topics"):
        print(f"**Key Topics**: {', '.join(data['key_topics'])}")

    print()
    print("Raw data:")
    print(json.dumps(data, indent=2)[:800])


async def search_news(query: str):
    """Search crypto news."""
    from src.signals.social import SocialSignalProcessor

    processor = SocialSignalProcessor()
    signal = await processor.get_crypto_news(query, limit=5)

    print(f"## Crypto News: {query}")
    print()
    print(f"Source: {signal.source}")
    print()

    data = signal.data
    if "articles" in data:
        for article in data["articles"]:
            print(f"- **{article.get('title', 'N/A')}**")
            if article.get("source"):
                print(f"  Source: {article['source']}")
            if article.get("snippet"):
                print(f"  {article['snippet'][:150]}...")
            print()
    else:
        print(json.dumps(data, indent=2)[:1000])

    if data.get("news_sentiment"):
        print(f"\n**Overall News Sentiment**: {data['news_sentiment']}")


async def get_events(keyword: str):
    """Get event summary from social mentions."""
    from src.signals.social import SocialSignalProcessor

    processor = SocialSignalProcessor()
    signal = await processor.get_event_summary(keyword, time_window="24h")

    print(f"## Event Summary: {keyword}")
    print()
    print(f"Source: {signal.source}")
    print()

    data = signal.data
    if data.get("summary"):
        print(f"**Summary**: {data['summary']}")
        print()
    if data.get("key_events"):
        print("**Key Events**:")
        for event in data["key_events"]:
            print(f"  - {event}")
        print()
    if data.get("sentiment_trend"):
        print(f"**Sentiment Trend**: {data['sentiment_trend']}")
    if data.get("volume_trend"):
        print(f"**Volume Trend**: {data['volume_trend']}")
    if data.get("key_influencers"):
        print(f"**Key Influencers**: {', '.join(data['key_influencers'][:5])}")


async def analyze_token(token: str):
    """Full token analysis with all signals."""
    from src.agents.trading_agent import TradingAgent

    agent = TradingAgent()
    try:
        agent.clear_history()
        response = await agent.analyze_token(token)
        print(response)
    finally:
        await agent.close()


def main():
    parser = argparse.ArgumentParser(description="Social Signals Analyzer")
    parser.add_argument("command", help="Command to execute")
    parser.add_argument("args", nargs="*", help="Command arguments")

    args = parser.parse_args()
    cmd = args.command.lower()
    cmd_args = args.args

    # Check environment
    if not os.getenv("UNIFAI_AGENT_API_KEY"):
        print("Error: UNIFAI_AGENT_API_KEY not set")
        sys.exit(1)

    if cmd == "trending":
        asyncio.run(get_trending())

    elif cmd == "sentiment":
        if not cmd_args:
            print("Usage: signals.py sentiment \"<token>\"")
            sys.exit(1)
        asyncio.run(get_sentiment(cmd_args[0]))

    elif cmd == "news":
        if not cmd_args:
            print("Usage: signals.py news \"<query>\"")
            sys.exit(1)
        asyncio.run(search_news(cmd_args[0]))

    elif cmd == "events":
        if not cmd_args:
            print("Usage: signals.py events \"<keyword>\"")
            sys.exit(1)
        asyncio.run(get_events(cmd_args[0]))

    elif cmd == "analyze":
        if not cmd_args:
            print("Usage: signals.py analyze \"<token>\"")
            sys.exit(1)
        asyncio.run(analyze_token(cmd_args[0]))

    else:
        print(f"Unknown command: {cmd}")
        print("Available: trending, sentiment, news, events, analyze")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### src/__init__.py

```python
"""AI Trader for Prediction Market."""
```

### src/agents/__init__.py

```python
"""UnifAI agent implementations."""

from .basic_agent import TradingAgent as BasicAgent
from .trading_agent import TradingAgent, run_trading_query

__all__ = ["BasicAgent", "TradingAgent", "run_trading_query"]
```

### src/agents/basic_agent.py

```python
"""Basic UnifAI agent example with Gemini integration."""

import asyncio
import os
from dotenv import load_dotenv
import unifai
import litellm

load_dotenv()

DEFAULT_MODEL = os.getenv("LLM_MODEL", "gemini/gemini-3-flash-preview")


class TradingAgent:
    """A basic trading agent using UnifAI SDK and Gemini."""

    def __init__(
        self,
        agent_api_key: str | None = None,
        model: str | None = None,
    ):
        self.api_key = agent_api_key or os.getenv("UNIFAI_AGENT_API_KEY")
        if not self.api_key:
            raise ValueError("UNIFAI_AGENT_API_KEY is required")

        self.model = model or DEFAULT_MODEL
        self.tools = unifai.Tools(api_key=self.api_key)
        self.conversation_history: list[dict] = []

    async def get_available_tools(self, dynamic: bool = True) -> list:
        """Fetch available tools from UnifAI."""
        return await self.tools.get_tools(dynamic_tools=dynamic)

    async def chat(self, user_message: str) -> str:
        """Send a message and get a response, handling tool calls."""
        self.conversation_history.append({
            "role": "user",
            "content": user_message,
        })

        available_tools = await self.get_available_tools()

        response = await litellm.acompletion(
            model=self.model,
            messages=self.conversation_history,
            tools=available_tools if available_tools else None,
            temperature=1.0,  # Gemini 3 requires temp=1.0 to avoid looping
        )

        assistant_message = response.choices[0].message

        # Handle tool calls if present
        if assistant_message.tool_calls:
            self.conversation_history.append(assistant_message.model_dump())

            # Execute tool calls via UnifAI
            tool_results = await self.tools.call_tools(assistant_message.tool_calls)

            # Add tool results to conversation
            for tool_call, result in zip(assistant_message.tool_calls, tool_results):
                self.conversation_history.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                })

            # Get final response after tool execution
            follow_up = await litellm.acompletion(
                model=self.model,
                messages=self.conversation_history,
                tools=available_tools if available_tools else None,
                temperature=1.0,  # Gemini 3 requires temp=1.0
            )
            final_message = follow_up.choices[0].message
            self.conversation_history.append(final_message.model_dump())
            return final_message.content or ""

        self.conversation_history.append(assistant_message.model_dump())
        return assistant_message.content or ""

    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []


async def main():
    """Example usage of the trading agent."""
    # Check for API key
    if not os.getenv("UNIFAI_AGENT_API_KEY"):
        print("Error: UNIFAI_AGENT_API_KEY not set")
        print("Get your API key from https://console.unifai.network")
        return

    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY not set")
        print("Get your API key from https://aistudio.google.com")
        return

    agent = TradingAgent()

    print("Trading Agent initialized. Type 'quit' to exit.\n")

    # Show available tools
    tools = await agent.get_available_tools()
    print(f"Available tools: {len(tools)} dynamic tools loaded\n")

    # Interactive loop
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ("quit", "exit", "q"):
                break
            if not user_input:
                continue

            response = await agent.chat(user_input)
            print(f"\nAgent: {response}\n")

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}\n")

    print("Goodbye!")


if __name__ == "__main__":
    asyncio.run(main())
```

### src/agents/example_simple.py

```python
"""Minimal UnifAI agent example - single query."""

import asyncio
import os
from dotenv import load_dotenv
import unifai
import litellm

load_dotenv()

DEFAULT_MODEL = os.getenv("LLM_MODEL", "gemini/gemini-3-flash-preview")


async def run_single_query(query: str) -> str:
    """Run a single query through UnifAI with Gemini."""
    tools = unifai.Tools(api_key=os.getenv("UNIFAI_AGENT_API_KEY"))

    # Get dynamic tools from UnifAI network
    available_tools = await tools.get_tools(dynamic_tools=True)

    # Call Gemini with the tools
    response = await litellm.acompletion(
        model=DEFAULT_MODEL,
        messages=[{"role": "user", "content": query}],
        tools=available_tools if available_tools else None,
        temperature=1.0,  # Gemini 3 requires temp=1.0 to avoid looping
    )

    message = response.choices[0].message

    # If the model wants to use tools, execute them
    if message.tool_calls:
        results = await tools.call_tools(message.tool_calls)
        print(f"Tool calls executed: {len(results)}")
        for i, result in enumerate(results):
            print(f"  [{i+1}] {result}")

        # Get final response with tool results
        messages = [
            {"role": "user", "content": query},
            message.model_dump(),
        ]
        for tool_call, result in zip(message.tool_calls, results):
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result),
            })

        final = await litellm.acompletion(
            model=DEFAULT_MODEL,
            messages=messages,
            temperature=1.0,  # Gemini 3 requires temp=1.0
        )
        return final.choices[0].message.content or ""

    return message.content or ""


async def main():
    """Run example queries."""
    queries = [
        "What tools are available for cryptocurrency data?",
        "What is the current price of Bitcoin?",
    ]

    for query in queries:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        print("-" * 60)
        try:
            result = await run_single_query(query)
            print(f"Response: {result}")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
```

### src/agents/trading_agent.py

```python
"""Enhanced trading agent with two-phase tool discovery and execution.

Integrates social signals from multiple sources for prediction market analysis.
Supports both Polymarket (via UnifAI) and Kalshi (direct API) prediction markets.
"""

import asyncio
import json
import os
from dataclasses import dataclass
from dotenv import load_dotenv
import unifai
import litellm

from src.markets.kalshi import KalshiClient, KalshiMarket

load_dotenv()

SYSTEM_PROMPT = """You are an AI trading assistant for prediction markets. You help users analyze markets, gather signals, and execute trades.

## Prediction Market Platforms

You have access to TWO prediction market platforms:

### 1. Polymarket (via UnifAI tools)
- Offshore platform on Polygon blockchain
- Categories: crypto, politics, sports, world events
- Use polymarket tools for: trending events, market search, prices, trading

### 2. Kalshi (via built-in functions)
- CFTC-regulated US prediction market
- Categories: Fed rates, GDP, CPI, economics, politics
- Use Kalshi functions for: Fed markets, economics data, regulated markets
- Note: Kalshi data is provided directly, no tool search needed

## Your Workflow

### For Polymarket queries:
1. Use `unifai_search_tools` to find polymarket tools
2. Execute the appropriate tool (search, getEventsByCategory, etc.)

### For Kalshi queries:
- Kalshi data will be injected into the conversation automatically
- Simply analyze and present the data provided

### For general prediction market queries:
- Compare data from BOTH platforms when relevant
- Note which platform each data point comes from

## Available Tools

**Polymarket (via UnifAI):**
- `polymarket--127--search`: Search markets by text
- `polymarket--127--getEventsByCategory`: Get trending, politics, crypto, etc.
- `polymarket--127--searchPolymarketMarkets`: Filter markets
- `polymarket--127--getPrices`: Get current prices

**Social Signals (via UnifAI):**
- `Elfa--18--getTrendingTokens`: KOL trending tokens on X/Twitter
- `TokenAnalysis--25--analyzeToken`: Token analysis with social metrics
- `SerpAPI--21--newsSearch`: Google News search

**Kalshi (built-in):**
- Fed interest rate markets (KXFED series)
- GDP predictions (KXGDP series)
- CPI/inflation markets
- Other economics events

## Response Format

When providing prediction market analysis:
```
## [Topic] Prediction Markets

**Polymarket:**
- [Market name]: YES $X.XX / NO $X.XX (Volume: $X)

**Kalshi:**
- [Market name]: YES $X.XX (Volume: X)

**Signal Summary**: [Synthesis of market consensus]
```

Do NOT give financial advice - present data objectively.
"""


@dataclass
class MarketSignals:
    """Aggregated market signals for analysis."""
    token: str
    price_data: dict | None = None
    social_sentiment: dict | None = None
    trending_data: dict | None = None
    news_data: dict | None = None

    def to_summary(self) -> str:
        """Generate a text summary of all signals."""
        parts = [f"## {self.token} Market Signals\n"]

        if self.price_data:
            parts.append(f"**Price**: {self.price_data}")

        if self.social_sentiment:
            parts.append(f"**Social Sentiment**: {self.social_sentiment}")

        if self.trending_data:
            parts.append(f"**Trending Data**: {self.trending_data}")

        if self.news_data:
            parts.append(f"**News**: {self.news_data}")

        return "\n".join(parts)


DEFAULT_MODEL = os.getenv("LLM_MODEL", "gemini/gemini-3-flash-preview")


class TradingAgent:
    """Enhanced trading agent with Polymarket (UnifAI) and Kalshi integration."""

    def __init__(
        self,
        agent_api_key: str | None = None,
        model: str | None = None,
    ):
        self.api_key = agent_api_key or os.getenv("UNIFAI_AGENT_API_KEY")
        if not self.api_key:
            raise ValueError("UNIFAI_AGENT_API_KEY is required")

        self.model = model or DEFAULT_MODEL
        self.tools = unifai.Tools(api_key=self.api_key)
        self.kalshi = KalshiClient()
        self.conversation_history: list[dict] = []
        self.discovered_tools_cache: dict = {}

    async def get_tools(self) -> list:
        """Get dynamic tools from UnifAI."""
        return await self.tools.get_tools(dynamic_tools=True)

    async def execute_tool_calls(self, tool_calls) -> list:
        """Execute tool calls and return results."""
        return await self.tools.call_tools(tool_calls)

    async def close(self):
        """Close connections."""
        await self.kalshi.close()

    # =========================================================================
    # Kalshi Methods
    # =========================================================================

    async def get_kalshi_fed_markets(self, limit: int = 10) -> list[KalshiMarket]:
        """Get Federal Reserve interest rate markets from Kalshi.

        Args:
            limit: Number of markets to return

        Returns:
            List of Fed-related markets
        """
        return await self.kalshi.get_fed_markets(limit=limit)

    async def get_kalshi_economics_markets(self, limit: int = 10) -> list[KalshiMarket]:
        """Get economics markets (GDP, CPI) from Kalshi.

        Args:
            limit: Number of markets to return

        Returns:
            List of economics markets
        """
        return await self.kalshi.get_economics_markets(limit=limit)

    async def search_kalshi(self, query: str, limit: int = 10) -> list[KalshiMarket]:
        """Search Kalshi markets.

        Args:
            query: Search query
            limit: Number of results

        Returns:
            List of matching markets
        """
        return await self.kalshi.search_markets(query, limit=limit)

    async def get_kalshi_trending(self, limit: int = 10) -> list[KalshiMarket]:
        """Get trending/high-volume Kalshi markets.

        Args:
            limit: Number of markets

        Returns:
            List of markets sorted by volume
        """
        return await self.kalshi.get_trending_markets(limit=limit)

    def _format_kalshi_markets(self, markets: list[KalshiMarket], title: str) -> str:
        """Format Kalshi markets for display."""
        if not markets:
            return f"**{title}**: No markets found"

        lines = [f"**{title}** (Kalshi - CFTC Regulated):\n"]
        for m in markets:
            lines.append(f"- {m.title[:60]}")
            lines.append(f"  YES: ${m.yes_price:.2f} | Volume: {m.volume:,}")
        return "\n".join(lines)

    # =========================================================================
    # Polymarket Methods (using static tools to avoid rate limits)
    # =========================================================================

    async def _call_polymarket_tool(self, tool_name: str, params: dict) -> str:
        """Call a Polymarket tool directly using static tools."""
        try:
            # Use static tools instead of dynamic to avoid search rate limits
            static_tools = await self.tools.get_tools(
                dynamic_tools=False,
                static_toolkits=["127"]  # Polymarket toolkit ID
            )

            messages = [
                {"role": "user", "content": f"Call {tool_name} with params: {json.dumps(params)}"},
            ]

            response = await litellm.acompletion(
                model=self.model,
                messages=messages,
                tools=static_tools if static_tools else None,
                temperature=1.0,  # Gemini 3 requires temp=1.0
            )

            message = response.choices[0].message
            if message.tool_calls:
                results = await self.tools.call_tools(message.tool_calls)
                if results:
                    return str(results[0])
            return message.content or "No response"
        except Exception as e:
            return f"Error calling Polymarket: {str(e)}"

    async def get_polymarket_trending(self) -> str:
        """Get trending events from Polymarket.

        Returns:
            Formatted trending events
        """
        try:
            result = await self._call_polymarket_tool(
                "polymarket--127--getEventsByCategory",
                {"category": "trending"}
            )

            # Check for errors
            if "error" in result.lower() or "failed" in result.lower():
                return """**Polymarket Trending Events**

UnifAI Polymarket API is currently unavailable (rate limited).

**Alternative: Use Kalshi** (CFTC-regulated)
- Click "Fed Rates" for interest rate predictions
- Click "GDP / CPI" for economics predictions

Or try again later for Polymarket data."""

            return f"**Polymarket Trending Events**\n\n{result}"
        except Exception as e:
            return f"""**Polymarket Trending Events**

Error: API temporarily unavailable.

**Alternative: Use Kalshi** for regulated prediction markets."""

    async def get_polymarket_crypto(self) -> str:
        """Get crypto markets from Polymarket.

        Returns:
            Formatted crypto markets
        """
        try:
            result = await self._call_polymarket_tool(
                "polymarket--127--getEventsByCategory",
                {"category": "crypto"}
            )

            if "error" in result.lower() or "failed" in result.lower():
                return """**Polymarket Crypto Markets**

UnifAI Polymarket API is currently unavailable (rate limited).

**Alternative: Use Kalshi** (CFTC-regulated)
- Search for "bitcoin" or "crypto" in Kalshi
- Or check economics markets for macro predictions

Or try again later for Polymarket data."""

            return f"**Polymarket Crypto Markets**\n\n{result}"
        except Exception as e:
            return f"""**Polymarket Crypto Markets**

Error: API temporarily unavailable.

**Alternative: Use Kalshi** for regulated prediction markets."""

    async def search_polymarket(self, query: str) -> str:
        """Search Polymarket markets.

        Args:
            query: Search query

        Returns:
            Formatted search results
        """
        try:
            result = await self._call_polymarket_tool(
                "polymarket--127--search",
                {"q": query}
            )

            if "error" in result.lower() or "failed" in result.lower():
                return f"""**Polymarket Search: {query}**

UnifAI Polymarket API is currently unavailable.

Try searching on Kalshi instead, or try again later."""

            return f"**Polymarket Search: {query}**\n\n{result}"
        except Exception as e:
            return f"""**Polymarket Search: {query}**

Error: API temporarily unavailable."""

    # =========================================================================
    # Combined Prediction Market Methods
    # =========================================================================

    async def get_prediction_markets(self, topic: str) -> str:
        """Get prediction markets from both Polymarket and Kalshi.

        Args:
            topic: Topic to search for

        Returns:
            Combined analysis from both platforms
        """
        # Get Kalshi data directly
        kalshi_results = await self.search_kalshi(topic, limit=5)
        kalshi_text = self._format_kalshi_markets(kalshi_results, f"Kalshi Markets for '{topic}'")

        # Get Polymarket data via chat
        polymarket_prompt = f"""Search Polymarket for prediction markets related to: {topic}

Use the polymarket search tool and return the top 5 results with:
- Market question
- Current YES/NO prices
- Volume if available

Format clearly."""

        polymarket_text = await self.chat(polymarket_prompt)

        return f"""## Prediction Markets: {topic}

### Kalshi (CFTC-Regulated)
{kalshi_text}

### Polymarket
{polymarket_text}
"""

    async def get_fed_prediction_markets(self) -> str:
        """Get Fed interest rate predictions from Kalshi.

        Returns:
            Formatted Fed market data
        """
        markets = await self.get_kalshi_fed_markets(limit=10)
        return self._format_kalshi_markets(markets, "Federal Reserve Interest Rate Markets")

    async def get_economics_prediction_markets(self) -> str:
        """Get economics predictions (GDP, CPI) from Kalshi.

        Returns:
            Formatted economics market data
        """
        markets = await self.get_kalshi_economics_markets(limit=10)
        return self._format_kalshi_markets(markets, "Economics Markets (GDP, CPI)")

    async def compare_platforms(self, topic: str) -> str:
        """Compare prediction market data from both platforms.

        Args:
            topic: Topic to compare

        Returns:
            Side-by-side comparison
        """
        # Inject Kalshi data into conversation
        kalshi_markets = await self.search_kalshi(topic, limit=5)
        kalshi_context = self._format_kalshi_markets(kalshi_markets, "Kalshi Results")

        comparison_prompt = f"""Compare prediction markets for: {topic}

I have Kalshi data:
{kalshi_context}

Now search Polymarket for the same topic and provide a comparison:
1. Which markets exist on each platform
2. Price differences if same/similar markets exist
3. Volume comparison
4. Which platform has more relevant markets for this topic

Be concise and data-driven."""

        return await self.chat(comparison_prompt)

    async def analyze_token(self, token: str) -> str:
        """Perform comprehensive token analysis with multiple signals.

        Args:
            token: Token ticker (e.g., 'SOL', 'ETH') or address

        Returns:
            Structured analysis with price and social signals
        """
        analysis_prompt = f"""Perform a comprehensive analysis of {token}. Follow these steps:

1. First, get the current price using Birdeye or similar price tool
2. Then, check if it's trending among KOLs using Elfa getTrendingTokens
3. Get social metrics using TokenAnalysis if available
4. Search for recent news about {token}

Synthesize all signals into a structured analysis report with:
- Current price and 24h change
- Social signal summary (KOL mentions, sentiment)
- News summary
- Overall signal assessment (bullish/bearish/neutral signals)

Be thorough but concise. Present facts, not advice."""

        return await self.chat(analysis_prompt)

    async def get_trending_signals(self) -> str:
        """Get current trending tokens and social signals.

        Returns:
            Summary of trending tokens from KOL discussions
        """
        trending_prompt = """Get the current trending tokens from web3 KOLs on X/Twitter.

Use the Elfa getTrendingTokens tool to fetch tokens that are being discussed.

For the top 3-5 trending tokens, provide:
- Token symbol and name
- Number of mentions
- Overall sentiment
- Why it might be trending (if discernible)

Format as a clear, scannable list."""

        return await self.chat(trending_prompt)

    async def get_market_sentiment(self, topic: str) -> str:
        """Get market sentiment for a topic or event.

        Args:
            topic: Topic to analyze (e.g., 'Bitcoin ETF', 'Solana DeFi')

        Returns:
            Sentiment analysis from multiple sources
        """
        sentiment_prompt = f"""Analyze the current market sentiment around: {topic}

1. Search for recent news about this topic
2. Check social mentions and KOL discussions if applicable
3. Look for any related prediction market activity

Provide:
- Overall sentiment (bullish/bearish/neutral)
- Key drivers of sentiment
- Notable recent developments
- Confidence level in the assessment"""

        return await self.chat(sentiment_prompt)

    async def chat(self, user_message: str) -> str:
        """Process a user message with two-phase tool workflow."""
        # Add system prompt if this is the first message
        if not self.conversation_history:
            self.conversation_history.append({
                "role": "system",
                "content": SYSTEM_PROMPT,
            })

        self.conversation_history.append({
            "role": "user",
            "content": user_message,
        })

        available_tools = await self.get_tools()

        # Allow multiple rounds of tool calls
        max_iterations = 5
        for _ in range(max_iterations):
            response = await litellm.acompletion(
                model=self.model,
                messages=self.conversation_history,
                tools=available_tools if available_tools else None,
                temperature=1.0,  # Gemini 3 requires temp=1.0 to avoid looping
            )

            assistant_message = response.choices[0].message

            if not assistant_message.tool_calls:
                # No more tool calls, return final response
                # Use model_dump() to serialize, LiteLLM handles thought signatures in tool_call_id
                self.conversation_history.append(assistant_message.model_dump())
                return assistant_message.content or ""

            # Process tool calls - preserve thought signatures via full message serialization
            # LiteLLM stores thought signatures in tool_call.id as: call_xxx__thought__<signature>
            self.conversation_history.append(assistant_message.model_dump())

            tool_results = await self.execute_tool_calls(assistant_message.tool_calls)

            # Add tool results to conversation - use the exact tool_call.id which contains thought signature
            for tool_call, result in zip(assistant_message.tool_calls, tool_results):
                result_content = result if isinstance(result, str) else json.dumps(result)
                self.conversation_history.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,  # Contains thought signature if present
                    "content": result_content,
                })

        # Max iterations reached
        return "I've made several tool calls but couldn't complete the task. Please try a more specific query."

    def clear_history(self):
        """Clear conversation history for a new session."""
        self.conversation_history = []
        self.discovered_tools_cache = {}


async def run_trading_query(query: str) -> str:
    """Run a single trading query."""
    agent = TradingAgent()
    return await agent.chat(query)


async def run_demo():
    """Run demo with both Polymarket and Kalshi integration."""
    agent = TradingAgent()

    print("=" * 70)
    print("AI Trading Agent - Prediction Markets Demo")
    print("=" * 70)

    try:
        # Demo 1: Kalshi Fed Markets
        print("\n[1] Kalshi: Federal Reserve Interest Rate Markets")
        print("-" * 70)
        try:
            response = await agent.get_fed_prediction_markets()
            print(response)
        except Exception as e:
            print(f"Error: {e}")

        # Demo 2: Kalshi Economics Markets
        print("\n[2] Kalshi: Economics Markets (GDP, CPI)")
        print("-" * 70)
        try:
            response = await agent.get_economics_prediction_markets()
            print(response)
        except Exception as e:
            print(f"Error: {e}")

        # Demo 3: Polymarket Trending
        print("\n[3] Polymarket: Trending Events")
        print("-" * 70)
        try:
            response = await agent.chat(
                "Get the top 5 trending events on Polymarket with their prices and volumes"
            )
            print(response)
        except Exception as e:
            print(f"Error: {e}")
        agent.clear_history()

        # Demo 4: Compare Bitcoin markets
        print("\n[4] Compare: Bitcoin Prediction Markets")
        print("-" * 70)
        try:
            response = await agent.compare_platforms("bitcoin price")
            print(response)
        except Exception as e:
            print(f"Error: {e}")
        agent.clear_history()

        # Demo 5: Combined crypto query
        print("\n[5] Combined Query: Crypto markets from both platforms")
        print("-" * 70)
        try:
            # Get Kalshi crypto if available
            kalshi_crypto = await agent.search_kalshi("crypto", limit=3)
            if kalshi_crypto:
                print("Kalshi Crypto Markets:")
                for m in kalshi_crypto:
                    print(f"  - {m.title[:50]}: YES ${m.yes_price:.2f}")
            else:
                print("Kalshi: No crypto markets found")

            print("\nPolymarket Crypto Markets:")
            response = await agent.chat(
                "Get the top 3 crypto prediction markets on Polymarket"
            )
            print(response)
        except Exception as e:
            print(f"Error: {e}")

    finally:
        await agent.close()


async def interactive_session():
    """Run an interactive trading session."""
    agent = TradingAgent()

    print("=" * 70)
    print("AI Trading Assistant - Polymarket & Kalshi")
    print("=" * 70)
    print("I help you analyze prediction markets using real-time data.")
    print("")
    print("Commands:")
    print("  'quit'     - Exit")
    print("  'clear'    - Reset conversation")
    print("  'fed'      - Show Fed interest rate markets (Kalshi)")
    print("  'gdp'      - Show GDP/economics markets (Kalshi)")
    print("  'compare X'- Compare topic X across platforms")
    print("-" * 70)

    try:
        while True:
            try:
                user_input = input("\nYou: ").strip()

                if not user_input:
                    continue
                if user_input.lower() in ("quit", "exit", "q"):
                    break
                if user_input.lower() == "clear":
                    agent.clear_history()
                    print("Conversation cleared.")
                    continue
                if user_input.lower() == "fed":
                    print("\nFetching Fed markets from Kalshi...")
                    response = await agent.get_fed_prediction_markets()
                    print(response)
                    continue
                if user_input.lower() in ("gdp", "economics", "econ"):
                    print("\nFetching economics markets from Kalshi...")
                    response = await agent.get_economics_prediction_markets()
                    print(response)
                    continue
                if user_input.lower().startswith("compare "):
                    topic = user_input[8:].strip()
                    print(f"\nComparing '{topic}' across platforms...")
                    response = await agent.compare_platforms(topic)
                    print(response)
                    continue

                print("\nAgent: ", end="", flush=True)
                response = await agent.chat(user_input)
                print(response)

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")

    finally:
        await agent.close()

    print("\nGoodbye!")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        asyncio.run(run_demo())
    else:
        asyncio.run(interactive_session())
```

### src/api/__init__.py

```python
"""API module for the trading agent."""

from .server import app

__all__ = ["app"]
```

### src/api/server.py

```python
"""FastAPI server for the trading agent."""

import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from src.agents.trading_agent import TradingAgent


# Store agent instances per session (simple in-memory for demo)
agents: dict[str, TradingAgent] = {}


def get_or_create_agent(session_id: str) -> TradingAgent:
    """Get or create an agent for a session."""
    if session_id not in agents:
        agents[session_id] = TradingAgent()
    return agents[session_id]


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    print("Starting AI Trading Agent API...")
    yield
    print("Shutting down...")
    agents.clear()


app = FastAPI(
    title="AI Trading Agent",
    description="AI-powered trading agent for prediction markets",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    """Chat request model."""
    message: str
    session_id: str = "default"


class ChatResponse(BaseModel):
    """Chat response model."""
    response: str
    session_id: str


class AnalyzeRequest(BaseModel):
    """Token analysis request."""
    token: str
    session_id: str = "default"


@app.get("/")
async def root():
    """Serve the frontend."""
    return FileResponse("src/api/static/index.html")


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Send a message to the trading agent."""
    try:
        agent = get_or_create_agent(request.session_id)
        # Clear history for each chat to avoid accumulation issues
        agent.clear_history()
        response = await agent.chat(request.message)
        return ChatResponse(response=response, session_id=request.session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/analyze", response_model=ChatResponse)
async def analyze_token(request: AnalyzeRequest):
    """Perform comprehensive token analysis."""
    try:
        agent = get_or_create_agent(request.session_id)
        response = await agent.analyze_token(request.token)
        return ChatResponse(response=response, session_id=request.session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/trending")
async def get_trending(session_id: str = "default"):
    """Get trending tokens from KOL discussions."""
    try:
        agent = get_or_create_agent(session_id)
        agent.clear_history()
        response = await agent.get_trending_signals()
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/sentiment")
async def get_sentiment(topic: str, session_id: str = "default"):
    """Get market sentiment for a topic."""
    try:
        agent = get_or_create_agent(session_id)
        agent.clear_history()
        response = await agent.get_market_sentiment(topic)
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/clear")
async def clear_session(session_id: str = "default"):
    """Clear conversation history for a session."""
    if session_id in agents:
        agents[session_id].clear_history()
    return {"status": "cleared", "session_id": session_id}


# =========================================================================
# Polymarket Endpoints
# =========================================================================

@app.get("/api/polymarket/trending")
async def get_polymarket_trending(session_id: str = "default"):
    """Get trending events from Polymarket."""
    try:
        agent = get_or_create_agent(session_id)
        response = await agent.get_polymarket_trending()
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/polymarket/crypto")
async def get_polymarket_crypto(session_id: str = "default"):
    """Get crypto markets from Polymarket."""
    try:
        agent = get_or_create_agent(session_id)
        response = await agent.get_polymarket_crypto()
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/polymarket/search")
async def search_polymarket(query: str, session_id: str = "default"):
    """Search Polymarket markets."""
    try:
        agent = get_or_create_agent(session_id)
        response = await agent.search_polymarket(query)
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================================
# Kalshi Endpoints
# =========================================================================

@app.get("/api/kalshi/fed")
async def get_kalshi_fed(session_id: str = "default", limit: int = 10):
    """Get Federal Reserve interest rate markets from Kalshi."""
    try:
        agent = get_or_create_agent(session_id)
        response = await agent.get_fed_prediction_markets()
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/kalshi/economics")
async def get_kalshi_economics(session_id: str = "default", limit: int = 10):
    """Get economics markets (GDP, CPI) from Kalshi."""
    try:
        agent = get_or_create_agent(session_id)
        response = await agent.get_economics_prediction_markets()
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/kalshi/search")
async def search_kalshi(query: str, session_id: str = "default", limit: int = 10):
    """Search Kalshi markets."""
    try:
        agent = get_or_create_agent(session_id)
        markets = await agent.search_kalshi(query, limit=limit)
        formatted = agent._format_kalshi_markets(markets, f"Search: {query}")
        return ChatResponse(response=formatted, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# =========================================================================
# Combined Endpoints
# =========================================================================

@app.get("/api/compare")
async def compare_platforms(topic: str, session_id: str = "default"):
    """Compare prediction markets from both Polymarket and Kalshi."""
    try:
        agent = get_or_create_agent(session_id)
        agent.clear_history()
        response = await agent.compare_platforms(topic)
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/markets")
async def get_all_markets(topic: str, session_id: str = "default"):
    """Get prediction markets from both platforms for a topic."""
    try:
        agent = get_or_create_agent(session_id)
        agent.clear_history()
        response = await agent.get_prediction_markets(topic)
        return ChatResponse(response=response, session_id=session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "unifai_configured": bool(os.getenv("UNIFAI_AGENT_API_KEY")),
        "google_configured": bool(os.getenv("GOOGLE_API_KEY")),
        "platforms": ["polymarket", "kalshi"],
    }


# Mount static files
app.mount("/static", StaticFiles(directory="src/api/static"), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### src/api/static/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Trading Agent</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: #0f0f0f;
            color: #e0e0e0;
            height: 100vh;
            display: flex;
            flex-direction: column;
        }

        header {
            background: #1a1a1a;
            padding: 1rem 2rem;
            border-bottom: 1px solid #333;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        h1 {
            font-size: 1.5rem;
            font-weight: 600;
            color: #fff;
        }

        .status {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.875rem;
            color: #888;
        }

        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #22c55e;
        }

        .status-dot.error {
            background: #ef4444;
        }

        .container {
            display: flex;
            flex: 1;
            overflow: hidden;
        }

        .sidebar {
            width: 280px;
            background: #1a1a1a;
            border-right: 1px solid #333;
            padding: 1rem;
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .sidebar h2 {
            font-size: 0.875rem;
            text-transform: uppercase;
            color: #888;
            letter-spacing: 0.05em;
        }

        .quick-actions {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }

        .quick-btn {
            background: #2a2a2a;
            border: 1px solid #333;
            color: #e0e0e0;
            padding: 0.75rem 1rem;
            border-radius: 8px;
            cursor: pointer;
            text-align: left;
            transition: all 0.2s;
            font-size: 0.875rem;
        }

        .quick-btn:hover {
            background: #333;
            border-color: #444;
        }

        .quick-btn span {
            display: block;
            font-size: 0.75rem;
            color: #888;
            margin-top: 0.25rem;
        }

        .token-input {
            display: flex;
            gap: 0.5rem;
        }

        .token-input input {
            flex: 1;
            background: #2a2a2a;
            border: 1px solid #333;
            color: #e0e0e0;
            padding: 0.5rem;
            border-radius: 6px;
            font-size: 0.875rem;
        }

        .token-input input:focus {
            outline: none;
            border-color: #6366f1;
        }

        .token-input button {
            background: #6366f1;
            border: none;
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            cursor: pointer;
            font-size: 0.875rem;
        }

        .token-input button:hover {
            background: #5457e5;
        }

        .chat-area {
            flex: 1;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }

        .messages {
            flex: 1;
            overflow-y: auto;
            padding: 1.5rem;
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .message {
            max-width: 80%;
            padding: 1rem;
            border-radius: 12px;
            line-height: 1.5;
        }

        .message.user {
            background: #6366f1;
            color: white;
            align-self: flex-end;
            border-bottom-right-radius: 4px;
        }

        .message.assistant {
            background: #2a2a2a;
            align-self: flex-start;
            border-bottom-left-radius: 4px;
        }

        .message.assistant pre {
            background: #1a1a1a;
            padding: 0.75rem;
            border-radius: 6px;
            overflow-x: auto;
            margin: 0.5rem 0;
            font-size: 0.875rem;
        }

        .message.assistant code {
            background: #1a1a1a;
            padding: 0.125rem 0.375rem;
            border-radius: 4px;
            font-size: 0.875rem;
        }

        .message.system {
            background: #1e293b;
            color: #94a3b8;
            align-self: center;
            font-size: 0.875rem;
            max-width: 100%;
        }

        .message-time {
            font-size: 0.75rem;
            color: #888;
            margin-top: 0.5rem;
        }

        .input-area {
            padding: 1rem 1.5rem;
            background: #1a1a1a;
            border-top: 1px solid #333;
        }

        .input-wrapper {
            display: flex;
            gap: 0.75rem;
            max-width: 900px;
            margin: 0 auto;
        }

        #messageInput {
            flex: 1;
            background: #2a2a2a;
            border: 1px solid #333;
            color: #e0e0e0;
            padding: 0.875rem 1rem;
            border-radius: 12px;
            font-size: 1rem;
            resize: none;
            min-height: 48px;
            max-height: 120px;
        }

        #messageInput:focus {
            outline: none;
            border-color: #6366f1;
        }

        #sendBtn {
            background: #6366f1;
            border: none;
            color: white;
            padding: 0 1.5rem;
            border-radius: 12px;
            cursor: pointer;
            font-size: 1rem;
            font-weight: 500;
            transition: background 0.2s;
        }

        #sendBtn:hover {
            background: #5457e5;
        }

        #sendBtn:disabled {
            background: #4a4a4a;
            cursor: not-allowed;
        }

        .loading {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            color: #888;
            padding: 1rem;
        }

        .loading-dots {
            display: flex;
            gap: 4px;
        }

        .loading-dots span {
            width: 8px;
            height: 8px;
            background: #6366f1;
            border-radius: 50%;
            animation: bounce 1.4s infinite ease-in-out both;
        }

        .loading-dots span:nth-child(1) { animation-delay: -0.32s; }
        .loading-dots span:nth-child(2) { animation-delay: -0.16s; }

        @keyframes bounce {
            0%, 80%, 100% { transform: scale(0); }
            40% { transform: scale(1); }
        }

        .welcome {
            text-align: center;
            padding: 3rem;
            color: #888;
        }

        .welcome h2 {
            color: #e0e0e0;
            margin-bottom: 1rem;
            font-size: 1.5rem;
        }

        .welcome p {
            margin-bottom: 2rem;
            max-width: 500px;
            margin-left: auto;
            margin-right: auto;
        }

        .example-queries {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            justify-content: center;
        }

        .example-query {
            background: #2a2a2a;
            border: 1px solid #333;
            color: #e0e0e0;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            cursor: pointer;
            font-size: 0.875rem;
            transition: all 0.2s;
        }

        .example-query:hover {
            background: #333;
            border-color: #6366f1;
        }

        @media (max-width: 768px) {
            .sidebar {
                display: none;
            }
            .message {
                max-width: 90%;
            }
        }
    </style>
</head>
<body>
    <header>
        <h1>AI Trading Agent</h1>
        <div class="status">
            <div class="status-dot" id="statusDot"></div>
            <span id="statusText">Connecting...</span>
        </div>
    </header>

    <div class="container">
        <aside class="sidebar">
            <div>
                <h2>Kalshi (Regulated)</h2>
                <div class="quick-actions">
                    <button class="quick-btn" onclick="getKalshiFed()">
                        Fed Rates
                        <span>Interest rate predictions</span>
                    </button>
                    <button class="quick-btn" onclick="getKalshiEconomics()">
                        GDP / CPI
                        <span>Economics predictions</span>
                    </button>
                </div>
            </div>

            <div>
                <h2>Polymarket</h2>
                <div class="quick-actions">
                    <button class="quick-btn" onclick="getPolymarketTrending()">
                        Trending Events
                        <span>Popular markets</span>
                    </button>
                    <button class="quick-btn" onclick="getPolymarketCrypto()">
                        Crypto Markets
                        <span>BTC, ETH predictions</span>
                    </button>
                </div>
            </div>

            <div>
                <h2>Compare Markets</h2>
                <div class="token-input">
                    <input type="text" id="compareInput" placeholder="e.g., bitcoin, fed" onkeypress="if(event.key==='Enter')compareMarkets()">
                    <button onclick="compareMarkets()">Compare</button>
                </div>
            </div>

            <div>
                <h2>Analyze Token</h2>
                <div class="token-input">
                    <input type="text" id="tokenInput" placeholder="e.g., SOL, ETH" onkeypress="if(event.key==='Enter')analyzeToken()">
                    <button onclick="analyzeToken()">Go</button>
                </div>
            </div>

            <div>
                <button class="quick-btn" onclick="clearChat()" style="width: 100%;">
                    Clear Chat
                    <span>Start fresh</span>
                </button>
            </div>

            <div>
                <h2>Example Queries</h2>
                <div class="quick-actions">
                    <button class="quick-btn" onclick="sendMessage('What is the current price of SOL?')">
                        SOL Price
                    </button>
                    <button class="quick-btn" onclick="sendMessage('Search for news about Bitcoin ETF')">
                        Bitcoin News
                    </button>
                    <button class="quick-btn" onclick="sendMessage('Analyze market sentiment for Ethereum')">
                        ETH Sentiment
                    </button>
                </div>
            </div>
        </aside>

        <main class="chat-area">
            <div class="messages" id="messages">
                <div class="welcome">
                    <h2>Welcome to AI Trading Agent</h2>
                    <p>I analyze prediction markets from <strong>Kalshi</strong> (CFTC-regulated) and <strong>Polymarket</strong>.</p>
                    <div class="example-queries">
                        <button class="example-query" onclick="getKalshiFed()">Fed Rates</button>
                        <button class="example-query" onclick="getKalshiEconomics()">GDP / CPI</button>
                        <button class="example-query" onclick="getPolymarketTrending()">Polymarket</button>
                        <button class="example-query" onclick="compareMarketsDirect('interest rates')">Compare</button>
                    </div>
                </div>
            </div>

            <div class="input-area">
                <div class="input-wrapper">
                    <textarea
                        id="messageInput"
                        placeholder="Ask about prices, trends, or market sentiment..."
                        rows="1"
                        onkeydown="handleKeyDown(event)"
                    ></textarea>
                    <button id="sendBtn" onclick="sendCurrentMessage()">Send</button>
                </div>
            </div>
        </main>
    </div>

    <script>
        const API_BASE = '';
        let sessionId = 'session_' + Math.random().toString(36).substr(2, 9);
        let isLoading = false;

        // Check API health on load
        async function checkHealth() {
            try {
                const res = await fetch(`${API_BASE}/api/health`);
                const data = await res.json();

                const dot = document.getElementById('statusDot');
                const text = document.getElementById('statusText');

                if (data.status === 'healthy' && data.unifai_configured && data.google_configured) {
                    dot.classList.remove('error');
                    text.textContent = 'Connected';
                } else {
                    dot.classList.add('error');
                    text.textContent = 'API Keys Missing';
                }
            } catch (e) {
                document.getElementById('statusDot').classList.add('error');
                document.getElementById('statusText').textContent = 'Disconnected';
            }
        }

        function addMessage(content, role) {
            const messages = document.getElementById('messages');
            const welcome = messages.querySelector('.welcome');
            if (welcome) welcome.remove();

            const div = document.createElement('div');
            div.className = `message ${role}`;

            // Simple markdown-like formatting
            let formatted = content
                .replace(/```(\w*)\n([\s\S]*?)```/g, '<pre><code>$2</code></pre>')
                .replace(/`([^`]+)`/g, '<code>$1</code>')
                .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
                .replace(/\*([^*]+)\*/g, '<em>$1</em>')
                .replace(/^## (.+)$/gm, '<h3>$1</h3>')
                .replace(/^- (.+)$/gm, '<li>$1</li>')
                .replace(/\n/g, '<br>');

            div.innerHTML = formatted;
            messages.appendChild(div);
            messages.scrollTop = messages.scrollHeight;
        }

        function addLoading() {
            const messages = document.getElementById('messages');
            const div = document.createElement('div');
            div.className = 'loading';
            div.id = 'loadingIndicator';
            div.innerHTML = `
                <div class="loading-dots">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
                <span>Thinking...</span>
            `;
            messages.appendChild(div);
            messages.scrollTop = messages.scrollHeight;
        }

        function removeLoading() {
            const loading = document.getElementById('loadingIndicator');
            if (loading) loading.remove();
        }

        async function sendMessage(message) {
            if (isLoading || !message.trim()) return;

            isLoading = true;
            document.getElementById('sendBtn').disabled = true;

            addMessage(message, 'user');
            addLoading();

            try {
                const res = await fetch(`${API_BASE}/api/chat`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message, session_id: sessionId })
                });

                const data = await res.json();
                removeLoading();

                if (res.ok) {
                    addMessage(data.response, 'assistant');
                } else {
                    addMessage(`Error: ${data.detail || 'Something went wrong'}`, 'system');
                }
            } catch (e) {
                removeLoading();
                addMessage(`Error: ${e.message}`, 'system');
            }

            isLoading = false;
            document.getElementById('sendBtn').disabled = false;
        }

        function sendCurrentMessage() {
            const input = document.getElementById('messageInput');
            const message = input.value.trim();
            if (message) {
                sendMessage(message);
                input.value = '';
                input.style.height = 'auto';
            }
        }

        function handleKeyDown(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendCurrentMessage();
            }
        }

        async function analyzeToken() {
            const input = document.getElementById('tokenInput');
            const token = input.value.trim().toUpperCase();
            if (!token) return;

            input.value = '';
            await sendMessage(`Analyze ${token} - get current price, social signals, and news`);
        }

        function analyzeTokenDirect(token) {
            sendMessage(`Analyze ${token} - get current price, social signals, and news`);
        }

        async function getTrending() {
            if (isLoading) return;

            isLoading = true;
            document.getElementById('sendBtn').disabled = true;

            addMessage('Get trending tokens from KOL discussions', 'user');
            addLoading();

            try {
                const res = await fetch(`${API_BASE}/api/trending?session_id=${sessionId}`);
                const data = await res.json();
                removeLoading();

                if (res.ok) {
                    addMessage(data.response, 'assistant');
                } else {
                    addMessage(`Error: ${data.detail || 'Something went wrong'}`, 'system');
                }
            } catch (e) {
                removeLoading();
                addMessage(`Error: ${e.message}`, 'system');
            }

            isLoading = false;
            document.getElementById('sendBtn').disabled = false;
        }

        async function clearChat() {
            try {
                await fetch(`${API_BASE}/api/clear?session_id=${sessionId}`, { method: 'POST' });
            } catch (e) {}

            document.getElementById('messages').innerHTML = `
                <div class="welcome">
                    <h2>Welcome to AI Trading Agent</h2>
                    <p>I analyze prediction markets from <strong>Kalshi</strong> (CFTC-regulated) and <strong>Polymarket</strong>.</p>
                    <div class="example-queries">
                        <button class="example-query" onclick="getKalshiFed()">Fed Rates</button>
                        <button class="example-query" onclick="getKalshiEconomics()">GDP / CPI</button>
                        <button class="example-query" onclick="getPolymarketTrending()">Polymarket</button>
                        <button class="example-query" onclick="compareMarketsDirect('interest rates')">Compare</button>
                    </div>
                </div>
            `;
            addMessage('Chat cleared. Starting fresh conversation.', 'system');
        }

        // Polymarket Functions
        async function getPolymarketTrending() {
            if (isLoading) return;

            isLoading = true;
            document.getElementById('sendBtn').disabled = true;

            addMessage('Get trending prediction markets from Polymarket', 'user');
            addLoading();

            try {
                const res = await fetch(`${API_BASE}/api/polymarket/trending?session_id=${sessionId}`);
                const data = await res.json();
                removeLoading();

                if (res.ok) {
                    addMessage(data.response, 'assistant');
                } else {
                    addMessage(`Error: ${data.detail || 'Polymarket API may be rate-limited. Try Kalshi instead.'}`, 'system');
                }
            } catch (e) {
                removeLoading();
                addMessage(`Error: ${e.message}`, 'system');
            }

            isLoading = false;
            document.getElementById('sendBtn').disabled = false;
        }

        async function getPolymarketCrypto() {
            if (isLoading) return;

            isLoading = true;
            document.getElementById('sendBtn').disabled = true;

            addMessage('Get crypto prediction markets from Polymarket', 'user');
            addLoading();

            try {
                const res = await fetch(`${API_BASE}/api/polymarket/crypto?session_id=${sessionId}`);
                const data = await res.json();
                removeLoading();

                if (res.ok) {
                    addMessage(data.response, 'assistant');
                } else {
                    addMessage(`Error: ${data.detail || 'Polymarket API may be rate-limited. Try Kalshi instead.'}`, 'system');
                }
            } catch (e) {
                removeLoading();
                addMessage(`Error: ${e.message}`, 'system');
            }

            isLoading = false;
            document.getElementById('sendBtn').disabled = false;
        }

        // Kalshi Functions
        async function getKalshiFed() {
            if (isLoading) return;

            isLoading = true;
            document.getElementById('sendBtn').disabled = true;

            addMessage('Get Federal Reserve interest rate markets from Kalshi', 'user');
            addLoading();

            try {
                const res = await fetch(`${API_BASE}/api/kalshi/fed?session_id=${sessionId}`);
                const data = await res.json();
                removeLoading();

                if (res.ok) {
                    addMessage(data.response, 'assistant');
                } else {
                    addMessage(`Error: ${data.detail || 'Something went wrong'}`, 'system');
                }
            } catch (e) {
                removeLoading();
                addMessage(`Error: ${e.message}`, 'system');
            }

            isLoading = false;
            document.getElementById('sendBtn').disabled = false;
        }

        async function getKalshiEconomics() {
            if (isLoading) return;

            isLoading = true;
            document.getElementById('sendBtn').disabled = true;

            addMessage('Get GDP and CPI economics markets from Kalshi', 'user');
            addLoading();

            try {
                const res = await fetch(`${API_BASE}/api/kalshi/economics?session_id=${sessionId}`);
                const data = await res.json();
                removeLoading();

                if (res.ok) {
                    addMessage(data.response, 'assistant');
                } else {
                    addMessage(`Error: ${data.detail || 'Something went wrong'}`, 'system');
                }
            } catch (e) {
                removeLoading();
                addMessage(`Error: ${e.message}`, 'system');
            }

            isLoading = false;
            document.getElementById('sendBtn').disabled = false;
        }

        async function compareMarkets() {
            const input = document.getElementById('compareInput');
            const topic = input.value.trim();
            if (!topic) return;

            input.value = '';
            await compareMarketsDirect(topic);
        }

        async function compareMarketsDirect(topic) {
            if (isLoading) return;

            isLoading = true;
            document.getElementById('sendBtn').disabled = true;

            addMessage(`Compare prediction markets for: ${topic}`, 'user');
            addLoading();

            try {
                const res = await fetch(`${API_BASE}/api/compare?topic=${encodeURIComponent(topic)}&session_id=${sessionId}`);
                const data = await res.json();
                removeLoading();

                if (res.ok) {
                    addMessage(data.response, 'assistant');
                } else {
                    addMessage(`Error: ${data.detail || 'Something went wrong'}`, 'system');
                }
            } catch (e) {
                removeLoading();
                addMessage(`Error: ${e.message}`, 'system');
            }

            isLoading = false;
            document.getElementById('sendBtn').disabled = false;
        }

        // Auto-resize textarea
        document.getElementById('messageInput').addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = Math.min(this.scrollHeight, 120) + 'px';
        });

        // Initialize
        checkHealth();
        setInterval(checkHealth, 30000);
    </script>
</body>
</html>
```

### src/markets/__init__.py

```python
"""Prediction market integrations."""

from .kalshi import KalshiClient
from .polymarket import PolymarketClient

__all__ = ["KalshiClient", "PolymarketClient"]
```

### src/markets/kalshi.py

```python
"""Kalshi prediction market API client.

Kalshi is a CFTC-regulated prediction market. This client provides access to
market data and trading functionality.

API Documentation: https://docs.kalshi.com
Base URL: https://api.elections.kalshi.com/trade-api/v2

Note: Despite the 'elections' subdomain, this API provides access to ALL Kalshi markets.
"""

import os
from dataclasses import dataclass
from datetime import datetime
from typing import Any

import httpx
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.elections.kalshi.com/trade-api/v2"


@dataclass
class KalshiMarket:
    """Represents a Kalshi market."""
    ticker: str
    title: str
    status: str
    yes_price: float
    no_price: float
    volume: int
    open_interest: int
    close_time: datetime | None = None
    result: str | None = None

    @classmethod
    def from_api(cls, data: dict) -> "KalshiMarket":
        """Create from API response."""
        close_time = None
        if data.get("close_time"):
            try:
                close_time = datetime.fromisoformat(data["close_time"].replace("Z", "+00:00"))
            except (ValueError, TypeError):
                pass

        return cls(
            ticker=data.get("ticker", ""),
            title=data.get("title", ""),
            status=data.get("status", ""),
            yes_price=data.get("yes_ask", 0) / 100 if data.get("yes_ask") else 0,
            no_price=data.get("no_ask", 0) / 100 if data.get("no_ask") else 0,
            volume=data.get("volume", 0),
            open_interest=data.get("open_interest", 0),
            close_time=close_time,
            result=data.get("result"),
        )

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "ticker": self.ticker,
            "title": self.title,
            "status": self.status,
            "yes_price": self.yes_price,
            "no_price": self.no_price,
            "volume": self.volume,
            "open_interest": self.open_interest,
            "close_time": self.close_time.isoformat() if self.close_time else None,
            "result": self.result,
        }


@dataclass
class KalshiOrderBook:
    """Represents orderbook data."""
    ticker: str
    yes_bids: list[dict]
    no_bids: list[dict]
    spread: float

    @classmethod
    def from_api(cls, ticker: str, data: dict) -> "KalshiOrderBook":
        """Create from API response."""
        yes_bids = data.get("yes", [])
        no_bids = data.get("no", [])

        # Calculate spread
        best_yes = yes_bids[0]["price"] / 100 if yes_bids else 0
        best_no = no_bids[0]["price"] / 100 if no_bids else 0
        spread = 1 - best_yes - best_no if best_yes and best_no else 0

        return cls(
            ticker=ticker,
            yes_bids=yes_bids,
            no_bids=no_bids,
            spread=spread,
        )


class KalshiClient:
    """Client for Kalshi API.

    Provides access to market data. Trading requires authentication.

    Usage:
        client = KalshiClient()

        # Get all active markets
        markets = await client.get_markets(status="open")

        # Search markets
        markets = await client.search_markets("bitcoin")

        # Get specific market
        market = await client.get_market("BTC-25JAN-100K")

        # Get orderbook
        orderbook = await client.get_orderbook("BTC-25JAN-100K")
    """

    def __init__(self, api_key: str | None = None):
        """Initialize the Kalshi client.

        Args:
            api_key: Optional API key for authenticated endpoints
        """
        self.api_key = api_key or os.getenv("KALSHI_API_KEY")
        self.base_url = BASE_URL
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        """Get or create HTTP client."""
        if self._client is None:
            headers = {"Accept": "application/json"}
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            self._client = httpx.AsyncClient(
                base_url=self.base_url,
                headers=headers,
                timeout=30.0,
            )
        return self._client

    async def close(self):
        """Close the HTTP client."""
        if self._client:
            await self._client.aclose()
            self._client = None

    async def _request(self, method: str, endpoint: str, **kwargs) -> dict[str, Any]:
        """Make an API request."""
        client = await self._get_client()
        response = await client.request(method, endpoint, **kwargs)
        response.raise_for_status()
        return response.json()

    async def get_markets(
        self,
        series_ticker: str | None = None,
        status: str | None = None,
        limit: int = 100,
        cursor: str | None = None,
    ) -> list[KalshiMarket]:
        """Get markets with optional filters.

        Args:
            series_ticker: Filter by series (e.g., "KXBTC" for Bitcoin markets)
            status: Filter by status ("open", "closed", "settled")
            limit: Max markets to return (default 100)
            cursor: Pagination cursor

        Returns:
            List of KalshiMarket objects
        """
        params: dict[str, Any] = {"limit": limit}
        if series_ticker:
            params["series_ticker"] = series_ticker
        if status:
            params["status"] = status
        if cursor:
            params["cursor"] = cursor

        data = await self._request("GET", "/markets", params=params)
        markets = data.get("markets", [])
        return [KalshiMarket.from_api(m) for m in markets]

    async def get_market(self, ticker: str) -> KalshiMarket | None:
        """Get a specific market by ticker.

        Args:
            ticker: Market ticker (e.g., "BTC-25JAN-100K")

        Returns:
            KalshiMarket or None if not found
        """
        try:
            data = await self._request("GET", f"/markets/{ticker}")
            market_data = data.get("market", {})
            return KalshiMarket.from_api(market_data) if market_data else None
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return None
            raise

    async def search_markets(
        self,
        query: str,
        status: str = "open",
        limit: int = 20,
    ) -> list[KalshiMarket]:
        """Search markets by keyword.

        Args:
            query: Search query
            status: Filter by status
            limit: Max results

        Returns:
            List of matching markets
        """
        # Kalshi doesn't have a direct search endpoint, so we fetch markets
        # and filter client-side. For production, use their events endpoint.
        markets = await self.get_markets(status=status, limit=200)

        query_lower = query.lower()
        matching = [
            m for m in markets
            if query_lower in m.title.lower() or query_lower in m.ticker.lower()
        ]
        return matching[:limit]

    async def get_orderbook(self, ticker: str) -> KalshiOrderBook | None:
        """Get orderbook for a market.

        Args:
            ticker: Market ticker

        Returns:
            KalshiOrderBook or None if not found
        """
        try:
            data = await self._request("GET", f"/markets/{ticker}/orderbook")
            orderbook = data.get("orderbook", {})
            return KalshiOrderBook.from_api(ticker, orderbook) if orderbook else None
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return None
            raise

    async def get_series(self, ticker: str) -> dict[str, Any] | None:
        """Get series information.

        Args:
            ticker: Series ticker (e.g., "KXBTC")

        Returns:
            Series data or None
        """
        try:
            data = await self._request("GET", f"/series/{ticker}")
            return data.get("series")
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return None
            raise

    async def get_event(self, ticker: str) -> dict[str, Any] | None:
        """Get event details.

        Args:
            ticker: Event ticker

        Returns:
            Event data or None
        """
        try:
            data = await self._request("GET", f"/events/{ticker}")
            return data.get("event")
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return None
            raise

    async def get_trending_markets(self, limit: int = 10) -> list[KalshiMarket]:
        """Get trending/high-volume markets.

        Args:
            limit: Number of markets to return

        Returns:
            List of markets sorted by volume
        """
        markets = await self.get_markets(status="open", limit=200)
        # Sort by volume descending
        markets.sort(key=lambda m: m.volume, reverse=True)
        return markets[:limit]

    async def get_fed_markets(self, limit: int = 10) -> list[KalshiMarket]:
        """Get Federal Reserve interest rate markets.

        Args:
            limit: Number of markets to return

        Returns:
            List of Fed-related markets
        """
        return await self.get_markets(series_ticker="KXFED", status="open", limit=limit)

    async def get_crypto_markets(self, limit: int = 10) -> list[KalshiMarket]:
        """Get cryptocurrency-related markets.

        Args:
            limit: Number of markets to return

        Returns:
            List of crypto markets
        """
        # Kalshi has various crypto series
        crypto_series = ["KXBTC", "KXETH", "KXBTCD"]
        all_markets = []
        for series in crypto_series:
            try:
                markets = await self.get_markets(series_ticker=series, status="open", limit=20)
                all_markets.extend(markets)
            except Exception:
                continue
        all_markets.sort(key=lambda m: m.volume, reverse=True)
        return all_markets[:limit]

    async def get_economics_markets(self, limit: int = 10) -> list[KalshiMarket]:
        """Get economics-related markets (CPI, GDP, etc).

        Args:
            limit: Number of markets to return

        Returns:
            List of economics markets
        """
        econ_series = ["KXCPI", "KXGDP", "CPIYOY", "KXECONSTATCORECPIYOY"]
        all_markets = []
        for series in econ_series:
            try:
                markets = await self.get_markets(series_ticker=series, status="open", limit=20)
                all_markets.extend(markets)
            except Exception:
                continue
        all_markets.sort(key=lambda m: m.volume, reverse=True)
        return all_markets[:limit]

    async def get_all_series(self) -> list[dict]:
        """Get all available series.

        Returns:
            List of series metadata
        """
        data = await self._request("GET", "/series")
        return data.get("series", [])

    async def get_events(
        self,
        status: str | None = None,
        limit: int = 20,
    ) -> list[dict]:
        """Get events.

        Args:
            status: Filter by status
            limit: Max events to return

        Returns:
            List of event data
        """
        params: dict[str, Any] = {"limit": limit}
        if status:
            params["status"] = status

        data = await self._request("GET", "/events", params=params)
        return data.get("events", [])


async def demo():
    """Demo the Kalshi client."""
    client = KalshiClient()

    try:
        print("=" * 70)
        print("KALSHI API DEMO")
        print("=" * 70)

        # Get Fed markets
        print("\n1. Federal Reserve Interest Rate Markets:")
        print("-" * 70)
        fed_markets = await client.get_fed_markets(limit=5)
        for m in fed_markets:
            print(f"  {m.ticker}")
            print(f"    {m.title[:60]}")
            print(f"    YES: ${m.yes_price:.2f} | Vol: {m.volume:,}")

        # Get economics markets
        print("\n2. Economics Markets (CPI, GDP):")
        print("-" * 70)
        econ = await client.get_economics_markets(limit=5)
        if econ:
            for m in econ:
                print(f"  {m.ticker}: {m.title[:50]}")
                print(f"    YES: ${m.yes_price:.2f}")
        else:
            print("  No active economics markets found")

        # Get events
        print("\n3. Recent Events:")
        print("-" * 70)
        events = await client.get_events(limit=10)
        categories = {}
        for e in events:
            cat = e.get("category", "Other")
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(e.get("title", ""))

        for cat, titles in list(categories.items())[:5]:
            print(f"  {cat}:")
            for t in titles[:2]:
                print(f"    - {t[:55]}...")

    finally:
        await client.close()


if __name__ == "__main__":
    import asyncio
    asyncio.run(demo())
```

### src/markets/polymarket.py

```python
"""Polymarket prediction market client.

This provides a thin wrapper around UnifAI's Polymarket tools for consistency
with the Kalshi client interface.

For direct Polymarket API access, the UnifAI tools provide comprehensive coverage:
- polymarket--127--search
- polymarket--127--searchPolymarketMarkets
- polymarket--127--searchPolymarketEvents
- polymarket--127--getEventsByCategory
- polymarket--127--getPrices
- polymarket--127--getOrderBooks
- polymarket--127--limitOrderBuy/Sell
- polymarket--127--marketOrderBuy/Sell
"""

import json
import os
from dataclasses import dataclass
from typing import Any

from dotenv import load_dotenv
import unifai
import litellm

load_dotenv()

DEFAULT_MODEL = os.getenv("LLM_MODEL", "gemini/gemini-3-flash-preview")


@dataclass
class PolymarketEvent:
    """Represents a Polymarket event."""
    id: str
    title: str
    slug: str
    volume: float
    markets: list[dict]

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "slug": self.slug,
            "volume": self.volume,
            "markets": self.markets,
        }


@dataclass
class PolymarketMarket:
    """Represents a Polymarket market."""
    condition_id: str
    question: str
    slug: str
    yes_price: float
    no_price: float
    volume: float
    liquidity: float
    token_id: str | None = None

    def to_dict(self) -> dict:
        return {
            "condition_id": self.condition_id,
            "question": self.question,
            "slug": self.slug,
            "yes_price": self.yes_price,
            "no_price": self.no_price,
            "volume": self.volume,
            "liquidity": self.liquidity,
            "token_id": self.token_id,
        }


class PolymarketClient:
    """Client for Polymarket via UnifAI tools.

    This wraps UnifAI's Polymarket tools to provide a consistent interface.

    Usage:
        client = PolymarketClient()

        # Get trending events
        events = await client.get_trending_events()

        # Search markets
        markets = await client.search_markets("bitcoin")

        # Get events by category
        events = await client.get_events_by_category("crypto")
    """

    CATEGORIES = [
        "trending", "new", "politics", "crypto", "tech",
        "culture", "sports", "world", "economy", "trump", "elections"
    ]

    def __init__(self, api_key: str | None = None, model: str | None = None):
        """Initialize the Polymarket client.

        Args:
            api_key: UnifAI agent API key
            model: LLM model to use for tool orchestration
        """
        self.api_key = api_key or os.getenv("UNIFAI_AGENT_API_KEY")
        if not self.api_key:
            raise ValueError("UNIFAI_AGENT_API_KEY is required")

        self.model = model or DEFAULT_MODEL
        self.tools = unifai.Tools(api_key=self.api_key)

    async def _call_tool(self, tool_name: str, params: dict) -> Any:
        """Call a specific Polymarket tool via UnifAI."""
        available_tools = await self.tools.get_tools(dynamic_tools=True)

        messages = [
            {"role": "system", "content": "You are a helpful assistant. Call the requested tool and return the raw result."},
            {"role": "user", "content": f"Call the tool {tool_name} with parameters: {json.dumps(params)}. Return only the tool result."},
        ]

        response = await litellm.acompletion(
            model=self.model,
            messages=messages,
            tools=available_tools,
            temperature=1.0,  # Gemini 3 requires temp=1.0 to avoid looping
        )

        message = response.choices[0].message
        if message.tool_calls:
            results = await self.tools.call_tools(message.tool_calls)
            if results:
                result = results[0]
                if isinstance(result, dict) and "content" in result:
                    try:
                        return json.loads(result["content"])
                    except (json.JSONDecodeError, TypeError):
                        return result["content"]
                return result
        return None

    async def get_events_by_category(
        self,
        category: str = "trending",
    ) -> list[dict]:
        """Get events by category.

        Args:
            category: One of: trending, new, politics, crypto, tech, culture,
                     sports, world, economy, trump, elections

        Returns:
            List of events with their markets
        """
        if category not in self.CATEGORIES:
            raise ValueError(f"Invalid category. Must be one of: {self.CATEGORIES}")

        result = await self._call_tool(
            "polymarket--127--getEventsByCategory",
            {"category": category}
        )
        return result if isinstance(result, list) else []

    async def search_markets(
        self,
        query: str,
        limit: int = 10,
    ) -> list[dict]:
        """Search for markets by text query.

        Args:
            query: Search query
            limit: Max results to return

        Returns:
            List of matching markets
        """
        result = await self._call_tool(
            "polymarket--127--search",
            {"q": query}
        )
        if isinstance(result, list):
            return result[:limit]
        return []

    async def get_markets(
        self,
        tag: str | None = None,
        active: bool = True,
        limit: int = 10,
    ) -> list[dict]:
        """Get markets with filters.

        Args:
            tag: Filter by tag (e.g., "crypto", "politics")
            active: Include only active markets
            limit: Max results

        Returns:
            List of markets
        """
        params = {
            "active": active,
            "limit": limit,
        }
        if tag:
            params["tag"] = tag

        result = await self._call_tool(
            "polymarket--127--searchPolymarketMarkets",
            params
        )
        return result if isinstance(result, list) else []

    async def get_prices(
        self,
        token_ids: list[str],
        sides: list[str] | None = None,
    ) -> list[dict]:
        """Get prices for specific tokens.

        Args:
            token_ids: List of token IDs
            sides: List of sides ('buy' or 'sell'), same length as token_ids

        Returns:
            Price data for each token
        """
        if sides is None:
            sides = ["buy"] * len(token_ids)

        result = await self._call_tool(
            "polymarket--127--getPrices",
            {"tokenIds": token_ids, "sides": sides}
        )
        return result if isinstance(result, list) else []

    async def get_orderbooks(
        self,
        token_ids: list[str],
        sides: list[str] | None = None,
    ) -> list[dict]:
        """Get orderbooks for specific tokens.

        Args:
            token_ids: List of token IDs
            sides: List of sides

        Returns:
            Orderbook data for each token
        """
        if sides is None:
            sides = ["buy"] * len(token_ids)

        result = await self._call_tool(
            "polymarket--127--getOrderBooks",
            {"tokenIds": token_ids, "sides": sides}
        )
        return result if isinstance(result, list) else []

    async def get_trending_events(self, limit: int = 10) -> list[dict]:
        """Get trending events.

        Args:
            limit: Number of events to return

        Returns:
            List of trending events
        """
        events = await self.get_events_by_category("trending")
        return events[:limit] if events else []

    async def get_crypto_markets(self, limit: int = 10) -> list[dict]:
        """Get crypto-related markets.

        Args:
            limit: Number of markets to return

        Returns:
            List of crypto markets
        """
        events = await self.get_events_by_category("crypto")
        return events[:limit] if events else []

    async def get_politics_markets(self, limit: int = 10) -> list[dict]:
        """Get politics-related markets.

        Args:
            limit: Number of markets to return

        Returns:
            List of politics markets
        """
        events = await self.get_events_by_category("politics")
        return events[:limit] if events else []


async def demo():
    """Demo the Polymarket client."""
    client = PolymarketClient()

    print("=" * 70)
    print("POLYMARKET CLIENT DEMO")
    print("=" * 70)

    # Get trending events
    print("\n1. Trending Events:")
    print("-" * 70)
    events = await client.get_trending_events(limit=3)
    for event in events:
        print(f"  {event.get('title', 'N/A')}")
        print(f"    Volume: ${event.get('volume', 0):,.0f}")

    # Get crypto markets
    print("\n2. Crypto Markets:")
    print("-" * 70)
    crypto = await client.get_crypto_markets(limit=3)
    for event in crypto:
        print(f"  {event.get('title', 'N/A')}")

    # Search for specific topic
    print("\n3. Search 'bitcoin':")
    print("-" * 70)
    results = await client.search_markets("bitcoin", limit=3)
    for r in results:
        print(f"  {r}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(demo())
```

### src/signals/__init__.py

```python
"""Social and on-chain signal processors."""

from .social import SocialSignalProcessor, SocialSignal, SignalType

__all__ = ["SocialSignalProcessor", "SocialSignal", "SignalType"]
```

### src/signals/social.py

```python
"""Social signal processing using UnifAI tools.

Available UnifAI tools for social signals:
- TokenAnalysis--25--analyzeToken: Token analysis with social metrics
- Twitter--68--searchTweets: Search tweets by query
- Twitter--68--getUserTimeline: Get user's tweet timeline
- Elfa--18--getTrendingTokens: Trending tokens by KOLs on X/Twitter
- Elfa--18--getEventSummary: Event summaries from keyword mentions
- SerpAPI--21--newsSearch: Google News search
"""

import asyncio
import json
import os
from dataclasses import dataclass
from enum import Enum
from typing import Any

from dotenv import load_dotenv
import unifai
import litellm

load_dotenv()

DEFAULT_MODEL = os.getenv("LLM_MODEL", "gemini/gemini-3-flash-preview")


class SignalType(Enum):
    """Types of social signals."""
    SENTIMENT = "sentiment"
    TRENDING = "trending"
    NEWS = "news"
    KOL_MENTIONS = "kol_mentions"
    TWITTER_SEARCH = "twitter_search"


@dataclass
class SocialSignal:
    """Represents a processed social signal."""
    signal_type: SignalType
    source: str
    data: dict[str, Any]
    raw_response: Any = None

    @property
    def sentiment_score(self) -> float | None:
        """Extract sentiment score if available."""
        return self.data.get("sentiment_score")

    @property
    def mentions_count(self) -> int | None:
        """Extract mentions count if available."""
        return self.data.get("mentions_count")

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "signal_type": self.signal_type.value,
            "source": self.source,
            "data": self.data,
        }


class SocialSignalProcessor:
    """Process social signals from various sources via UnifAI."""

    TOOL_PROMPT = """You are a social signal extraction assistant. Your job is to:
1. Use the provided UnifAI tools to fetch social data
2. Extract and structure the relevant signals
3. Return the data in a clean JSON format

Always respond with valid JSON containing the extracted data."""

    def __init__(self, api_key: str | None = None, model: str | None = None):
        self.api_key = api_key or os.getenv("UNIFAI_AGENT_API_KEY")
        if not self.api_key:
            raise ValueError("UNIFAI_AGENT_API_KEY is required")

        self.model = model or DEFAULT_MODEL
        self.tools = unifai.Tools(api_key=self.api_key)

    async def _execute_with_tools(self, prompt: str) -> dict[str, Any]:
        """Execute a prompt with UnifAI tools and return structured data."""
        available_tools = await self.tools.get_tools(dynamic_tools=True)

        messages = [
            {"role": "system", "content": self.TOOL_PROMPT},
            {"role": "user", "content": prompt},
        ]

        # Allow multiple tool call rounds
        for _ in range(3):
            response = await litellm.acompletion(
                model=self.model,
                messages=messages,
                tools=available_tools if available_tools else None,
                temperature=1.0,  # Gemini 3 requires temp=1.0 to avoid looping
            )

            message = response.choices[0].message

            if not message.tool_calls:
                # Try to parse JSON from response
                content = message.content or ""
                try:
                    # Extract JSON from response
                    if "```json" in content:
                        json_str = content.split("```json")[1].split("```")[0]
                        return json.loads(json_str)
                    elif "{" in content:
                        start = content.index("{")
                        end = content.rindex("}") + 1
                        return json.loads(content[start:end])
                except (json.JSONDecodeError, ValueError):
                    pass
                return {"raw_response": content}

            # Execute tool calls
            messages.append(message.model_dump())
            results = await self.tools.call_tools(message.tool_calls)

            for tool_call, result in zip(message.tool_calls, results):
                result_content = result if isinstance(result, str) else json.dumps(result)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result_content,
                })

        return {"error": "Max iterations reached"}

    async def get_token_sentiment(self, token: str) -> SocialSignal:
        """Get social sentiment analysis for a token.

        Args:
            token: Token ticker (e.g., 'BTC', 'ETH') or contract address

        Returns:
            SocialSignal with sentiment data
        """
        prompt = f"""Use the TokenAnalysis tool to analyze the token: {token}

Extract and return JSON with:
- sentiment_score: overall sentiment (-1 to 1 scale, or null if unavailable)
- sentiment_label: bullish/bearish/neutral
- social_volume: number of social mentions
- social_dominance: percentage of social volume vs total market
- social_contributors: number of unique contributors
- trending_rank: if available
- key_topics: list of main discussion topics"""

        result = await self._execute_with_tools(prompt)
        return SocialSignal(
            signal_type=SignalType.SENTIMENT,
            source="TokenAnalysis",
            data=result,
            raw_response=result,
        )

    async def get_trending_tokens(
        self,
        time_window: str = "24h",
        min_mentions: int = 5,
    ) -> SocialSignal:
        """Get trending tokens from KOL discussions on X/Twitter.

        Args:
            time_window: Time window for trending (e.g., '1h', '24h', '7d')
            min_mentions: Minimum mentions to be considered trending

        Returns:
            SocialSignal with trending tokens data
        """
        prompt = f"""Use the Elfa getTrendingTokens tool to get tokens trending among web3 KOLs.
Time window: {time_window}
Minimum mentions: {min_mentions}

Return JSON with:
- tokens: list of objects containing:
  - symbol: token symbol
  - name: token name (if available)
  - mentions: number of mentions
  - sentiment: overall sentiment if available
  - change_24h: mention change vs previous period"""

        result = await self._execute_with_tools(prompt)
        return SocialSignal(
            signal_type=SignalType.TRENDING,
            source="Elfa",
            data=result,
            raw_response=result,
        )

    async def search_twitter(
        self,
        query: str,
        search_type: str = "Top",
        limit: int = 10,
    ) -> SocialSignal:
        """Search Twitter/X for relevant discussions.

        Args:
            query: Search query (e.g., '$BTC prediction market')
            search_type: 'Top' or 'Latest'
            limit: Number of results to return

        Returns:
            SocialSignal with tweet data
        """
        prompt = f"""Use the Twitter searchTweets tool to search for: {query}
Search type: {search_type}

Return JSON with:
- tweets: list of up to {limit} tweets containing:
  - text: tweet content
  - author: username
  - engagement: likes + retweets + replies
  - timestamp: when posted
- total_results: total number of results found
- overall_sentiment: quick assessment of sentiment (bullish/bearish/neutral)"""

        result = await self._execute_with_tools(prompt)
        return SocialSignal(
            signal_type=SignalType.TWITTER_SEARCH,
            source="Twitter",
            data=result,
            raw_response=result,
        )

    async def get_crypto_news(self, query: str, limit: int = 5) -> SocialSignal:
        """Get recent crypto news for a topic.

        Args:
            query: News search query
            limit: Number of articles to return

        Returns:
            SocialSignal with news data
        """
        prompt = f"""Use the SerpAPI newsSearch tool to search for crypto news: {query}

Return JSON with:
- articles: list of up to {limit} articles containing:
  - title: article headline
  - source: news source name
  - url: article URL
  - snippet: brief description
  - published: publication date
- news_sentiment: overall sentiment from headlines (bullish/bearish/neutral)"""

        result = await self._execute_with_tools(prompt)
        return SocialSignal(
            signal_type=SignalType.NEWS,
            source="SerpAPI",
            data=result,
            raw_response=result,
        )

    async def get_event_summary(
        self,
        keyword: str,
        time_window: str = "24h",
    ) -> SocialSignal:
        """Get event summary for a keyword from social mentions.

        Args:
            keyword: Keyword to track (e.g., 'Polymarket', 'Bitcoin ETF')
            time_window: Time window for summary

        Returns:
            SocialSignal with event summary
        """
        prompt = f"""Use the Elfa getEventSummary tool to get a summary of events around: {keyword}
Time window: {time_window}

Return JSON with:
- summary: brief summary of key events/discussions
- key_events: list of notable events or developments
- sentiment_trend: how sentiment has changed
- volume_trend: how discussion volume has changed
- key_influencers: notable accounts discussing this topic"""

        result = await self._execute_with_tools(prompt)
        return SocialSignal(
            signal_type=SignalType.KOL_MENTIONS,
            source="Elfa",
            data=result,
            raw_response=result,
        )

    async def get_aggregated_signals(self, token: str) -> dict[str, SocialSignal]:
        """Get all available social signals for a token.

        Args:
            token: Token ticker or address

        Returns:
            Dictionary of signal types to SocialSignal objects
        """
        # Run all signal fetches concurrently
        results = await asyncio.gather(
            self.get_token_sentiment(token),
            self.search_twitter(f"${token} crypto", limit=5),
            self.get_crypto_news(f"{token} cryptocurrency", limit=3),
            return_exceptions=True,
        )

        signals = {}
        signal_types = [SignalType.SENTIMENT, SignalType.TWITTER_SEARCH, SignalType.NEWS]

        for signal_type, result in zip(signal_types, results):
            if isinstance(result, Exception):
                signals[signal_type.value] = SocialSignal(
                    signal_type=signal_type,
                    source="error",
                    data={"error": str(result)},
                )
            else:
                signals[signal_type.value] = result

        return signals


async def demo():
    """Demo the social signal processor."""
    processor = SocialSignalProcessor()

    print("=" * 70)
    print("Social Signal Processor Demo")
    print("=" * 70)

    # Test trending tokens
    print("\n1. Getting trending tokens from KOLs...")
    trending = await processor.get_trending_tokens(time_window="24h")
    print(f"   Source: {trending.source}")
    print(f"   Data: {json.dumps(trending.data, indent=2)[:500]}...")

    # Test token sentiment
    print("\n2. Getting sentiment for SOL...")
    sentiment = await processor.get_token_sentiment("SOL")
    print(f"   Source: {sentiment.source}")
    print(f"   Data: {json.dumps(sentiment.data, indent=2)[:500]}...")

    # Test Twitter search
    print("\n3. Searching Twitter for prediction market discussions...")
    tweets = await processor.search_twitter("prediction market crypto", limit=3)
    print(f"   Source: {tweets.source}")
    print(f"   Data: {json.dumps(tweets.data, indent=2)[:500]}...")


if __name__ == "__main__":
    asyncio.run(demo())
```

### src/strategies/__init__.py

```python
"""Trading strategy logic."""
```

### src/toolkits/__init__.py

```python
"""Custom toolkits for trading."""

from .trading_toolkit import create_trading_toolkit

__all__ = ["create_trading_toolkit"]
```

### src/toolkits/trading_toolkit.py

```python
"""Example trading toolkit for UnifAI.

This toolkit exposes trading-related actions that other agents can discover and use.
Run this to register your toolkit with the UnifAI network.
"""

import asyncio
import os
from dotenv import load_dotenv
import unifai

load_dotenv()


async def create_trading_toolkit():
    """Create and run a trading toolkit."""
    api_key = os.getenv("UNIFAI_TOOLKIT_API_KEY")
    if not api_key:
        raise ValueError("UNIFAI_TOOLKIT_API_KEY is required")

    toolkit = unifai.Toolkit(api_key=api_key)

    @toolkit.action(
        action="get_market_info",
        action_description="Get information about a prediction market",
        payload_description={
            "market_id": {
                "type": "string",
                "description": "The unique identifier of the market",
            },
        },
    )
    async def get_market_info(ctx: unifai.ActionContext, payload: dict = {}):
        """Fetch market information."""
        market_id = payload.get("market_id")
        if not market_id:
            return ctx.Error("market_id is required")

        # TODO: Implement actual market data fetching
        # This is a placeholder response
        return ctx.Result({
            "market_id": market_id,
            "title": "Example Market",
            "status": "open",
            "yes_price": 0.65,
            "no_price": 0.35,
            "volume": 10000,
        })

    @toolkit.action(
        action="analyze_sentiment",
        action_description="Analyze social sentiment for a topic related to prediction markets",
        payload_description={
            "topic": {
                "type": "string",
                "description": "The topic to analyze sentiment for",
            },
            "sources": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Social media sources to analyze (twitter, discord, telegram)",
            },
        },
    )
    async def analyze_sentiment(ctx: unifai.ActionContext, payload: dict = {}):
        """Analyze social sentiment for a topic."""
        topic = payload.get("topic")
        sources = payload.get("sources", ["twitter"])

        if not topic:
            return ctx.Error("topic is required")

        # TODO: Implement actual sentiment analysis
        return ctx.Result({
            "topic": topic,
            "sources": sources,
            "sentiment_score": 0.72,  # -1 to 1 scale
            "sentiment_label": "bullish",
            "confidence": 0.85,
            "sample_size": 1500,
        })

    @toolkit.action(
        action="execute_trade",
        action_description="Execute a trade on a prediction market",
        payload_description={
            "market_id": {
                "type": "string",
                "description": "The market to trade on",
            },
            "position": {
                "type": "string",
                "enum": ["yes", "no"],
                "description": "The position to take (yes or no)",
            },
            "amount": {
                "type": "number",
                "description": "Amount to trade in USD",
            },
        },
    )
    async def execute_trade(ctx: unifai.ActionContext, payload: dict = {}):
        """Execute a prediction market trade."""
        market_id = payload.get("market_id")
        position = payload.get("position")
        amount_raw = payload.get("amount")

        if not all([market_id, position, amount_raw is not None]):
            return ctx.Error("market_id, position, and amount are required")

        if position not in ["yes", "no"]:
            return ctx.Error("position must be 'yes' or 'no'")

        amount = float(amount_raw)
        if amount <= 0:
            return ctx.Error("amount must be positive")

        price = 0.65 if position == "yes" else 0.35
        # TODO: Implement actual trade execution
        # This is a simulated response
        return ctx.Result({
            "status": "success",
            "trade_id": f"trade_{market_id}_{position}_{amount}",
            "market_id": market_id,
            "position": position,
            "amount": amount,
            "price": price,
            "shares": amount / price,
        })

    @toolkit.action(
        action="get_portfolio",
        action_description="Get current portfolio positions and balances",
        payload_description={},
    )
    async def get_portfolio(ctx: unifai.ActionContext, payload: dict = {}):  # noqa: ARG001
        """Get portfolio information."""
        # TODO: Implement actual portfolio fetching
        return ctx.Result({
            "balance_usd": 1000.00,
            "positions": [
                {
                    "market_id": "market_123",
                    "title": "Example Market",
                    "position": "yes",
                    "shares": 100,
                    "avg_price": 0.60,
                    "current_price": 0.65,
                    "pnl": 5.00,
                },
            ],
            "total_value": 1065.00,
        })

    print("Starting trading toolkit...")
    print("Registered actions: get_market_info, analyze_sentiment, execute_trade, get_portfolio")
    await toolkit.run()


if __name__ == "__main__":
    asyncio.run(create_trading_toolkit())
```

### src/utils/__init__.py

```python
"""Shared utilities."""
```

### tests/__init__.py

```python
"""Test suite for AI Trader."""
```

### tests/test_skills.py

```python
"""Tests for Moltbot Skills.

Run with: pytest tests/test_skills.py -v
"""

import asyncio
import os
import sys
from pathlib import Path

import pytest

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv

load_dotenv()


# Skip tests if API keys not configured
UNIFAI_KEY = os.getenv("UNIFAI_AGENT_API_KEY")
GOOGLE_KEY = os.getenv("GOOGLE_API_KEY")

requires_unifai = pytest.mark.skipif(
    not UNIFAI_KEY,
    reason="UNIFAI_AGENT_API_KEY not set"
)
requires_google = pytest.mark.skipif(
    not GOOGLE_KEY,
    reason="GOOGLE_API_KEY not set"
)


class TestKalshiSkill:
    """Test Kalshi skill (no API key required)."""

    @pytest.mark.asyncio
    async def test_get_fed_markets(self):
        """Test fetching Fed markets."""
        from src.markets.kalshi import KalshiClient

        client = KalshiClient()
        try:
            markets = await client.get_fed_markets(limit=3)
            assert isinstance(markets, list)
            # Fed markets should exist
            if markets:
                assert hasattr(markets[0], "title")
                assert hasattr(markets[0], "yes_price")
                assert hasattr(markets[0], "volume")
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_get_economics_markets(self):
        """Test fetching economics markets."""
        from src.markets.kalshi import KalshiClient

        client = KalshiClient()
        try:
            markets = await client.get_economics_markets(limit=3)
            assert isinstance(markets, list)
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_get_trending_markets(self):
        """Test fetching trending markets."""
        from src.markets.kalshi import KalshiClient

        client = KalshiClient()
        try:
            markets = await client.get_trending_markets(limit=5)
            assert isinstance(markets, list)
        finally:
            await client.close()

    @pytest.mark.asyncio
    async def test_search_markets(self):
        """Test searching markets."""
        from src.markets.kalshi import KalshiClient

        client = KalshiClient()
        try:
            # Search for something that should exist
            markets = await client.search_markets("fed", limit=3)
            assert isinstance(markets, list)
        finally:
            await client.close()


@requires_unifai
@requires_google
class TestTradingAgent:
    """Test Trading Agent (requires API keys)."""

    @pytest.mark.asyncio
    async def test_simple_chat(self):
        """Test simple chat without tools."""
        from src.agents.trading_agent import TradingAgent

        agent = TradingAgent()
        try:
            agent.clear_history()
            response = await agent.chat("What is 2+2?")
            assert response
            assert "4" in response
        finally:
            await agent.close()

    @pytest.mark.asyncio
    async def test_kalshi_fed_markets(self):
        """Test Kalshi Fed markets via agent."""
        from src.agents.trading_agent import TradingAgent

        agent = TradingAgent()
        try:
            response = await agent.get_fed_prediction_markets()
            assert response
            assert "Federal Reserve" in response or "Fed" in response
        finally:
            await agent.close()

    @pytest.mark.asyncio
    async def test_tool_calling(self):
        """Test that tool calling works."""
        from src.agents.trading_agent import TradingAgent

        agent = TradingAgent()
        try:
            agent.clear_history()
            response = await agent.chat("What is the current price of Bitcoin?")
            assert response
            # Should contain price info or market data
            assert any(word in response.lower() for word in ["bitcoin", "btc", "price", "$"])
        finally:
            await agent.close()


@requires_unifai
@requires_google
class TestSocialSignals:
    """Test Social Signals (requires API keys)."""

    @pytest.mark.asyncio
    async def test_get_trending_tokens(self):
        """Test getting trending tokens."""
        from src.signals.social import SocialSignalProcessor

        processor = SocialSignalProcessor()
        signal = await processor.get_trending_tokens(time_window="24h")
        assert signal.signal_type.value == "trending"
        assert signal.source == "Elfa"

    @pytest.mark.asyncio
    async def test_get_crypto_news(self):
        """Test getting crypto news."""
        from src.signals.social import SocialSignalProcessor

        processor = SocialSignalProcessor()
        signal = await processor.get_crypto_news("Bitcoin", limit=3)
        assert signal.signal_type.value == "news"
        assert signal.source == "SerpAPI"


class TestSkillScripts:
    """Test skill CLI scripts can be imported."""

    def test_kalshi_script_importable(self):
        """Test Kalshi script can be imported."""
        script_path = Path(__file__).parent.parent / "skills/kalshi-trader/scripts"
        sys.path.insert(0, str(script_path.parent.parent.parent))
        # Just verify the imports work
        from src.markets.kalshi import KalshiClient
        assert KalshiClient is not None

    def test_trader_script_importable(self):
        """Test trader script imports work."""
        from src.agents.trading_agent import TradingAgent
        assert TradingAgent is not None

    def test_signals_script_importable(self):
        """Test signals script imports work."""
        from src.signals.social import SocialSignalProcessor
        assert SocialSignalProcessor is not None


# Quick CLI test runner
if __name__ == "__main__":
    print("=" * 60)
    print("Moltbot Skills Test Suite")
    print("=" * 60)

    async def run_quick_tests():
        """Run quick tests without pytest."""
        results = []

        # Test 1: Kalshi
        print("\n[1] Testing Kalshi Client...")
        try:
            from src.markets.kalshi import KalshiClient
            client = KalshiClient()
            markets = await client.get_fed_markets(limit=2)
            await client.close()
            results.append(("Kalshi Fed Markets", True, f"Found {len(markets)} markets"))
        except Exception as e:
            results.append(("Kalshi Fed Markets", False, str(e)))

        # Test 2: Trading Agent (if keys available)
        if UNIFAI_KEY and GOOGLE_KEY:
            print("\n[2] Testing Trading Agent...")
            try:
                from src.agents.trading_agent import TradingAgent
                agent = TradingAgent()
                agent.clear_history()
                response = await agent.chat("What is 2+2?")
                await agent.close()
                passed = "4" in response
                results.append(("Trading Agent Chat", passed, response[:50]))
            except Exception as e:
                results.append(("Trading Agent Chat", False, str(e)))
        else:
            results.append(("Trading Agent Chat", None, "Skipped (no API keys)"))

        # Print results
        print("\n" + "=" * 60)
        print("Results:")
        print("-" * 60)
        for name, passed, msg in results:
            status = "PASS" if passed else ("SKIP" if passed is None else "FAIL")
            print(f"  [{status}] {name}: {msg[:40]}...")

    asyncio.run(run_quick_tests())
```

