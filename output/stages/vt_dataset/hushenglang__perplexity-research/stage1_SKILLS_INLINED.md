---
name: perplexity-research
description: Conduct deep research using Perplexity Agent API with web search, reasoning, and multi-model analysis. Use when the user needs current information, market research, trend analysis, investment insights, or comprehensive research on any topic requiring web search and reasoning capabilities.
---

# Perplexity Research

Research assistant powered by Perplexity Agent API with web search and reasoning capabilities.

## Quick Start

The Perplexity client is available at `scripts/perplexity_client.py` in this skill folder.

**Default model**: `openai/gpt-5.2` (GPT latest)

**Key capabilities**:
- Web search for current information
- High reasoning effort for deep analysis
- Multi-model comparison
- Streaming responses
- Cost tracking

## Common Research Patterns

### 1. Deep Research Query

Use for comprehensive analysis requiring web search and reasoning:

```python
# Import from skill scripts folder
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "scripts"))
from perplexity_client import PerplexityClient

client = PerplexityClient()
result = client.research_query(
    query="Your research question here",
    model="openai/gpt-5.2",
    reasoning_effort="high",
    max_tokens=2000
)

if "error" not in result:
    print(result["answer"])
    print(f"Tokens: {result['tokens']}, Cost: ${result['cost']}")
```

### 2. Quick Web Search

Use for time-sensitive or current information:

```python
result = client.search_query(
    query="Your question about current events",
    model="openai/gpt-5.2",
    max_tokens=1000
)
```

### 3. Model Comparison

Use when output quality is critical:

```python
results = client.compare_models(
    query="Your question",
    models=["openai/gpt-5.2", "anthropic/claude-3-5-sonnet", "google/gemini-2.0-flash"],
    max_tokens=300
)

for result in results:
    if "error" not in result:
        print(f"\n{result['model']}: {result['answer']}")
```

### 4. Streaming for Long Responses

Use for better UX with lengthy analysis:

```python
client.stream_query(
    query="Your question",
    model="openai/gpt-5.2",
    use_search=True,
    max_tokens=2000
)
```

## Research Workflow

When conducting research:

1. **Initial exploration**: Use `research_query()` with web search enabled
2. **Validate findings**: Compare key insights across models with `compare_models()`
3. **Deep dive**: Use streaming for detailed analysis on specific aspects
4. **Cost-aware**: Monitor token usage and costs in results

## Model Selection

**Default: `openai/gpt-5.2`** (Latest GPT model)

Alternative models:
- `anthropic/claude-3-5-sonnet` - Strong reasoning, balanced performance
- `google/gemini-2.0-flash` - Fast, cost-effective
- `meta/llama-3.3-70b` - Open source alternative

Switch models based on:
- Quality needs (GPT-5.2 for best results)
- Speed requirements (Gemini Flash for quick answers)
- Cost constraints (compare costs in results)

## Reasoning Effort Levels

Control analysis depth with `reasoning_effort`:

- `"low"` - Quick answers, minimal reasoning
- `"medium"` - Balanced reasoning (default for most queries)
- `"high"` - Deep analysis, comprehensive research (recommended for research)

## Environment Setup

Ensure `PERPLEXITY_API_KEY` is set:

```bash
export PERPLEXITY_API_KEY='your_api_key_here'
```

Or create `.env` file in the skill's `scripts/` directory:

```
PERPLEXITY_API_KEY=your_api_key_here
```

## Error Handling

All methods return error information:

```python
result = client.research_query("Your question")

if "error" in result:
    print(f"Error: {result['error']}")
    # Handle error appropriately
else:
    # Process successful result
    print(result["answer"])
```

## Cost Optimization

- Use `max_tokens` to limit response length
- Start with lower reasoning effort, increase if needed
- Use `search_query()` instead of `research_query()` for simpler questions
- Monitor costs via `result["cost"]` field

## Integration Examples

### Investment Research

```python
client = PerplexityClient()

# Market analysis
result = client.research_query(
    query="Analyze recent developments in AI chip market and key competitors",
    reasoning_effort="high"
)

# Company deep dive
result = client.search_query(
    query="Latest earnings report for NVIDIA Q4 2025"
)

# Multi-model validation
results = client.compare_models(
    query="What are the biggest risks in the semiconductor industry?",
    models=["openai/gpt-5.2", "anthropic/claude-3-5-sonnet"]
)
```

### Trend Analysis

```python
# Current trends with web search
result = client.research_query(
    query="Emerging trends in sustainable investing and ESG adoption rates",
    reasoning_effort="high",
    max_tokens=2000
)

# Stream for real-time updates
client.stream_query(
    query="Latest developments in quantum computing commercialization",
    use_search=True
)
```

### Multi-Turn Research

```python
# Build context across multiple queries
messages = [
    {"role": "user", "content": "What is the current state of fusion energy?"},
    {"role": "assistant", "content": "...previous response..."},
    {"role": "user", "content": "Which companies are leading in this space?"}
]

result = client.conversation(
    messages=messages,
    use_search=True
)
```

## Best Practices

1. **Default to research_query()** for most research tasks - it combines web search with high reasoning
2. **Use streaming** for user-facing applications to show progress
3. **Compare models** for critical decisions or when quality is paramount
4. **Set reasonable max_tokens** - 1000 for summaries, 2000+ for deep analysis
5. **Track costs** - access via `result["cost"]` and `result["tokens"]`
6. **Handle errors gracefully** - always check for "error" key in results

## API Reference

See [reference.md](reference.md) for complete API documentation, or `scripts/perplexity_client.py` for:
- Full method signatures
- Additional parameters
- CLI usage examples
- Implementation details

## Command Line Usage

Run from the skill directory:

```bash
# Research mode
python scripts/perplexity_client.py research "Your question"

# Web search
python scripts/perplexity_client.py search "Your question"

# Streaming
python scripts/perplexity_client.py stream "Your question"

# Compare models
python scripts/perplexity_client.py compare "Your question"
```

## [Additional Markdown]

### README.md

# Perplexity Research Skill

AI agent skill for conducting deep research using Perplexity Agent API with web search, reasoning, and multi-model analysis capabilities.

## Structure

```
perplexity-research/
├── SKILL.md              # Main skill instructions for the AI agent
├── examples.md           # Practical usage examples
├── reference.md          # Complete API reference documentation
├── README.md            # This file
└── scripts/
    ├── perplexity_client.py  # Perplexity API client implementation
    └── .env.example          # Environment variable template
```

## Setup

1. **Install dependencies:**
   ```bash
   pip install perplexity python-dotenv
   ```

2. **Configure API key:**
   
   Create `.env` file in the `scripts/` directory:
   ```bash
   cd .cursor/skills/perplexity-research/scripts
   cp .env.example .env
   # Edit .env and add your actual API key
   ```
   
   Or export as environment variable:
   ```bash
   export PERPLEXITY_API_KEY='your_api_key_here'
   ```

3. **Get your API key:**
   - Sign up at [Perplexity API](https://www.perplexity.ai/api)
   - Generate an API key from your dashboard

## Quick Usage

### As CLI Tool

```bash
cd .cursor/skills/perplexity-research

# Research mode (recommended for deep analysis)
python scripts/perplexity_client.py research "What are the latest developments in AI chip manufacturing?"

# Quick web search
python scripts/perplexity_client.py search "NVIDIA latest earnings report"

# Streaming response
python scripts/perplexity_client.py stream "Explain quantum computing"

# Compare multiple models
python scripts/perplexity_client.py compare "What are the risks in semiconductor industry?"
```

### As Python Library

```python
import sys
from pathlib import Path

# Add scripts to path
skill_dir = Path(".cursor/skills/perplexity-research")
sys.path.insert(0, str(skill_dir / "scripts"))

from perplexity_client import PerplexityClient

# Initialize client
client = PerplexityClient()

# Conduct research
result = client.research_query(
    query="Analyze the competitive landscape in EV battery technology",
    model="openai/gpt-5.2",
    reasoning_effort="high",
    max_tokens=2000
)

if "error" not in result:
    print(result["answer"])
    print(f"Cost: ${result['cost']:.6f}")
```

## Key Features

- **Web Search**: Access to real-time web search for current information
- **High Reasoning**: Deep analysis with adjustable reasoning effort levels
- **Multi-Model Support**: Compare results across GPT, Claude, Gemini, and Llama models
- **Streaming**: Real-time response streaming for better UX
- **Cost Tracking**: Automatic token and cost tracking for all queries
- **Error Handling**: Robust error handling with detailed error messages

## Default Model

**GPT-5.2** (`openai/gpt-5.2`) - Latest GPT model with best overall performance for research tasks.

## Documentation

- **[SKILL.md](SKILL.md)** - Main instructions for the AI agent
- **[examples.md](examples.md)** - Practical examples for common use cases
- **[reference.md](reference.md)** - Complete API reference

## For AI Agents

This is a Cursor agent skill. When invoked by the user requesting research, current information, or analysis requiring web search, the agent will automatically use this skill to:

1. Access the Perplexity Agent API
2. Conduct web searches with reasoning
3. Compare results across multiple models when needed
4. Track costs and token usage
5. Return comprehensive, sourced research results

The skill is optimized for investment research, market analysis, technology trends, and any research requiring current information with reasoning capabilities.

### examples.md

# Perplexity Research Examples

Practical examples demonstrating common research patterns.

## Import Setup

For all examples below, use this import pattern:

```python
import sys
from pathlib import Path

# Add scripts directory to path (adjust based on your location)
skill_dir = Path(".cursor/skills/perplexity-research")
sys.path.insert(0, str(skill_dir / "scripts"))

from perplexity_client import PerplexityClient
```

Or if running from the skill directory:

```python
import sys
sys.path.insert(0, "scripts")
from perplexity_client import PerplexityClient
```

## Investment Analysis

### Comprehensive Market Research

```python
from perplexity_client import PerplexityClient

client = PerplexityClient()

# Deep market analysis with high reasoning
result = client.research_query(
    query="Analyze the competitive landscape in electric vehicle battery technology, including key players, recent breakthroughs, and market share trends",
    model="openai/gpt-5.2",
    reasoning_effort="high",
    max_tokens=2000
)

print(result["answer"])
print(f"\nAnalysis cost: ${result['cost']:.6f}")
```

### Quick Company News Check

```python
# Fast search for current information
result = client.search_query(
    query="Apple latest product announcements February 2026",
    model="openai/gpt-5.2",
    max_tokens=800
)

print(result["answer"])
```

### Multi-Model Investment Decision

```python
# Compare perspectives from different models
results = client.compare_models(
    query="Should investors be concerned about rising interest rates in 2026?",
    models=[
        "openai/gpt-5.2",
        "anthropic/claude-3-5-sonnet",
        "google/gemini-2.0-flash"
    ],
    max_tokens=400
)

for result in results:
    if "error" not in result:
        print(f"\n{'='*60}")
        print(f"Model: {result['model']}")
        print(f"Cost: ${result['cost']:.6f}")
        print(f"{'-'*60}")
        print(result['answer'])
```

## Technology Research

### Emerging Tech Analysis

```python
from perplexity_client import PerplexityClient

client = PerplexityClient()

# Streaming for real-time insights
client.stream_query(
    query="What are the most significant AI breakthroughs announced in 2026, and which companies are leading the innovation?",
    model="openai/gpt-5.2",
    use_search=True,
    max_tokens=2000
)
```

### Patent and Innovation Research

```python
# Research with location context (for region-specific results)
location = {
    "city": "San Francisco",
    "country": "United States",
    "region": "California"
}

result = client.search_query(
    query="Recent AI patents filed in Silicon Valley",
    model="openai/gpt-5.2",
    location=location,
    max_tokens=1200
)

print(result["answer"])
```

## Conversational Research

### Building Context Over Multiple Queries

```python
from perplexity_client import PerplexityClient

client = PerplexityClient()

# First query
messages = [
    {"role": "user", "content": "What is the current state of quantum computing?"}
]

result1 = client.conversation(
    messages=messages,
    model="openai/gpt-5.2",
    use_search=True,
    max_tokens=1000
)

# Add response and follow-up
messages.append({"role": "assistant", "content": result1["answer"]})
messages.append({"role": "user", "content": "Which companies are most likely to achieve quantum advantage first?"})

result2 = client.conversation(
    messages=messages,
    use_search=True
)

print(result2["answer"])
```

## Preset Configurations

### Using Pro Search Preset

```python
from perplexity_client import PerplexityClient

client = PerplexityClient()

# Use optimized preset for comprehensive search
result = client.use_preset(
    query="Comprehensive analysis of renewable energy adoption rates globally",
    preset="pro-search"
)

print(result["answer"])
print(f"Tokens: {result['tokens']}, Cost: ${result['cost']:.6f}")
```

## Error Handling Patterns

### Robust Research Function

```python
from perplexity_client import PerplexityClient

def conduct_research(query: str, retry_count: int = 2):
    """Conduct research with error handling and retries."""
    client = PerplexityClient()
    
    for attempt in range(retry_count):
        result = client.research_query(
            query=query,
            model="openai/gpt-5.2",
            reasoning_effort="high"
        )
        
        if "error" not in result:
            return {
                "success": True,
                "data": result["answer"],
                "tokens": result["tokens"],
                "cost": result["cost"]
            }
        
        print(f"Attempt {attempt + 1} failed: {result['error']}")
        
        if attempt < retry_count - 1:
            print("Retrying...")
            time.sleep(2)
    
    return {
        "success": False,
        "error": result.get("error", "Unknown error after retries")
    }

# Use it
research_result = conduct_research(
    "What are the main drivers of inflation in 2026?"
)

if research_result["success"]:
    print(research_result["data"])
else:
    print(f"Research failed: {research_result['error']}")
```

## Batch Research

### Multiple Topics Analysis

```python
from perplexity_client import PerplexityClient

client = PerplexityClient()

topics = [
    "AI regulation developments in EU 2026",
    "Cryptocurrency market trends February 2026",
    "Supply chain innovations in manufacturing"
]

results = []

for topic in topics:
    print(f"\nResearching: {topic}")
    result = client.research_query(
        query=topic,
        model="openai/gpt-5.2",
        reasoning_effort="medium",
        max_tokens=800
    )
    
    if "error" not in result:
        results.append({
            "topic": topic,
            "analysis": result["answer"],
            "cost": result["cost"]
        })
    else:
        print(f"Error: {result['error']}")

# Aggregate results
total_cost = sum(r["cost"] for r in results)
print(f"\n\nTotal research cost: ${total_cost:.6f}")

for r in results:
    print(f"\n{'='*60}")
    print(f"Topic: {r['topic']}")
    print(f"{'-'*60}")
    print(r['analysis'])
```

## Cost Optimization Example

### Smart Token Management

```python
from perplexity_client import PerplexityClient

def smart_research(query: str, max_cost: float = 0.10):
    """Research with cost limits."""
    client = PerplexityClient()
    
    # Start with smaller token limit
    result = client.research_query(
        query=query,
        model="openai/gpt-5.2",
        reasoning_effort="medium",
        max_tokens=500  # Conservative start
    )
    
    if "error" in result:
        return result
    
    # Check if we need more detail and have budget
    if result["cost"] < max_cost * 0.6:
        # We have budget for a follow-up
        follow_up = client.research_query(
            query=f"Provide more detailed analysis: {query}",
            reasoning_effort="high",
            max_tokens=1000
        )
        
        if "error" not in follow_up:
            return {
                "answer": follow_up["answer"],
                "tokens": result["tokens"] + follow_up["tokens"],
                "cost": result["cost"] + follow_up["cost"]
            }
    
    return result

# Use it with cost control
result = smart_research(
    "What are the investment implications of recent Fed policy changes?",
    max_cost=0.15
)

print(result["answer"])
print(f"\nTotal cost: ${result['cost']:.6f}")
```

## Real-World Integration

### Research Report Generator

```python
from datetime import datetime
from perplexity_client import PerplexityClient

def generate_research_report(topic: str, output_file: str):
    """Generate comprehensive research report."""
    client = PerplexityClient()
    
    print(f"Generating research report on: {topic}")
    
    # Main research
    main_result = client.research_query(
        query=f"Provide comprehensive analysis of: {topic}",
        reasoning_effort="high",
        max_tokens=2000
    )
    
    if "error" in main_result:
        print(f"Error: {main_result['error']}")
        return
    
    # Get alternative perspective
    alt_models_result = client.compare_models(
        query=f"What are the key risks and opportunities in: {topic}",
        models=["anthropic/claude-3-5-sonnet", "google/gemini-2.0-flash"],
        max_tokens=400
    )
    
    # Generate report
    report = f"""# Research Report: {topic}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Main Analysis

{main_result['answer']}

## Alternative Perspectives

"""
    
    for result in alt_models_result:
        if "error" not in result:
            report += f"\n### {result['model']}\n\n{result['answer']}\n"
    
    # Add metadata
    total_cost = main_result['cost'] + sum(
        r.get('cost', 0) for r in alt_models_result if 'error' not in r
    )
    
    report += f"\n---\n\n**Research Cost**: ${total_cost:.6f}\n"
    
    # Save report
    with open(output_file, 'w') as f:
        f.write(report)
    
    print(f"\nReport saved to: {output_file}")
    print(f"Total cost: ${total_cost:.6f}")

# Generate report
generate_research_report(
    "Impact of AI on healthcare industry 2026",
    "research_report_ai_healthcare.md"
)
```

### reference.md

# Perplexity Client API Reference

Complete reference documentation for `PerplexityClient` class.

## Class: PerplexityClient

Located at `scripts/perplexity_client.py` in this skill folder.

```python
# Import setup
import sys
from pathlib import Path

# Add scripts directory to path
skill_dir = Path(".cursor/skills/perplexity-research")
sys.path.insert(0, str(skill_dir / "scripts"))

from perplexity_client import PerplexityClient
```

### Constructor

```python
PerplexityClient(api_key: Optional[str] = None)
```

**Parameters:**
- `api_key` (optional): Perplexity API key. Defaults to `PERPLEXITY_API_KEY` environment variable.

**Example:**
```python
# Use environment variable
client = PerplexityClient()

# Or provide key explicitly
client = PerplexityClient(api_key="your_key_here")
```

---

## Methods

### simple_query()

Execute a query without tools (no web search).

```python
simple_query(
    query: str,
    model: str = "openai/gpt-5.2",
    max_tokens: int = 1000
) -> Dict
```

**Parameters:**
- `query`: The question or prompt
- `model`: Model identifier (default: "openai/gpt-5.2")
- `max_tokens`: Maximum output tokens

**Returns:**
```python
{
    "answer": str,      # Response text
    "tokens": int,      # Total tokens used
    "cost": float,      # Cost in dollars
    "model": str        # Model used
}
# Or on error:
{
    "error": str        # Error message
}
```

**Use when:**
- You don't need web search
- Working with general knowledge
- Cost optimization is priority

---

### search_query()

Execute a query with web search enabled.

```python
search_query(
    query: str,
    model: str = "openai/gpt-5.2",
    location: Optional[Dict] = None,
    max_tokens: int = 1000
) -> Dict
```

**Parameters:**
- `query`: The question or prompt
- `model`: Model identifier
- `location`: Optional location context
- `max_tokens`: Maximum output tokens

**Location format:**
```python
{
    "latitude": float,
    "longitude": float,
    "city": str,
    "region": str,
    "country": str
}
```

**Returns:** Same format as `simple_query()`

**Use when:**
- Need current information
- Researching recent events
- Time-sensitive queries

---

### stream_query()

Execute a streaming query with real-time output.

```python
stream_query(
    query: str,
    model: str = "openai/gpt-5.2",
    use_search: bool = False,
    max_tokens: int = 2000
) -> None
```

**Parameters:**
- `query`: The question or prompt
- `model`: Model identifier
- `use_search`: Enable web search tool
- `max_tokens`: Maximum output tokens

**Returns:** None (prints output to console)

**Use when:**
- Building user-facing applications
- Long responses expected
- Want to show progress

**Note:** Prints formatted output directly. Not suitable for programmatic result processing.

---

### research_query()

Execute a research query with web search and high reasoning.

```python
research_query(
    query: str,
    model: str = "openai/gpt-5.2",
    reasoning_effort: str = "high",
    max_tokens: int = 2000
) -> Dict
```

**Parameters:**
- `query`: The research question
- `model`: Model identifier
- `reasoning_effort`: "low", "medium", or "high"
- `max_tokens`: Maximum output tokens

**Returns:** Same format as `simple_query()`

**Use when:**
- Conducting comprehensive research
- Need deep analysis with reasoning
- Quality more important than speed
- Working with complex questions

**Recommended for:** Most research tasks in this project.

---

### conversation()

Execute a multi-turn conversation.

```python
conversation(
    messages: List[Dict],
    model: str = "openai/gpt-5.2",
    use_search: bool = False,
    max_tokens: int = 1000
) -> Dict
```

**Parameters:**
- `messages`: List of message dicts with 'role' and 'content'
- `model`: Model identifier
- `use_search`: Enable web search
- `max_tokens`: Maximum output tokens

**Message format:**
```python
[
    {"role": "user", "content": "First question"},
    {"role": "assistant", "content": "First response"},
    {"role": "user", "content": "Follow-up question"}
]
```

**Returns:** Same format as `simple_query()`

**Use when:**
- Building on previous context
- Multi-step research
- Iterative analysis

---

### compare_models()

Compare responses from multiple models.

```python
compare_models(
    query: str,
    models: List[str] = None,
    max_tokens: int = 300
) -> List[Dict]
```

**Parameters:**
- `query`: The question or prompt
- `models`: List of model identifiers (defaults to GPT-5.2, Claude, Gemini)
- `max_tokens`: Maximum output tokens per model

**Default models:**
```python
[
    "openai/gpt-5.2",
    "anthropic/claude-3-5-sonnet",
    "google/gemini-2.0-flash"
]
```

**Returns:**
```python
[
    {
        "model": str,
        "answer": str,
        "tokens": int,
        "cost": float
    },
    # ... one per model
]
```

**Use when:**
- Critical decisions need validation
- Comparing model strengths
- Ensuring comprehensive coverage
- Quality is paramount

---

### use_preset()

Execute a query using preset configuration.

```python
use_preset(
    query: str,
    preset: str = "pro-search"
) -> Dict
```

**Parameters:**
- `query`: The question or prompt
- `preset`: Preset identifier

**Available presets:**
- `"pro-search"` - Optimized for comprehensive web search

**Returns:** Same format as `simple_query()`

**Use when:**
- Want optimized configurations
- Presets match your use case
- Simplifying configuration

---

## Model Identifiers

### Recommended Models

**GPT Models (Default):**
- `openai/gpt-5.2` - Latest GPT, best overall performance
- `openai/gpt-4o` - High capability, balanced cost

**Anthropic Models:**
- `anthropic/claude-3-5-sonnet` - Strong reasoning
- `anthropic/claude-3-5-haiku` - Fast, economical

**Google Models:**
- `google/gemini-2.0-flash` - Fast, cost-effective
- `google/gemini-pro` - Higher capability

**Meta Models:**
- `meta/llama-3.3-70b` - Open source alternative
- `meta/llama-3.1-405b` - Largest open model

### Model Selection Guide

| Use Case | Recommended Model | Why |
|----------|------------------|-----|
| Deep research | `openai/gpt-5.2` | Best reasoning, web search integration |
| Quick answers | `google/gemini-2.0-flash` | Speed, cost efficiency |
| Balanced | `anthropic/claude-3-5-sonnet` | Quality, reliability |
| Cost-sensitive | `google/gemini-2.0-flash` | Lowest cost per token |
| Open source | `meta/llama-3.3-70b` | No vendor lock-in |

---

## Reasoning Effort Levels

Control analysis depth with `reasoning_effort` parameter:

| Level | Use Case | Speed | Quality | Cost |
|-------|----------|-------|---------|------|
| `"low"` | Quick facts, simple questions | Fast | Basic | Low |
| `"medium"` | Standard queries, balanced needs | Medium | Good | Medium |
| `"high"` | Deep analysis, research | Slow | Best | High |

**Recommendation:** Use `"high"` for research queries (it's the default in `research_query()`).

---

## Response Format

All non-streaming methods return consistent format:

**Success:**
```python
{
    "answer": "Response text...",
    "tokens": 1234,
    "cost": 0.005678,
    "model": "openai/gpt-5.2"
}
```

**Error:**
```python
{
    "error": "Error description"
}
```

**Always check for errors:**
```python
result = client.research_query("...")

if "error" in result:
    # Handle error
    print(f"Error: {result['error']}")
else:
    # Process result
    print(result["answer"])
```

---

## Cost Information

Costs are returned in USD for every query.

**Track costs:**
```python
total_cost = 0

result = client.research_query("Query 1")
if "error" not in result:
    total_cost += result["cost"]

result = client.search_query("Query 2")
if "error" not in result:
    total_cost += result["cost"]

print(f"Total cost: ${total_cost:.6f}")
```

**Token usage:**
```python
result = client.research_query("...")
print(f"Tokens used: {result['tokens']}")
print(f"Cost: ${result['cost']:.6f}")
print(f"Cost per token: ${result['cost'] / result['tokens']:.8f}")
```

---

## Environment Variables

**Required:**
- `PERPLEXITY_API_KEY` - Your Perplexity API key

**Setting up:**

**Option 1: Export in shell**
```bash
export PERPLEXITY_API_KEY='your_key_here'
```

**Option 2: .env file**

Create `.env` in the skill's `scripts/` directory:
```
PERPLEXITY_API_KEY=your_key_here
```

The client automatically loads `.env` files using `python-dotenv` if present in the script's directory.

---

## Error Handling

### Common Errors

**API Key Missing:**
```python
{"error": "API Error: Unauthorized (Status: 401)"}
```
→ Set `PERPLEXITY_API_KEY` environment variable

**Rate Limit:**
```python
{"error": "API Error: Rate limit exceeded (Status: 429)"}
```
→ Wait and retry, or implement exponential backoff

**Invalid Model:**
```python
{"error": "API Error: Model not found (Status: 404)"}
```
→ Check model identifier spelling

**Network Issues:**
```python
{"error": "Unexpected error: Connection timeout"}
```
→ Check network connection, retry

### Best Practices

1. **Always check for errors:**
```python
if "error" in result:
    # Handle appropriately
```

2. **Implement retries for transient errors:**
```python
def query_with_retry(client, query, max_retries=3):
    for attempt in range(max_retries):
        result = client.research_query(query)
        if "error" not in result:
            return result
        if "rate limit" in result["error"].lower():
            time.sleep(2 ** attempt)  # Exponential backoff
    return result
```

3. **Log costs for monitoring:**
```python
import logging

result = client.research_query("...")
if "error" not in result:
    logging.info(f"Query cost: ${result['cost']:.6f}")
```

---

## CLI Usage

The client can be used from command line. Run from the skill directory or provide full path:

```bash
# From skill directory
cd .cursor/skills/perplexity-research

# Research mode
python scripts/perplexity_client.py research "Your question"

# Web search
python scripts/perplexity_client.py search "Your question"

# Streaming
python scripts/perplexity_client.py stream "Your question"

# Compare models
python scripts/perplexity_client.py compare "Your question"

# Use preset
python scripts/perplexity_client.py preset "Your question"

# Simple query
python scripts/perplexity_client.py query "Your question"
```

---

## Dependencies

Required packages:
- `perplexity` - Perplexity SDK
- `python-dotenv` - Environment variable loading (optional)

Install:
```bash
pip install perplexity python-dotenv
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hushenglang",
  "slug": "perplexity-research",
  "displayName": "perplexity-research",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771293081764,
    "commit": "https://github.com/openclaw/skills/commit/f08029a566c63df26c2d77c8045f968fa4812b07"
  },
  "history": []
}
```

### manifest.yaml

```yaml
name: perplexity-research
version: 1.0.0
description: Conduct deep research using Perplexity Agent API with web search, reasoning, and multi-model analysis capabilities
author: hushenglang
license: MIT

# Categories this skill belongs to
category:
  - Search
  - Data & Analytics
  - Finance

# Tags for better discoverability
tags:
  - research
  - perplexity
  - web-search
  - ai-models
  - investment
  - market-analysis
  - reasoning
  - real-time-data

# Main entry point for AI agent instructions
entry_point: SKILL.md

# Required permissions
permissions:
  - network  # Required for Perplexity API calls

# Python dependencies
dependencies:
  python:
    - perplexity>=1.0.0
    - python-dotenv>=0.19.0

# Environment variables required
environment:
  - name: PERPLEXITY_API_KEY
    description: API key for Perplexity Agent API
    required: true
    secret: true

# Minimum requirements
requirements:
  python: ">=3.8"
  cursor: ">=0.40.0"

# Repository and homepage (update with your actual URLs if you have them)
repository: https://github.com/hushenglang/investment-master-agent
homepage: https://github.com/hushenglang/investment-master-agent

# Additional metadata
keywords:
  - perplexity
  - research
  - web search
  - investment analysis
  - market research
  - multi-model
  - GPT
  - Claude
  - Gemini
  - Llama

# Supported models
supported_models:
  - openai/gpt-5.2
  - openai/gpt-4o
  - anthropic/claude-3.5-sonnet
  - google/gemini-2.0-flash-thinking-exp
  - meta-llama/llama-3.3-70b-instruct

# Files to include in the package
include:
  - SKILL.md
  - README.md
  - examples.md
  - reference.md
  - scripts/perplexity_client.py
  - scripts/.env.example

# Files to exclude from the package
exclude:
  - scripts/.env
  - scripts/__pycache__/
  - "*.pyc"
  - ".DS_Store"
```

### scripts/perplexity_client.py

```python
#!/usr/bin/env python3
"""
Perplexity Agent API Client
A comprehensive Python script demonstrating Perplexity Agent API usage.

Usage:
    python perplexity_client.py search "What are the latest AI developments?"
    python perplexity_client.py stream "Explain quantum computing"
    python perplexity_client.py research "Impact of AI on healthcare"
    python perplexity_client.py compare "Explain machine learning"
"""

import os
import sys
from pathlib import Path
from typing import Optional, List, Dict
from perplexity import Perplexity, APIError

# Try to load .env file if it exists
try:
    from dotenv import load_dotenv
    # Look for .env in the script's directory
    env_path = Path(__file__).parent / '.env'
    if env_path.exists():
        load_dotenv(env_path)
except ImportError:
    # python-dotenv not installed, skip
    pass


class PerplexityClient:
    """Wrapper class for Perplexity Agent API with common use cases."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Perplexity client.
        
        Args:
            api_key: API key (defaults to PERPLEXITY_API_KEY env var)
        """
        self.client = Perplexity(api_key=api_key) if api_key else Perplexity()
    
    @staticmethod
    def _extract_usage_info(response) -> Dict:
        """
        Extract usage information from response safely.
        
        Args:
            response: API response object
            
        Returns:
            Dict with tokens and cost
        """
        tokens = 0
        cost = 0.0
        
        if hasattr(response, 'usage'):
            # Get tokens
            if hasattr(response.usage, 'total_tokens'):
                tokens = response.usage.total_tokens
            
            # Get cost - handle different response structures
            if hasattr(response.usage, 'total_cost'):
                cost = response.usage.total_cost
            elif hasattr(response.usage, 'cost'):
                if hasattr(response.usage.cost, 'total_cost'):
                    cost = response.usage.cost.total_cost
        
        return {"tokens": tokens, "cost": cost}
    
    def simple_query(
        self,
        query: str,
        model: str = "openai/gpt-5.2",
        max_tokens: int = 1000
    ) -> Dict:
        """
        Execute a simple query without tools.
        
        Args:
            query: The question or prompt
            model: Model to use
            max_tokens: Maximum output tokens
            
        Returns:
            Dict with answer, tokens, and cost
        """
        try:
            response = self.client.responses.create(
                model=model,
                input=query,
                max_output_tokens=max_tokens,
            )
            
            if response.status == "completed":
                usage_info = self._extract_usage_info(response)
                return {
                    "answer": response.output_text,
                    "tokens": usage_info["tokens"],
                    "cost": usage_info["cost"],
                    "model": response.model,
                }
            else:
                error_msg = response.error.message if response.error else "Unknown error"
                return {"error": error_msg}
                
        except APIError as e:
            return {"error": f"API Error: {e.message} (Status: {e.status_code})"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
    
    def search_query(
        self,
        query: str,
        model: str = "openai/gpt-5.2",
        location: Optional[Dict] = None,
        max_tokens: int = 1000
    ) -> Dict:
        """
        Execute a query with web search tool.
        
        Args:
            query: The question or prompt
            model: Model to use
            location: Optional location dict with latitude, longitude, city, etc.
            max_tokens: Maximum output tokens
            
        Returns:
            Dict with answer, tokens, and cost
        """
        try:
            tools = [{"type": "web_search"}]
            
            # Add location if provided
            if location:
                tools[0]["user_location"] = location
            
            response = self.client.responses.create(
                model=model,
                input=query,
                tools=tools,
                instructions=(
                    "You have access to a web_search tool. Use it for questions about "
                    "current events, news, or recent developments. Use 1 query for simple "
                    "questions. Keep queries brief: 2-5 words. NEVER ask permission to "
                    "search - just search when appropriate."
                ),
                max_output_tokens=max_tokens,
            )
            
            if response.status == "completed":
                usage_info = self._extract_usage_info(response)
                return {
                    "answer": response.output_text,
                    "tokens": usage_info["tokens"],
                    "cost": usage_info["cost"],
                    "model": response.model,
                }
            else:
                error_msg = response.error.message if response.error else "Unknown error"
                return {"error": error_msg}
                
        except APIError as e:
            return {"error": f"API Error: {e.message} (Status: {e.status_code})"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
    
    def stream_query(
        self,
        query: str,
        model: str = "openai/gpt-5.2",
        use_search: bool = False,
        max_tokens: int = 2000
    ) -> None:
        """
        Execute a streaming query and print results in real-time.
        
        Args:
            query: The question or prompt
            model: Model to use
            use_search: Whether to enable web search
            max_tokens: Maximum output tokens
        """
        try:
            kwargs = {
                "model": model,
                "input": query,
                "stream": True,
                "max_output_tokens": max_tokens,
            }
            
            if use_search:
                kwargs["tools"] = [{"type": "web_search"}]
                kwargs["instructions"] = (
                    "Use web_search for current information. Keep queries concise."
                )
            
            response = self.client.responses.create(**kwargs)
            
            print(f"\n{'='*60}")
            print(f"Streaming response from {model}:")
            print(f"{'='*60}\n")
            
            for chunk in response:
                if chunk.type == "response.output_text.delta":
                    print(chunk.delta, end="", flush=True)
                elif chunk.type == "response.completed":
                    usage_info = self._extract_usage_info(chunk.response)
                    print(f"\n\n{'='*60}")
                    print(f"✓ Completed")
                    print(f"Tokens: {usage_info['tokens']}")
                    print(f"Cost: ${usage_info['cost']:.6f}")
                    print(f"{'='*60}\n")
                elif chunk.type == "response.failed":
                    error_msg = chunk.error.message if chunk.error else "Unknown error"
                    print(f"\n\n✗ Failed: {error_msg}\n")
                    
        except APIError as e:
            print(f"\n✗ API Error: {e.message} (Status: {e.status_code})\n")
        except Exception as e:
            print(f"\n✗ Unexpected error: {str(e)}\n")
    
    def conversation(
        self,
        messages: List[Dict],
        model: str = "openai/gpt-5.2",
        use_search: bool = False,
        max_tokens: int = 1000
    ) -> Dict:
        """
        Execute a multi-turn conversation.
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            model: Model to use
            use_search: Whether to enable web search
            max_tokens: Maximum output tokens
            
        Returns:
            Dict with answer, tokens, and cost
        """
        try:
            # Convert to API format
            input_messages = [
                {"type": "message", "role": msg["role"], "content": msg["content"]}
                for msg in messages
            ]
            
            kwargs = {
                "model": model,
                "input": input_messages,
                "max_output_tokens": max_tokens,
            }
            
            if use_search:
                kwargs["tools"] = [{"type": "web_search"}]
                kwargs["instructions"] = "Use web_search when you need current information."
            
            response = self.client.responses.create(**kwargs)
            
            if response.status == "completed":
                usage_info = self._extract_usage_info(response)
                return {
                    "answer": response.output_text,
                    "tokens": usage_info["tokens"],
                    "cost": usage_info["cost"],
                    "model": response.model,
                }
            else:
                error_msg = response.error.message if response.error else "Unknown error"
                return {"error": error_msg}
                
        except APIError as e:
            return {"error": f"API Error: {e.message} (Status: {e.status_code})"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
    
    def compare_models(
        self,
        query: str,
        models: List[str] = None,
        max_tokens: int = 300
    ) -> List[Dict]:
        """
        Compare responses from different models.
        
        Args:
            query: The question or prompt
            models: List of model identifiers
            max_tokens: Maximum output tokens per model
            
        Returns:
            List of dicts with model, answer, tokens, and cost
        """
        if models is None:
            models = [
                "openai/gpt-5.2",
                "anthropic/claude-3-5-sonnet",
                "google/gemini-2.0-flash",
            ]
        
        results = []
        
        for model in models:
            print(f"Querying {model}...", end=" ", flush=True)
            
            try:
                response = self.client.responses.create(
                    model=model,
                    input=query,
                    max_output_tokens=max_tokens,
                )
                
                if response.status == "completed":
                    usage_info = self._extract_usage_info(response)
                    results.append({
                        "model": model,
                        "answer": response.output_text,
                        "tokens": usage_info["tokens"],
                        "cost": usage_info["cost"],
                    })
                    print("✓")
                else:
                    error_msg = response.error.message if response.error else "Unknown"
                    results.append({
                        "model": model,
                        "error": error_msg,
                    })
                    print(f"✗ {error_msg}")
                    
            except APIError as e:
                results.append({
                    "model": model,
                    "error": f"API Error: {e.message}",
                })
                print(f"✗ {e.message}")
            except Exception as e:
                results.append({
                    "model": model,
                    "error": str(e),
                })
                print(f"✗ {str(e)}")
        
        return results
    
    def research_query(
        self,
        query: str,
        model: str = "openai/gpt-5.2",
        reasoning_effort: str = "high",
        max_tokens: int = 2000
    ) -> Dict:
        """
        Execute a research query with web search and high reasoning effort.
        
        Args:
            query: The research question
            model: Model to use
            reasoning_effort: "low", "medium", or "high"
            max_tokens: Maximum output tokens
            
        Returns:
            Dict with answer, tokens, and cost
        """
        try:
            response = self.client.responses.create(
                model=model,
                input=query,
                tools=[{"type": "web_search"}],
                instructions="""
                You are a research assistant with access to web_search.
                
                Guidelines:
                - Use web_search to find current, reliable information
                - Cite sources when possible
                - Focus on recent developments
                - Provide balanced analysis
                - Keep search queries concise (2-5 words)
                - Use multiple searches if needed for comprehensive coverage
                """,
                reasoning={"effort": reasoning_effort},
                max_output_tokens=max_tokens,
            )
            
            if response.status == "completed":
                usage_info = self._extract_usage_info(response)
                return {
                    "answer": response.output_text,
                    "tokens": usage_info["tokens"],
                    "cost": usage_info["cost"],
                    "model": response.model,
                }
            else:
                error_msg = response.error.message if response.error else "Unknown error"
                return {"error": error_msg}
                
        except APIError as e:
            return {"error": f"API Error: {e.message} (Status: {e.status_code})"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}
    
    def use_preset(
        self,
        query: str,
        preset: str = "pro-search"
    ) -> Dict:
        """
        Execute a query using a preset configuration.
        
        Args:
            query: The question or prompt
            preset: Preset identifier (e.g., "pro-search")
            
        Returns:
            Dict with answer, tokens, and cost
        """
        try:
            response = self.client.responses.create(
                preset=preset,
                input=query,
            )
            
            if response.status == "completed":
                usage_info = self._extract_usage_info(response)
                return {
                    "answer": response.output_text,
                    "tokens": usage_info["tokens"],
                    "cost": usage_info["cost"],
                    "model": response.model,
                }
            else:
                error_msg = response.error.message if response.error else "Unknown error"
                return {"error": error_msg}
                
        except APIError as e:
            return {"error": f"API Error: {e.message} (Status: {e.status_code})"}
        except Exception as e:
            return {"error": f"Unexpected error: {str(e)}"}


def print_result(result: Dict) -> None:
    """Pretty print a result dictionary."""
    print(f"\n{'='*60}")
    
    if "error" in result:
        print(f"✗ Error: {result['error']}")
    else:
        print(f"Model: {result.get('model', 'N/A')}")
        print(f"Tokens: {result.get('tokens', 0)}")
        print(f"Cost: ${result.get('cost', 0):.6f}")
        print(f"\n{'-'*60}")
        print(f"\n{result['answer']}")
    
    print(f"\n{'='*60}\n")


def main():
    """CLI interface for the Perplexity client."""
    
    # Check for API key
    if not os.getenv("PERPLEXITY_API_KEY"):
        print("Error: PERPLEXITY_API_KEY environment variable not set")
        print("\nSet it with:")
        print("  export PERPLEXITY_API_KEY='your_api_key'")
        sys.exit(1)
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python perplexity_client.py <command> <query>")
        print("\nCommands:")
        print("  query     - Simple query without tools")
        print("  search    - Query with web search")
        print("  stream    - Streaming query")
        print("  research  - Research with high reasoning")
        print("  compare   - Compare multiple models")
        print("  preset    - Use preset configuration")
        print("\nExamples:")
        print("  python perplexity_client.py search 'What are the latest AI developments?'")
        print("  python perplexity_client.py stream 'Explain quantum computing'")
        print("  python perplexity_client.py research 'Impact of AI on healthcare'")
        print("  python perplexity_client.py compare 'Explain machine learning'")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    query = sys.argv[2] if len(sys.argv) > 2 else ""
    
    if not query and command != "interactive":
        print(f"Error: Query required for command '{command}'")
        sys.exit(1)
    
    # Initialize client
    client = PerplexityClient()
    
    # Execute command
    if command == "query":
        result = client.simple_query(query)
        print_result(result)
    
    elif command == "search":
        result = client.search_query(query)
        print_result(result)
    
    elif command == "stream":
        client.stream_query(query, use_search=True)
    
    elif command == "research":
        result = client.research_query(query)
        print_result(result)
    
    elif command == "compare":
        results = client.compare_models(query)
        for result in results:
            if "error" in result:
                print(f"\n{result['model']}: ✗ {result['error']}")
            else:
                print(f"\n{'='*60}")
                print(f"Model: {result['model']}")
                print(f"Tokens: {result['tokens']} | Cost: ${result['cost']:.6f}")
                print(f"{'-'*60}")
                print(result['answer'])
                print(f"{'='*60}")
    
    elif command == "preset":
        result = client.use_preset(query)
        print_result(result)
    
    else:
        print(f"Unknown command: {command}")
        print("Use 'query', 'search', 'stream', 'research', 'compare', or 'preset'")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

