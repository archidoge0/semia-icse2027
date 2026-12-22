---
name: openclaw-claude-batch
description: "Claude Batch API for processing large volumes of requests asynchronously with 50% cost savings. Use for bulk content generation, data analysis, content moderation, batch evaluations, or large-scale testing where immediate responses are not required."
metadata:
  openclaw:
    emoji: "🔄"
    requires:
      env: ["ANTHROPIC_API_KEY"]
      python: ">=3.8"
    credentials:
      - name: ANTHROPIC_API_KEY
        description: "Anthropic API key for Claude Batch API access (sk-ant-...)"
        isRequired: true
---

# Claude Batch API Skill

Process large volumes of Claude API requests asynchronously with 50% cost savings.

## Quick Start

### 1. Prepare Requests (JSONL Format)

Create a request file where each line is a complete request:

```python
import json

requests = [
    {
        "custom_id": "task-1",
        "params": {
            "model": "claude-opus-4-6",
            "max_tokens": 1024,
            "messages": [
                {"role": "user", "content": "Summarize this: ..."}
            ]
        }
    },
    {
        "custom_id": "task-2",
        "params": {
            "model": "claude-opus-4-6",
            "max_tokens": 1024,
            "messages": [
                {"role": "user", "content": "Analyze this: ..."}
            ]
        }
    }
]

with open("batch_requests.jsonl", "w") as f:
    for req in requests:
        f.write(json.dumps(req) + "\n")
```

### 2. Submit Batch

```python
import anthropic

client = anthropic.Anthropic(api_key="your-api-key")

# Read requests from file
with open("batch_requests.jsonl") as f:
    requests = [json.loads(line) for line in f]

# Create batch
batch = client.messages.batches.create(requests=requests)
print(f"Batch created: {batch.id}")
print(f"Status: {batch.processing_status}")
```

### 3. Monitor & Retrieve Results

```python
import time

# Poll for completion
while True:
    batch = client.messages.batches.retrieve(batch.id)
    print(f"Status: {batch.processing_status}")
    if batch.processing_status == "ended":
        break
    time.sleep(60)

# Stream results (memory-efficient)
for result in client.messages.batches.results(batch.id):
    if result.result.type == "succeeded":
        print(f"{result.custom_id}: SUCCESS")
        print(result.result.message.content[0].text)
    elif result.result.type == "errored":
        print(f"{result.custom_id}: ERROR")
        print(result.result.error)
```

## Key Concepts

### Batch Limits
- Max 100,000 requests per batch OR 256 MB
- Processing: typically < 1 hour, max 24 hours
- Results available for 29 days after creation
- Order of results not guaranteed (use `custom_id` for matching)

### Cost Savings
- **50% discount** on all token usage
- Input tokens, output tokens, and cache usage all discounted
- Cache hits work on best-effort basis (30-98% typical)

### Supported Features
✅ Vision, tool use, system messages, multi-turn conversations, prompt caching, all beta features
❌ Streaming (results polled instead)

### Models
All active Claude models supported (Opus 4.6, Sonnet 4.6, Haiku 4.5, etc.)

## Use Cases

| Use Case | Why Batch API |
|----------|----------------|
| **Bulk content generation** | 1000s of product descriptions, summaries |
| **Large-scale evaluations** | Testing 1000s of test cases |
| **Content moderation** | Analyzing user-generated content at scale |
| **Data analysis** | Generating insights for large datasets |
| **Bulk transformations** | Converting, reformatting, or enhancing data |

## Workflow

1. **Prepare** - Build request list with unique `custom_id` for each
2. **Submit** - Create batch via API
3. **Monitor** - Poll status periodically (check every 60-120 seconds)
4. **Process** - Stream results efficiently from `results_url`
5. **Handle Failures** - Retry errored requests or proceed based on success rate

## API Reference

For complete API documentation, request counts, error handling, and advanced features (prompt caching, cancellation), see `references/api-overview.md`.

For optimization strategies, troubleshooting, and production patterns, see `references/best-practices.md`.

## Scripts

Ready-to-use Python scripts for common operations:

- **scripts/batch_runner.py** - Submit, monitor, cancel, and retrieve batch results
- **scripts/batch_monitor.py** - Real-time batch progress monitoring with adaptive polling
- **scripts/build_batch.py** - Build batch requests from CSV, JSON, text, or Python scripts

## Pricing Example

Submitting 100,000 requests at ~1,000 tokens each:
- Standard API: $0.003 per request = $300
- Batch API: $0.0015 per request = $150 ✅ (50% savings)

Plus 1-hour cache: Additional 25% savings on cached content.

## [Additional Markdown]

### README.md

# Claude Batch API Skill 🥧

A comprehensive OpenClaw skill for Claude's Batch API — process large volumes of requests asynchronously with **50% cost savings**.

## Features

✅ **Cost Optimization** - 50% discount on all token usage  
✅ **High Throughput** - Handle up to 100,000 requests per batch  
✅ **Fast Processing** - Most batches complete in < 1 hour  
✅ **Full Feature Support** - Vision, tool use, caching, system prompts, multi-turn conversations  
✅ **Flexible Input** - Build requests from CSV, JSON, text, or Python  
✅ **Real-Time Monitoring** - Watch batch progress with automatic polling  
✅ **Result Streaming** - Process results efficiently without loading entire files into memory  

## Use Cases

| Use Case | Benefit |
|----------|---------|
| **Bulk Content Generation** | Summarize 1000s of documents, generate product descriptions |
| **Large-Scale Evaluations** | Test with thousands of test cases efficiently |
| **Content Moderation** | Analyze user-generated content at scale |
| **Data Analysis** | Generate insights for large datasets |
| **Batch Transformations** | Convert, reformat, or enhance data in bulk |

## Requirements

**ANTHROPIC_API_KEY** (Required)
- Your Anthropic API key for Claude Batch API access
- Format: `sk-ant-...`
- Set before using: `export ANTHROPIC_API_KEY="sk-ant-..."`
- Or pass directly to scripts: `anthropic.Anthropic(api_key="sk-ant-...")`

Python 3.8+ with `anthropic >= 0.20.0`

## Quick Start

### 1. Set Up Credentials

```bash
export ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

### 2. Submit a Batch

```bash
# Build requests from CSV
python scripts/build_batch.py csv data.csv --output requests.jsonl

# Submit the batch
python scripts/batch_runner.py submit requests.jsonl
# Output: Batch ID (msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d)
```

### 2. Monitor Progress

```bash
# Watch real-time progress
python scripts/batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d

# Or check once
python scripts/batch_runner.py status msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d
```

### 3. Retrieve Results

```bash
# Stream results when complete
python scripts/batch_runner.py results msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d -o results.jsonl
```

## Installation

### Option 1: OpenClaw Skill (Recommended)

Install from clayhub:

```bash
# Install the skill
openclaw skills install clayhub/openclaw-claude-batch

# Verify ANTHROPIC_API_KEY is set
echo $ANTHROPIC_API_KEY
```

### Option 2: Manual Installation

Clone from GitHub:

```bash
git clone https://github.com/kai-tw/openclaw-claude-batch.git
cd openclaw-claude-batch

# Install dependencies
pip install -r requirements.txt

# Set API key
export ANTHROPIC_API_KEY="sk-ant-your-key-here"

# Use the scripts
python scripts/batch_runner.py submit requests.jsonl
```

### Option 3: Copy to OpenClaw Workspace

```bash
cp -r openclaw-claude-batch ~/.openclaw/workspace/skills/claude-batch
```

## Scripts

### batch_runner.py

Main CLI for all batch operations.

```bash
# Submit a batch
python scripts/batch_runner.py submit requests.jsonl

# Check status
python scripts/batch_runner.py status msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d

# List all batches
python scripts/batch_runner.py list --limit 50

# Cancel a batch
python scripts/batch_runner.py cancel msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d

# Stream results
python scripts/batch_runner.py results msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d -o results.jsonl
```

### batch_monitor.py

Real-time batch monitoring with adaptive polling.

```bash
# Monitor with default 60s interval
python scripts/batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d

# Custom interval
python scripts/batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d --interval 30

# Log to file
python scripts/batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d -o monitor.jsonl
```

### build_batch.py

Build batch request files from various data sources.

```bash
# From CSV
python scripts/build_batch.py csv data.csv --output requests.jsonl
python scripts/build_batch.py csv data.csv --prompt-column content

# From text (line by line)
python scripts/build_batch.py text documents.txt

# From text (paragraph by paragraph)
python scripts/build_batch.py text documents.txt --split-by paragraph

# From JSON
python scripts/build_batch.py json items.json
python scripts/build_batch.py json items.json --prompt-field description

# From custom Python script
python scripts/build_batch.py custom my_builder.py
```

## Documentation

- **[SKILL.md](SKILL.md)** - Overview, key concepts, pricing, use cases
- **[references/api-overview.md](references/api-overview.md)** - Complete API reference
- **[references/best-practices.md](references/best-practices.md)** - Production patterns, optimization strategies, troubleshooting

## Pricing

All usage is charged at **50% of standard prices**:

| Model | Batch Input | Batch Output |
|-------|------------|----------|
| Claude Opus 4.6 | $2.50 / MTok | $12.50 / MTok |
| Claude Sonnet 4.6 | $1.50 / MTok | $7.50 / MTok |
| Claude Haiku 4.5 | $0.50 / MTok | $2.50 / MTok |

**Plus 25% additional discount** when combined with prompt caching.

### Cost Comparison Example

Summarizing 10,000 documents (2,000 tokens input, 500 tokens output):

```
Standard API:  $135.00
Batch API:     $67.50  ✅ (50% savings)
+ Caching:     $51.75  ✅ (62% total savings)
```

## Examples

### Example 1: Bulk Content Summarization

```python
import json

# 1. Build requests
requests = []
documents = ["doc1.txt", "doc2.txt", ...]

for doc in documents:
    with open(doc) as f:
        content = f.read()
    
    requests.append({
        "custom_id": f"summary-{doc}",
        "params": {
            "model": "claude-opus-4-6",
            "max_tokens": 500,
            "messages": [{
                "role": "user",
                "content": f"Summarize this document:\n\n{content}"
            }]
        }
    })

# Save to JSONL
with open("batch_requests.jsonl", "w") as f:
    for req in requests:
        f.write(json.dumps(req) + "\n")

# 2. Submit batch
# python batch_runner.py submit batch_requests.jsonl

# 3. Monitor
# python batch_monitor.py msgbatch_...

# 4. Process results
# python batch_runner.py results msgbatch_... -o summaries.jsonl
```

### Example 2: Data Analysis at Scale

```python
# Build batch for analyzing product reviews
requests = []
reviews = [...]  # Load your reviews

for review in reviews:
    requests.append({
        "custom_id": f"review-{review['id']}",
        "params": {
            "model": "claude-opus-4-6",
            "max_tokens": 200,
            "system": "You are a product review analyst. Extract: sentiment, key topics, actionable feedback.",
            "messages": [{
                "role": "user",
                "content": f"Analyze this review:\n\n{review['text']}"
            }]
        }
    })
```

### Example 3: Custom Request Builder

Create `my_builder.py`:

```python
def build_requests():
    """Custom logic to build batch requests"""
    import csv
    
    requests = []
    with open("products.csv") as f:
        for row in csv.DictReader(f):
            requests.append({
                "custom_id": f"product-{row['id']}",
                "params": {
                    "model": "claude-opus-4-6",
                    "max_tokens": 300,
                    "messages": [{
                        "role": "user",
                        "content": f"Create a marketing description for: {row['name']} - {row['features']}"
                    }]
                }
            })
    
    return requests
```

Then build with:

```bash
python scripts/build_batch.py custom my_builder.py
```

## Requirements

- Python 3.8+
- anthropic >= 0.20.0
- OpenClaw (optional, for skill integration)

## API Key Setup

The `ANTHROPIC_API_KEY` environment variable must be set before using any scripts. You can:

1. **Set globally** (recommended):
   ```bash
   export ANTHROPIC_API_KEY="sk-ant-..."
   ```

2. **Pass in code**:
   ```python
   import anthropic
   client = anthropic.Anthropic(api_key="sk-ant-...")
   ```

3. **Create `.env` file** (for local testing):
   ```bash
   echo "ANTHROPIC_API_KEY=sk-ant-..." > .env
   export $(cat .env | xargs)
   ```

## Batch Limits

- **Max size**: 100,000 requests OR 256 MB
- **Processing**: Typically < 1 hour, max 24 hours
- **Result availability**: 29 days after creation
- **Order**: Results returned in any order (use `custom_id` for matching)

## Common Patterns

### Retry Failed Requests

```python
import anthropic

client = anthropic.Anthropic()

# Collect failed requests
failed = []
for result in client.messages.batches.results(batch_id):
    if result.result.type == "errored":
        error_type = result.result.error.type
        if error_type in ["rate_limit_error", "api_error"]:
            # Retry transient errors
            failed.append(original_requests[result.custom_id])

# Resubmit
if failed:
    retry_batch = client.messages.batches.create(requests=failed)
    print(f"Retrying {len(failed)} requests: {retry_batch.id}")
```

### Monitor Multiple Batches

```bash
for batch_id in msgbatch_1 msgbatch_2 msgbatch_3; do
    python scripts/batch_monitor.py $batch_id &
done
wait
```

### Export Results to Database

```python
import json
import sqlite3

conn = sqlite3.connect("results.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS batch_results (
    custom_id TEXT PRIMARY KEY,
    status TEXT,
    response TEXT,
    error TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

for result in client.messages.batches.results(batch_id):
    if result.result.type == "succeeded":
        cursor.execute(
            "INSERT INTO batch_results VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)",
            (result.custom_id, "success", 
             result.result.message.content[0].text, None)
        )
    else:
        cursor.execute(
            "INSERT INTO batch_results VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)",
            (result.custom_id, "error", None, str(result.result.error))
        )

conn.commit()
```

## Troubleshooting

**Batch not found?**
- Check the batch ID is correct
- Batches are scoped to workspace/API key
- Check 24-hour expiration

**High error rate?**
- Validate request format with Messages API first
- Check for invalid `custom_id` (must be unique)
- Ensure `max_tokens` < model limits

**Results empty?**
- Batch must have `processing_status == "ended"`
- Use `batch_monitor.py` to wait for completion
- Results available for 29 days after creation

**Results out of order?**
- This is normal and expected
- Always use `custom_id` to match results to requests
- Never rely on ordering

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Make your changes
4. Run tests if applicable
5. Submit a pull request

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Support

- 📖 [Claude Documentation](https://claude.ai/docs/en/build-with-claude/batch-processing)
- 🐙 [GitHub Issues](https://github.com/kai-wu/claude-batch-api-skill/issues)
- 💬 [OpenClaw Discord](https://discord.com/invite/clawd)

## Changelog

### v1.0.0 (2026-02-25)
- Initial release
- `batch_runner.py` - Submit, monitor, and retrieve results
- `batch_monitor.py` - Real-time progress monitoring
- `build_batch.py` - Build requests from CSV, JSON, text, and Python
- Complete API reference and best practices documentation

---

Built with ❤️ for the OpenClaw community. 🥧

### examples/README.md

# Claude Batch API Examples

Complete working examples demonstrating how to use the Batch API for real-world tasks.

## Prerequisites

```bash
# Install dependencies
pip install -r ../requirements.txt

# Set API key
export ANTHROPIC_API_KEY="sk-ant-..."
```

## Example 1: Document Summarization

Summarize multiple documents in bulk.

```bash
# Build requests from sample documents
python example_1_summarization.py build
# Creates: batch_requests_summary.jsonl

# Submit batch
python ../scripts/batch_runner.py submit batch_requests_summary.jsonl
# Returns: Batch ID (msgbatch_...)

# Monitor progress
python ../scripts/batch_monitor.py msgbatch_...

# Get results when complete
python ../scripts/batch_runner.py results msgbatch_... -o summaries.jsonl
```

**What it does:**
- Reads 5 sample documents
- Creates a summarization request for each
- Submits as a batch
- Shows how to handle results

**Cost savings:**
- 5 documents × ~500 tokens output = 2,500 tokens
- Standard API: $0.04 | Batch API: $0.02 (50% savings)

## Example 2: Marketing Copy Generation

Generate marketing descriptions for products from CSV data.

```bash
# Build batch from sample products
python example_2_marketing.py build
# Creates: batch_requests_marketing.jsonl

# Submit batch
python ../scripts/batch_runner.py submit batch_requests_marketing.jsonl

# Monitor
python ../scripts/batch_monitor.py msgbatch_...

# Process results
python example_2_marketing.py results msgbatch_... marketing_results.json
```

**What it does:**
- Reads product data from CSV
- Generates marketing copy for 10 products
- Processes and saves results to JSON
- Shows CSV → batch workflow

**Cost savings:**
- 10 products × ~300 tokens output = 3,000 tokens
- Standard API: $0.045 | Batch API: $0.0225 (50% savings)

## Step-by-Step Workflow

### Step 1: Build Requests

Choose one:

```bash
# From text file
python ../scripts/build_batch.py text sample_documents.txt

# From CSV
python ../scripts/build_batch.py csv sample_products.csv

# Custom Python script
python ../scripts/build_batch.py custom my_builder.py

# Or write your own
python example_1_summarization.py build
```

### Step 2: Submit Batch

```bash
python ../scripts/batch_runner.py submit batch_requests.jsonl
# Output: Batch ID msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d
```

### Step 3: Monitor Progress

```bash
# Real-time monitoring
python ../scripts/batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d

# Or check status once
python ../scripts/batch_runner.py status msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d
```

### Step 4: Retrieve Results

When batch is complete:

```bash
# Stream results
python ../scripts/batch_runner.py results msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d

# Save to file
python ../scripts/batch_runner.py results msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d -o results.jsonl
```

### Step 5: Process Results

```python
import json

with open("results.jsonl") as f:
    for line in f:
        result = json.loads(line)
        if result.get("status") == "succeeded":
            print(f"{result['custom_id']}: {result['response']}")
        else:
            print(f"{result['custom_id']}: ERROR")
```

## Sample Files

- **sample_documents.txt** - 5 tech-related documents for summarization
- **sample_products.csv** - 10 products for marketing copy generation

## Creating Your Own Examples

### Example Template

```python
#!/usr/bin/env python3
"""
Your Example: Description

Usage:
    python your_example.py build
    python your_example.py submit
"""

import json

def build_batch():
    """Build your custom batch"""
    requests = []
    
    # Load your data
    # Create requests
    # Save to JSONL
    
    with open("batch_requests_custom.jsonl", "w") as f:
        for req in requests:
            f.write(json.dumps(req) + "\n")
    
    print(f"Created {len(requests)} requests")

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    command = sys.argv[1]
    if command == "build":
        build_batch()

if __name__ == "__main__":
    main()
```

## Common Patterns

### Pattern 1: Load from CSV

```python
import csv

requests = []
with open("data.csv") as f:
    for row in csv.DictReader(f):
        requests.append({
            "custom_id": f"row-{row['id']}",
            "params": {
                "model": "claude-opus-4-6",
                "max_tokens": 1024,
                "messages": [{
                    "role": "user",
                    "content": f"Process: {row['content']}"
                }]
            }
        })
```

### Pattern 2: Load from Database

```python
import sqlite3

requests = []
conn = sqlite3.connect("data.db")
cursor = conn.cursor()

for row in cursor.execute("SELECT id, content FROM items"):
    requests.append({
        "custom_id": f"db-{row[0]}",
        "params": {
            "model": "claude-opus-4-6",
            "max_tokens": 1024,
            "messages": [{
                "role": "user",
                "content": row[1]
            }]
        }
    })
```

### Pattern 3: Process Results to Database

```python
import sqlite3
import anthropic

client = anthropic.Anthropic()
conn = sqlite3.connect("results.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS batch_results (
    custom_id TEXT,
    response TEXT,
    status TEXT
)
""")

for result in client.messages.batches.results(batch_id):
    if result.result.type == "succeeded":
        cursor.execute(
            "INSERT INTO batch_results VALUES (?, ?, ?)",
            (result.custom_id,
             result.result.message.content[0].text,
             "success")
        )

conn.commit()
```

### Pattern 4: Export to CSV

```python
import csv
import json
import anthropic

client = anthropic.Anthropic()

with open("results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["custom_id", "response", "tokens"])
    
    for result in client.messages.batches.results(batch_id):
        if result.result.type == "succeeded":
            writer.writerow([
                result.custom_id,
                result.result.message.content[0].text,
                result.result.message.usage.output_tokens
            ])
```

## Tips & Tricks

### Batch Size Strategy

- **Small batches (< 1,000)**: Fast feedback, easier debugging
- **Medium batches (1-10,000)**: Good balance
- **Large batches (> 50,000)**: Maximum cost savings

**Recommendation:** Start with 100-1,000 requests to test, then scale up.

### Cost Optimization

```python
# Use Haiku for simple tasks (cheaper)
# Use Opus for complex reasoning

# Simple summarization
"model": "claude-haiku-4-5",  # $0.50 / MTok input

# Complex analysis
"model": "claude-opus-4-6",   # $2.50 / MTok input
```

### Error Handling

```python
for result in client.messages.batches.results(batch_id):
    if result.result.type == "errored":
        error_type = result.result.error.type
        
        if error_type == "invalid_request_error":
            # Fix request format
            print(f"Fix request: {result.custom_id}")
        elif error_type in ["rate_limit_error", "api_error"]:
            # Safe to retry
            print(f"Retry: {result.custom_id}")
```

### Monitoring Multiple Batches

```bash
# Submit multiple batches
BATCH_1=$(python ../scripts/batch_runner.py submit requests_1.jsonl | grep "ID:")
BATCH_2=$(python ../scripts/batch_runner.py submit requests_2.jsonl | grep "ID:")

# Monitor in parallel
python ../scripts/batch_monitor.py $BATCH_1 &
python ../scripts/batch_monitor.py $BATCH_2 &
wait
```

## Performance Metrics

### Example 1: Document Summarization
- Documents: 5
- Avg input: 200 tokens
- Avg output: 100 tokens
- Processing time: ~5-10 minutes
- Cost: ~$0.002 (50% savings vs standard)

### Example 2: Marketing Copy
- Products: 10
- Avg input: 150 tokens
- Avg output: 300 tokens
- Processing time: ~10-15 minutes
- Cost: ~$0.0045 (50% savings vs standard)

## Troubleshooting

**Batch not processing?**
- Check API key is correct
- Verify request format (test with Messages API first)
- Check custom_id values are unique

**Results empty?**
- Batch must be in "ended" status
- Results available for 29 days only
- Use `batch_runner.py status` to verify completion

**High error rate?**
- Validate requests with Messages API first
- Check model names (use "claude-opus-4-6" format)
- Verify max_tokens is appropriate

## Next Steps

1. Try Example 1 or 2
2. Adapt the pattern to your data
3. Test with small batch first (< 100 requests)
4. Monitor the batch
5. Process results
6. Scale up to larger batches

Good luck! 🚀

### references/api-overview.md

# Claude Batch API Reference

Complete API documentation for the Message Batches API.

## Batch Request Structure

Each request in a batch follows this structure:

```json
{
  "custom_id": "unique-identifier-string",
  "params": {
    "model": "claude-opus-4-6",
    "max_tokens": 1024,
    "system": "You are...",
    "messages": [
      {"role": "user", "content": "..."}
    ]
  }
}
```

### Required Fields

- **custom_id** (string): Unique identifier for this request within the batch. Used to match results.
- **params** (object): Standard Messages API parameters
  - **model** (string): Model to use
  - **max_tokens** (integer): Max output tokens
  - **messages** (array): Message history

### Optional Fields in params

- **system** (string/array): System prompt(s)
- **temperature** (float): 0.0 to 1.0, defaults to 1.0
- **top_p** (float): 0.0 to 1.0
- **top_k** (integer): Top-k sampling
- **stop_sequences** (array): Stop generation at these sequences
- **tools** (array): Tool definitions for tool use
- **tool_choice** (object): Force tool use with {"type": "tool", "name": "..."}
- **betas** (array): Beta features

## API Endpoints

### Create Batch

**POST** `/messages/batches`

```bash
curl https://api.anthropic.com/v1/messages/batches \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "requests": [...]
  }'
```

**Response:**

```json
{
  "id": "msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d",
  "type": "message_batch",
  "processing_status": "in_progress",
  "request_counts": {
    "processing": 2,
    "succeeded": 0,
    "errored": 0,
    "canceled": 0,
    "expired": 0
  },
  "ended_at": null,
  "created_at": "2024-09-24T18:37:24.100435Z",
  "expires_at": "2024-09-25T18:37:24.100435Z",
  "cancel_initiated_at": null,
  "results_url": null
}
```

### Retrieve Batch Status

**GET** `/messages/batches/{batch_id}`

Returns current batch status and request counts. Use this to poll for completion.

```bash
curl https://api.anthropic.com/v1/messages/batches/msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01"
```

### List Batches

**GET** `/messages/batches?limit=20`

Lists all batches in the workspace with pagination support.

### Get Results

**GET** `/messages/batches/{batch_id}/results`

Returns JSONL stream of results. Each line is a result object.

```bash
curl https://api.anthropic.com/v1/messages/batches/msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d/results \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01"
```

### Cancel Batch

**POST** `/messages/batches/{batch_id}/cancel`

Cancels a batch. Requests already processing may still complete.

## Result Types

Each result in the JSONL stream contains:

```json
{
  "custom_id": "task-1",
  "result": {
    "type": "succeeded|errored|expired|canceled",
    "message": {...},
    "error": {...}
  }
}
```

### Succeeded Result

```json
{
  "custom_id": "task-1",
  "result": {
    "type": "succeeded",
    "message": {
      "id": "msg_...",
      "type": "message",
      "role": "assistant",
      "model": "claude-opus-4-6",
      "content": [
        {"type": "text", "text": "..."}
      ],
      "stop_reason": "end_turn",
      "stop_sequence": null,
      "usage": {
        "input_tokens": 10,
        "output_tokens": 34
      }
    }
  }
}
```

### Errored Result

```json
{
  "custom_id": "task-2",
  "result": {
    "type": "errored",
    "error": {
      "type": "invalid_request_error",
      "message": "..."
    }
  }
}
```

**Error types:**
- `invalid_request_error` - Request format is invalid (fix before retry)
- `authentication_error` - API key issue (fix auth before retry)
- `rate_limit_error` - Rate limit exceeded (can retry later)
- `api_error` - Server error (safe to retry)

### Expired Result

Request didn't process within 24 hours. No charge for expired requests.

### Canceled Result

Request was canceled. No charge for canceled requests.

## Request Counts

The batch object includes `request_counts`:

```json
{
  "request_counts": {
    "processing": 50,
    "succeeded": 100,
    "errored": 5,
    "canceled": 0,
    "expired": 0
  }
}
```

These add up to total requests submitted.

## Batch Status Lifecycle

```
created → in_progress → canceling → ended
             ↓
          ended (when all requests complete)
```

## Prompt Caching in Batches

Add `cache_control` to system or message content:

```json
{
  "custom_id": "task-1",
  "params": {
    "model": "claude-opus-4-6",
    "max_tokens": 1024,
    "system": [
      {
        "type": "text",
        "text": "You are analyzing documents..."
      },
      {
        "type": "text",
        "text": "<entire document content here>",
        "cache_control": {"type": "ephemeral"}
      }
    ],
    "messages": [...]
  }
}
```

**Cache hit rates:** 30-98% typical (best-effort basis in batches)

## Rate Limits

The Batch API has separate rate limits from the Messages API:

- HTTP requests to batch endpoints: Standard account limits apply
- Requests within batches: Per-account processing queue limits
- Processing may slow based on demand and your volume

## Pricing

| Model | Batch Input | Batch Output |
|-------|------------|----------|
| Claude Opus 4.6 | $2.50 / MTok | $12.50 / MTok |
| Claude Sonnet 4.6 | $1.50 / MTok | $7.50 / MTok |
| Claude Haiku 4.5 | $0.50 / MTok | $2.50 / MTok |

**50% discount vs. standard prices**

Prompt caching discount stacks with batch discount:
- With 1-hour cache: Additional 25% off cached tokens

## Limits & Constraints

- **Max batch size:** 100,000 requests OR 256 MB
- **Processing time:** Typically < 1 hour, max 24 hours
- **Result availability:** 29 days after creation
- **Concurrent processing:** Requests may be processed in any order
- **Result order:** Not guaranteed to match input order

## Unique custom_id Requirement

Each request must have a unique `custom_id` within the batch. Duplicates will cause validation errors.

## Data Retention

- Batches isolated per workspace
- Results available for 29 days after creation
- Standard retention policy applies to data

## Special Considerations

### Vision Support

Include images in messages:

```json
{
  "role": "user",
  "content": [
    {"type": "text", "text": "Analyze this:"},
    {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": "..."}}
  ]
}
```

### Tool Use Support

Define tools in params:

```json
{
  "tools": [
    {
      "name": "calculator",
      "description": "...",
      "input_schema": {...}
    }
  ]
}
```

### Multi-turn Conversations

Include full message history:

```json
{
  "messages": [
    {"role": "user", "content": "..."},
    {"role": "assistant", "content": "..."},
    {"role": "user", "content": "..."}
  ]
}
```

### references/best-practices.md

# Claude Batch API Best Practices

Production-ready patterns and optimization strategies.

## Request Design

### Meaningful custom_id Values

Use descriptive IDs for easy debugging:

```python
# ❌ Bad
custom_id = "1", "2", "3"

# ✅ Good
custom_id = "user-123-summary", "doc-456-analysis", "batch-789-qa"
custom_id = f"invoice-{invoice_id}-extraction"
```

Benefits: Easier to track which requests succeeded/failed in results.

### Dry-run with Messages API

Always test your request shape first:

```python
# Test single request before batching
response = client.messages.create(
    model="claude-opus-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Test content"}]
)
# Verify response structure...

# Then batch identical requests
```

This catches validation errors early before submitting large batches.

## Batch Sizing Strategy

### Optimal Batch Size

- **Small batches (< 1,000 requests):** Fast processing, easier debugging
- **Medium batches (1,000 - 10,000):** Balance speed and efficiency
- **Large batches (> 50,000):** Maximize cost savings, but harder to debug

**Recommendation:** Start with 1,000-5,000 request batches until confident.

### Breaking Up Large Workloads

```python
# For 100,000 requests, split into 10 batches of 10,000
total_requests = 100000
batch_size = 10000

for i in range(0, total_requests, batch_size):
    batch_requests = all_requests[i:i+batch_size]
    batch = client.messages.batches.create(requests=batch_requests)
    batch_ids.append(batch.id)

# Monitor all batches in parallel
for batch_id in batch_ids:
    monitor_batch(batch_id)
```

Benefits: Parallel processing, easier failure isolation, simpler recovery.

## Cost Optimization

### Maximum Savings Strategy

1. **Use Batch API** (50% discount)
2. **Add prompt caching** (25% additional discount on cached tokens)
3. **Use Haiku 4.5** for simple tasks ($0.50 input vs $1.50 for Sonnet)

**Total possible savings:** ~60% vs. standard pricing

### Caching for Batch

```python
# Shared context for multiple requests
shared_docs = "Product database with 10,000 items..."

requests = []
for query in queries:
    requests.append({
        "custom_id": f"query-{query}",
        "params": {
            "model": "claude-opus-4-6",
            "max_tokens": 1024,
            "system": [
                {"type": "text", "text": "You are a product expert..."},
                {
                    "type": "text",
                    "text": shared_docs,
                    "cache_control": {"type": "ephemeral"}
                }
            ],
            "messages": [{"role": "user", "content": query}]
        }
    })
```

**Cache hit expectations in batches:** 30-98% (best-effort)

## Monitoring Strategy

### Polling Intervals

```python
import time

elapsed = 0
start = time.time()

while True:
    batch = client.messages.batches.retrieve(batch_id)
    elapsed = time.time() - start
    
    if batch.processing_status == "ended":
        print(f"Completed in {elapsed:.1f}s")
        break
    
    # Adaptive polling: increase interval over time
    if elapsed < 300:      # First 5 minutes: check every 10s
        interval = 10
    elif elapsed < 3600:   # First hour: check every 60s
        interval = 60
    else:                  # After 1 hour: check every 300s
        interval = 300
    
    print(f"Status: {batch.processing_status} | "
          f"Succeeded: {batch.request_counts.succeeded} | "
          f"Processing: {batch.request_counts.processing}")
    
    time.sleep(interval)
```

### Logging Pattern

```python
import json
from datetime import datetime

def log_batch_event(batch_id, event_type, data):
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "batch_id": batch_id,
        "event": event_type,
        "data": data
    }
    with open(f"batch_{batch_id}.jsonl", "a") as f:
        f.write(json.dumps(log_entry) + "\n")

# Usage
log_batch_event(batch_id, "created", {"status": "in_progress"})
log_batch_event(batch_id, "update", {"succeeded": 100, "processing": 50})
log_batch_event(batch_id, "completed", {"succeeded": 140, "errored": 10})
```

## Result Processing

### Streaming Results (Memory-Efficient)

```python
# ✅ Good: Stream results one at a time
succeeded_count = 0
error_count = 0

for result in client.messages.batches.results(batch_id):
    if result.result.type == "succeeded":
        process_success(result)
        succeeded_count += 1
    elif result.result.type == "errored":
        process_error(result)
        error_count += 1

print(f"Processed {succeeded_count} successes, {error_count} errors")
```

### Batch Download (High Memory Usage)

```python
# ❌ Avoid for large batches
results_url = batch.results_url
response = requests.get(results_url, headers={...})
all_results = response.text.split('\n')  # Entire file in memory!
```

### Processing Patterns

**Pattern 1: Save to Database**

```python
for result in client.messages.batches.results(batch_id):
    if result.result.type == "succeeded":
        db.save({
            "custom_id": result.custom_id,
            "response": result.result.message.content[0].text,
            "tokens": result.result.message.usage.output_tokens,
            "created_at": datetime.now()
        })
```

**Pattern 2: Export to File**

```python
with open(f"results_{batch_id}.jsonl", "w") as out:
    for result in client.messages.batches.results(batch_id):
        out.write(json.dumps({
            "id": result.custom_id,
            "status": result.result.type,
            "response": result.result.message.content[0].text 
                        if result.result.type == "succeeded" else None,
            "error": str(result.result.error) 
                     if result.result.type == "errored" else None
        }) + "\n")
```

**Pattern 3: Callback Processing**

```python
def process_result(result):
    if result.result.type == "succeeded":
        # Update dashboard
        # Send webhook
        # Log success
        pass
    elif result.result.type == "errored":
        # Determine if retryable
        if "rate_limit" in str(result.result.error):
            # Queue for retry
            pass
        else:
            # Log permanent failure
            pass

for result in client.messages.batches.results(batch_id):
    process_result(result)
```

## Error Handling

### Retry Strategy

```python
def should_retry(error_type):
    # Permanent errors
    if error_type == "invalid_request_error":
        return False  # Fix request body first
    
    # Transient errors - can retry
    if error_type in ["rate_limit_error", "api_error"]:
        return True
    
    return False

# Collect failed requests
failed_requests = []
for result in client.messages.batches.results(batch_id):
    if result.result.type == "errored":
        if should_retry(result.result.error.type):
            failed_requests.append(original_requests[result.custom_id])

# Resubmit failed batch
if failed_requests:
    retry_batch = client.messages.batches.create(requests=failed_requests)
    print(f"Submitted {len(failed_requests)} for retry: {retry_batch.id}")
```

### Error Classification

| Error Type | Cause | Action |
|-----------|-------|--------|
| `invalid_request_error` | Malformed request | Fix & resubmit |
| `authentication_error` | Bad API key | Fix credentials |
| `rate_limit_error` | Too many requests | Wait & retry later |
| `api_error` | Server error | Retry (usually succeeds) |

## Production Checklist

- [ ] Dry-run requests with Messages API first
- [ ] Use meaningful custom_id values
- [ ] Implement error categorization
- [ ] Stream results instead of downloading all at once
- [ ] Log batch events for auditing
- [ ] Handle expired and canceled results gracefully
- [ ] Test with small batch before large batch
- [ ] Monitor processing status with adaptive polling
- [ ] Implement retry logic for transient errors
- [ ] Set up alerting for high error rates (>10%)
- [ ] Track costs per batch
- [ ] Document SLA expectations (typically < 1 hour)

## Performance Metrics

### Throughput Example

Submitting 100,000 requests:
- **Time to submit:** ~10-30 seconds
- **Processing time:** 10 minutes to 1 hour typical
- **Result download:** 2-5 seconds per 10,000 results
- **Total end-to-end:** ~15 minutes to 1 hour

### Cost Example

Summarizing 10,000 documents (2,000 tokens input, 500 tokens output):

```
Standard API:
  Input:  10,000 × 2,000 × $0.003/1K = $60
  Output: 10,000 × 500 × $0.015/1K = $75
  Total: $135

Batch API:
  Input:  10,000 × 2,000 × $0.0015/1K = $30
  Output: 10,000 × 500 × $0.0075/1K = $37.50
  Total: $67.50 (50% savings)

With 1-hour cache (70% hit rate):
  Cached input: 7,000 × 2,000 × $0.000375/1K = $5.25
  Non-cached: 3,000 × 2,000 × $0.0015/1K = $9
  Output: $37.50
  Total: $51.75 (62% savings vs standard)
```

## Avoiding Common Pitfalls

### ❌ Assuming Result Order

```python
# Wrong - results may be out of order
for i, result in enumerate(results):
    original_request = requests[i]  # Wrong!
```

### ✅ Use custom_id for Matching

```python
# Correct - match by custom_id
for result in results:
    original_request = request_map[result.custom_id]
```

### ❌ Downloading Entire Results

```python
# Wrong for large batches - loads entire file in memory
all_results = requests.get(results_url).text.split('\n')
```

### ✅ Stream Results

```python
# Correct - memory efficient
for result in client.messages.batches.results(batch_id):
    process(result)
```

### ❌ Waiting for Instant Results

```python
# Wrong - no results until batch ends
batch = client.messages.batches.create(requests=requests)
results = client.messages.batches.results(batch.id)  # Empty!
```

### ✅ Poll for Completion

```python
# Correct - poll until batch ends
batch = client.messages.batches.create(requests=requests)
while batch.processing_status != "ended":
    batch = client.messages.batches.retrieve(batch.id)
    time.sleep(60)
results = client.messages.batches.results(batch.id)  # Now ready
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kai-tw",
  "slug": "openclaw-claude-batch",
  "displayName": "Claude Batch API",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771992377788,
    "commit": "https://github.com/openclaw/skills/commit/13bad26236c249a1f5f113b917612dafe316b274"
  },
  "history": []
}
```

### examples/example_1_summarization.py

```python
#!/usr/bin/env python3
"""
Example 1: Bulk Document Summarization

Summarizes multiple documents using the Batch API.
This example shows how to:
1. Build batch requests from text files
2. Submit a batch
3. Monitor progress
4. Process results

Usage:
    # Build requests from sample documents
    python examples/example_1_summarization.py build

    # Submit the batch (requires batch_requests.jsonl from previous step)
    python examples/example_1_summarization.py submit

    # Monitor a batch
    python examples/example_1_summarization.py monitor <batch_id>
"""

import json
import sys
from pathlib import Path

# Add parent directory to path to import scripts
sys.path.insert(0, str(Path(__file__).parent.parent))


def build_batch():
    """Build summarization batch from sample documents"""
    print("Building summarization batch...\n")
    
    requests = []
    
    # Read sample documents
    with open("examples/sample_documents.txt") as f:
        documents = f.read().split('\n\n')
    
    # Create summarization request for each document
    for i, doc in enumerate(documents, 1):
        if not doc.strip():
            continue
        
        request = {
            "custom_id": f"summary-{i}",
            "params": {
                "model": "claude-opus-4-6",
                "max_tokens": 300,
                "system": "You are an expert at summarizing documents. Provide a concise summary in 2-3 sentences.",
                "messages": [
                    {
                        "role": "user",
                        "content": f"Please summarize this document:\n\n{doc}"
                    }
                ]
            }
        }
        requests.append(request)
    
    # Save to JSONL
    with open("batch_requests_summary.jsonl", "w") as f:
        for req in requests:
            f.write(json.dumps(req) + "\n")
    
    print(f"✓ Created {len(requests)} summarization requests")
    print(f"✓ Saved to: batch_requests_summary.jsonl\n")
    print("Next step:")
    print("  python ../scripts/batch_runner.py submit batch_requests_summary.jsonl")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "build":
        build_batch()
    else:
        print(f"Unknown command: {command}")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### examples/example_2_marketing.py

```python
#!/usr/bin/env python3
"""
Example 2: Bulk Marketing Copy Generation

Generate marketing descriptions for products using the Batch API.
This example shows how to:
1. Load product data from CSV
2. Generate marketing copy for multiple products
3. Process results and save to output

Usage:
    python examples/example_2_marketing.py build
    python examples/example_2_marketing.py submit
    python examples/example_2_marketing.py results <batch_id> <output_file>
"""

import json
import csv
import sys
from pathlib import Path


def build_batch():
    """Build marketing copy batch from products"""
    print("Building marketing copy batch...\n")
    
    requests = []
    
    # Read product data
    with open("examples/sample_products.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            request = {
                "custom_id": f"product-{row['id']}",
                "params": {
                    "model": "claude-opus-4-6",
                    "max_tokens": 250,
                    "system": """You are an expert marketing copywriter. Create compelling, concise marketing 
descriptions that highlight benefits and appeal to customers. Keep descriptions under 150 words.""",
                    "messages": [
                        {
                            "role": "user",
                            "content": f"""Create a marketing description for this product:

Product Name: {row['name']}
Features: {row['features']}

Write an engaging description that would appeal to potential buyers."""
                        }
                    ]
                }
            }
            requests.append(request)
    
    # Save to JSONL
    with open("batch_requests_marketing.jsonl", "w") as f:
        for req in requests:
            f.write(json.dumps(req) + "\n")
    
    print(f"✓ Created {len(requests)} marketing copy requests")
    print(f"✓ Saved to: batch_requests_marketing.jsonl\n")
    print("Next step:")
    print("  python ../scripts/batch_runner.py submit batch_requests_marketing.jsonl")


def process_results(batch_id: str, output_file: str):
    """Process and save marketing results"""
    print(f"Processing results from batch {batch_id}...\n")
    
    try:
        import anthropic
    except ImportError:
        print("Error: anthropic package not installed")
        print("Install with: pip install -r ../../requirements.txt")
        sys.exit(1)
    
    client = anthropic.Anthropic()
    
    # Check batch status
    batch = client.messages.batches.retrieve(batch_id)
    if batch.processing_status != "ended":
        print(f"Batch still processing. Status: {batch.processing_status}")
        sys.exit(1)
    
    # Process results
    results_data = {}
    succeeded = 0
    failed = 0
    
    for result in client.messages.batches.results(batch_id):
        if result.result.type == "succeeded":
            product_id = result.custom_id.replace("product-", "")
            content = result.result.message.content[0].text
            results_data[product_id] = {
                "status": "success",
                "description": content
            }
            succeeded += 1
            print(f"✓ Product {product_id}: SUCCESS")
        else:
            product_id = result.custom_id.replace("product-", "")
            results_data[product_id] = {
                "status": "failed",
                "error": str(result.result.error)
            }
            failed += 1
            print(f"✗ Product {product_id}: FAILED")
    
    # Save results
    with open(output_file, "w") as f:
        json.dump(results_data, f, indent=2)
    
    print(f"\n✓ Results saved to: {output_file}")
    print(f"  Succeeded: {succeeded}")
    print(f"  Failed: {failed}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "build":
        build_batch()
    elif command == "results":
        if len(sys.argv) < 4:
            print("Usage: python example_2_marketing.py results <batch_id> <output_file>")
            sys.exit(1)
        process_results(sys.argv[2], sys.argv[3])
    else:
        print(f"Unknown command: {command}")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### examples/sample_documents.txt

```text
The quantum computer represents a paradigm shift in computational technology. Unlike classical computers that use bits (0 or 1), quantum computers use quantum bits (qubits) that can exist in a superposition of both states simultaneously. This fundamental difference enables quantum computers to process vast amounts of information in parallel, potentially solving certain complex problems exponentially faster than classical computers.

Machine learning has revolutionized how we approach data analysis and pattern recognition. Deep neural networks, inspired by biological neural networks, have achieved remarkable performance across diverse tasks including image recognition, natural language processing, and game playing. The key innovation lies in the ability to learn hierarchical representations of data through multiple layers of abstraction.

Climate change represents one of the most pressing challenges facing humanity. Rising global temperatures are causing widespread environmental impacts including melting ice caps, rising sea levels, and altered weather patterns. Scientists agree that human activities, particularly the emission of greenhouse gases, are the primary driver of recent climate change and that immediate action is necessary to mitigate future impacts.

Blockchain technology forms the foundation of modern cryptocurrencies and has applications extending far beyond digital currencies. By using a distributed ledger system secured through cryptographic hashing, blockchain creates an immutable record of transactions that doesn't require a central authority. This decentralized approach offers potential benefits for supply chain management, smart contracts, and data integrity verification.

Artificial intelligence has transformed numerous industries and continues to shape how we live and work. Machine learning algorithms power recommendation systems, autonomous vehicles, and medical diagnostic tools. As AI systems become more sophisticated, important questions arise regarding ethics, bias, transparency, and the societal impact of automation on employment and economic inequality.
```

### examples/sample_products.csv

```csv
id,name,features
1,Wireless Headphones,Bluetooth 5.0 - 30h battery - Active noise cancellation
2,USB-C Hub,7 ports - 4K video - 100W power delivery
3,Mechanical Keyboard,RGB lighting - Hot-swappable switches - Aluminum case
4,Portable Monitor,15.6 inch - USB-C - 1080p resolution
5,Webcam 4K,Ultra HD - Auto-focus - Stereo microphone
6,External SSD,2TB capacity - 1050MB/s speed - Rugged design
7,Desk Lamp,LED - Adjustable color temperature - USB charging
8,Phone Stand,Adjustable angles - Premium aluminum - Non-slip base
9,Cable Organizer,5 slots - Silicone material - Desktop mount
10,Power Bank,30000mAh - Fast charging - Dual USB ports
```

### requirements.txt

```text
anthropic>=0.20.0
```

### scripts/batch_monitor.py

```python
#!/usr/bin/env python3
"""
Batch Monitor - Monitor batch progress with automatic polling

Usage:
    python batch_monitor.py <batch_id> [--interval 60] [--output log.jsonl]
    python batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d --interval 60
    python batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d -o monitoring.jsonl
"""

import anthropic
import json
import sys
import argparse
import time
from datetime import datetime
from pathlib import Path


def format_duration(seconds):
    """Format duration as human-readable string"""
    if seconds < 60:
        return f"{int(seconds)}s"
    elif seconds < 3600:
        return f"{int(seconds/60)}m {int(seconds%60)}s"
    else:
        hours = int(seconds / 3600)
        minutes = int((seconds % 3600) / 60)
        return f"{hours}h {minutes}m"


def print_progress_bar(current, total, width=50):
    """Print a simple progress bar"""
    if total == 0:
        return ""
    percentage = current / total
    filled = int(width * percentage)
    bar = '█' * filled + '░' * (width - filled)
    return f"{bar} {percentage*100:.0f}%"


def monitor_batch(batch_id, interval=60, output_file=None):
    """Monitor batch with automatic polling"""
    client = anthropic.Anthropic()
    
    print(f"Starting batch monitor for {batch_id}")
    if output_file:
        print(f"Logging to: {output_file}")
    print(f"Poll interval: {interval}s\n")
    
    start_time = time.time()
    output_fh = None
    
    try:
        if output_file:
            output_fh = open(output_file, 'w')
        
        # Check initial status
        batch = client.messages.batches.retrieve(batch_id)
        
        if batch.processing_status == "ended":
            print("✓ Batch already completed!")
            print_batch_summary(batch, 0)
            return
        
        print(f"Batch created: {batch.created_at}")
        print(f"Expires at:   {batch.expires_at}\n")
        
        last_counts = None
        
        while True:
            elapsed = time.time() - start_time
            
            # Retrieve current status
            batch = client.messages.batches.retrieve(batch_id)
            counts = batch.request_counts
            
            # Check if counts changed
            counts_changed = (last_counts is None or 
                            last_counts.succeeded != counts.succeeded or
                            last_counts.errored != counts.errored)
            
            if counts_changed or elapsed % (interval * 5) < 5:
                # Print update
                total = (counts.processing + counts.succeeded + 
                        counts.errored + counts.canceled + counts.expired)
                
                print(f"[{format_duration(elapsed)}] Status: {batch.processing_status}")
                print(f"  Succeeded:  {counts.succeeded:<6} {print_progress_bar(counts.succeeded, total, 30)}")
                print(f"  Processing: {counts.processing:<6}")
                print(f"  Errored:    {counts.errored:<6}")
                
                if counts.succeeded > 0 and total > 0:
                    success_rate = (counts.succeeded / total) * 100
                    print(f"  Success:    {success_rate:.1f}%")
                
                print()
                
                # Log to file if provided
                if output_fh:
                    log_entry = {
                        "timestamp": datetime.utcnow().isoformat(),
                        "elapsed_seconds": elapsed,
                        "status": batch.processing_status,
                        "succeeded": counts.succeeded,
                        "processing": counts.processing,
                        "errored": counts.errored,
                        "canceled": counts.canceled,
                        "expired": counts.expired
                    }
                    output_fh.write(json.dumps(log_entry) + "\n")
                    output_fh.flush()
            
            # Check if batch is complete
            if batch.processing_status == "ended":
                elapsed = time.time() - start_time
                print("="*60)
                print(f"✓ Batch completed in {format_duration(elapsed)}")
                print("="*60)
                print_batch_summary(batch, elapsed)
                break
            
            # Sleep before next poll
            time.sleep(interval)
            
            last_counts = counts
    
    except KeyboardInterrupt:
        print("\n\nMonitoring stopped by user")
        elapsed = time.time() - start_time
        print(f"Monitored for {format_duration(elapsed)}")
        sys.exit(0)
    
    except anthropic.NotFoundError:
        print(f"Error: Batch not found: {batch_id}")
        sys.exit(1)
    
    except anthropic.APIError as e:
        print(f"Error: {e}")
        sys.exit(1)
    
    finally:
        if output_fh:
            output_fh.close()


def print_batch_summary(batch, elapsed_seconds):
    """Print batch summary"""
    counts = batch.request_counts
    total = (counts.processing + counts.succeeded + 
            counts.errored + counts.canceled + counts.expired)
    
    print(f"\nBatch Summary:")
    print(f"  ID: {batch.id}")
    print(f"  Total Requests: {total}")
    print(f"  Succeeded: {counts.succeeded} ({counts.succeeded/total*100:.1f}%)")
    print(f"  Errored: {counts.errored} ({counts.errored/total*100:.1f}%)")
    print(f"  Expired: {counts.expired}")
    print(f"  Canceled: {counts.canceled}")
    print(f"  Total Time: {format_duration(elapsed_seconds)}")
    
    if batch.results_url:
        print(f"\nResults URL: {batch.results_url}")
        print(f"Download with: python batch_runner.py results {batch.id}")


def main():
    parser = argparse.ArgumentParser(
        description="Monitor Claude Batch API progress",
        epilog="""
Examples:
  # Monitor with default 60s interval
  python batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d
  
  # Monitor with custom interval
  python batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d --interval 30
  
  # Monitor and log to file
  python batch_monitor.py msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d -o monitor.jsonl
        """
    )
    
    parser.add_argument('batch_id', help='Batch ID to monitor')
    parser.add_argument('--interval', type=int, default=60,
                       help='Polling interval in seconds (default: 60)')
    parser.add_argument('-o', '--output', help='Output file for monitoring log (JSONL)')
    
    args = parser.parse_args()
    
    try:
        monitor_batch(args.batch_id, args.interval, args.output)
    except KeyboardInterrupt:
        print("\n\nMonitoring stopped")
        sys.exit(0)


if __name__ == '__main__':
    main()
```

### scripts/batch_runner.py

```python
#!/usr/bin/env python3
"""
Batch Runner - Submit and manage Claude Batch API requests

Usage:
    python batch_runner.py submit <jsonl_file>          # Submit batch
    python batch_runner.py status <batch_id>            # Check status
    python batch_runner.py list [--limit 20]            # List batches
    python batch_runner.py cancel <batch_id>            # Cancel batch
    python batch_runner.py results <batch_id>           # Stream results
"""

import anthropic
import json
import sys
import argparse
import time
from pathlib import Path
from datetime import datetime


def format_timestamp(ts):
    """Format ISO timestamp to readable format"""
    if ts is None:
        return "N/A"
    dt = datetime.fromisoformat(ts.replace('Z', '+00:00'))
    return dt.strftime('%Y-%m-%d %H:%M:%S UTC')


def submit_batch(jsonl_file):
    """Submit a batch from JSONL file"""
    client = anthropic.Anthropic()
    
    # Validate file exists
    if not Path(jsonl_file).exists():
        print(f"Error: File not found: {jsonl_file}")
        sys.exit(1)
    
    # Read and parse JSONL
    requests = []
    try:
        with open(jsonl_file) as f:
            for line_num, line in enumerate(f, 1):
                if not line.strip():
                    continue
                try:
                    requests.append(json.loads(line))
                except json.JSONDecodeError as e:
                    print(f"Error parsing line {line_num}: {e}")
                    sys.exit(1)
    except IOError as e:
        print(f"Error reading file: {e}")
        sys.exit(1)
    
    if not requests:
        print("Error: No valid requests found in file")
        sys.exit(1)
    
    print(f"✓ Loaded {len(requests)} requests from {jsonl_file}")
    
    # Check for duplicate custom_ids
    custom_ids = [r.get('custom_id') for r in requests]
    if len(custom_ids) != len(set(custom_ids)):
        print("Warning: Duplicate custom_id values detected")
    
    # Submit batch
    print("⏳ Submitting batch...")
    try:
        batch = client.messages.batches.create(requests=requests)
    except anthropic.APIError as e:
        print(f"Error submitting batch: {e}")
        sys.exit(1)
    
    # Print results
    print(f"\n✅ Batch submitted successfully!")
    print(f"   ID:           {batch.id}")
    print(f"   Status:       {batch.processing_status}")
    print(f"   Created:      {format_timestamp(batch.created_at)}")
    print(f"   Expires:      {format_timestamp(batch.expires_at)}")
    print(f"   Requests:     {len(requests)}")
    print(f"\nMonitor with: python batch_runner.py status {batch.id}")


def check_status(batch_id):
    """Check batch status"""
    client = anthropic.Anthropic()
    
    try:
        batch = client.messages.batches.retrieve(batch_id)
    except anthropic.NotFoundError:
        print(f"Error: Batch not found: {batch_id}")
        sys.exit(1)
    except anthropic.APIError as e:
        print(f"Error retrieving batch: {e}")
        sys.exit(1)
    
    # Print status
    print(f"\nBatch: {batch.id}")
    print(f"Status: {batch.processing_status}")
    print(f"Created: {format_timestamp(batch.created_at)}")
    print(f"Expires: {format_timestamp(batch.expires_at)}")
    
    if batch.processing_status == "ended":
        print(f"Ended: {format_timestamp(batch.ended_at)}")
        print(f"Results URL: {batch.results_url}")
    
    # Request counts
    counts = batch.request_counts
    total = counts.processing + counts.succeeded + counts.errored + counts.canceled + counts.expired
    print(f"\nRequest Counts:")
    print(f"  Total:      {total}")
    print(f"  Processing: {counts.processing}")
    print(f"  Succeeded:  {counts.succeeded}")
    print(f"  Errored:    {counts.errored}")
    print(f"  Canceled:   {counts.canceled}")
    print(f"  Expired:    {counts.expired}")
    
    if counts.succeeded > 0:
        success_rate = (counts.succeeded / total) * 100
        print(f"  Success Rate: {success_rate:.1f}%")


def list_batches(limit=20):
    """List batches in workspace"""
    client = anthropic.Anthropic()
    
    print(f"\nFetching batches (limit: {limit})...\n")
    
    batches = []
    try:
        for batch in client.messages.batches.list(limit=limit):
            batches.append(batch)
    except anthropic.APIError as e:
        print(f"Error listing batches: {e}")
        sys.exit(1)
    
    if not batches:
        print("No batches found")
        return
    
    # Print table header
    print(f"{'ID':<35} {'Status':<12} {'Requests':<10} {'Created':<20}")
    print("-" * 80)
    
    # Print batches
    for batch in batches:
        total_requests = (batch.request_counts.processing + 
                         batch.request_counts.succeeded + 
                         batch.request_counts.errored)
        created = datetime.fromisoformat(
            batch.created_at.replace('Z', '+00:00')
        ).strftime('%Y-%m-%d %H:%M:%S')
        
        print(f"{batch.id:<35} {batch.processing_status:<12} "
              f"{total_requests:<10} {created:<20}")


def cancel_batch(batch_id):
    """Cancel a batch"""
    client = anthropic.Anthropic()
    
    print(f"⏳ Canceling batch {batch_id}...")
    
    try:
        batch = client.messages.batches.cancel(batch_id)
    except anthropic.NotFoundError:
        print(f"Error: Batch not found: {batch_id}")
        sys.exit(1)
    except anthropic.APIError as e:
        print(f"Error canceling batch: {e}")
        sys.exit(1)
    
    print(f"✅ Cancellation initiated")
    print(f"   Status: {batch.processing_status}")


def stream_results(batch_id, output_file=None):
    """Stream batch results"""
    client = anthropic.Anthropic()
    
    # Check batch status first
    try:
        batch = client.messages.batches.retrieve(batch_id)
    except anthropic.NotFoundError:
        print(f"Error: Batch not found: {batch_id}")
        sys.exit(1)
    except anthropic.APIError as e:
        print(f"Error retrieving batch: {e}")
        sys.exit(1)
    
    if batch.processing_status != "ended":
        print(f"Error: Batch still processing (status: {batch.processing_status})")
        print(f"Check status with: python batch_runner.py status {batch_id}")
        sys.exit(1)
    
    print(f"Streaming results from batch {batch_id}...\n")
    
    succeeded = 0
    errored = 0
    canceled = 0
    expired = 0
    
    output_fh = None
    try:
        if output_file:
            output_fh = open(output_file, 'w')
            print(f"Writing results to {output_file}")
        
        for result in client.messages.batches.results(batch_id):
            if result.result.type == "succeeded":
                succeeded += 1
                print(f"✓ {result.custom_id}: SUCCESS")
                if output_fh:
                    output_fh.write(json.dumps({
                        "custom_id": result.custom_id,
                        "status": "succeeded",
                        "content": result.result.message.content[0].text,
                        "tokens": result.result.message.usage.output_tokens
                    }) + "\n")
            
            elif result.result.type == "errored":
                errored += 1
                error_msg = result.result.error.message if hasattr(result.result.error, 'message') else str(result.result.error)
                print(f"✗ {result.custom_id}: ERROR - {error_msg}")
                if output_fh:
                    output_fh.write(json.dumps({
                        "custom_id": result.custom_id,
                        "status": "errored",
                        "error": error_msg
                    }) + "\n")
            
            elif result.result.type == "expired":
                expired += 1
                print(f"⏱ {result.custom_id}: EXPIRED")
            
            elif result.result.type == "canceled":
                canceled += 1
                print(f"🛑 {result.custom_id}: CANCELED")
    
    finally:
        if output_fh:
            output_fh.close()
    
    # Summary
    total = succeeded + errored + expired + canceled
    print(f"\n" + "="*50)
    print(f"Summary:")
    print(f"  Succeeded: {succeeded}")
    print(f"  Errored:   {errored}")
    print(f"  Expired:   {expired}")
    print(f"  Canceled:  {canceled}")
    print(f"  Total:     {total}")
    if succeeded > 0:
        print(f"  Success Rate: {(succeeded/total)*100:.1f}%")


def main():
    parser = argparse.ArgumentParser(
        description="Claude Batch API runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python batch_runner.py submit requests.jsonl
  python batch_runner.py status msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d
  python batch_runner.py list --limit 50
  python batch_runner.py cancel msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d
  python batch_runner.py results msgbatch_01HkcTjaV5uDC8jWR4ZsDV8d -o results.jsonl
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', required=True)
    
    # Submit command
    submit_parser = subparsers.add_parser('submit', help='Submit a batch')
    submit_parser.add_argument('jsonl_file', help='JSONL file with batch requests')
    
    # Status command
    status_parser = subparsers.add_parser('status', help='Check batch status')
    status_parser.add_argument('batch_id', help='Batch ID')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List batches')
    list_parser.add_argument('--limit', type=int, default=20, help='Number of batches to list')
    
    # Cancel command
    cancel_parser = subparsers.add_parser('cancel', help='Cancel a batch')
    cancel_parser.add_argument('batch_id', help='Batch ID')
    
    # Results command
    results_parser = subparsers.add_parser('results', help='Stream batch results')
    results_parser.add_argument('batch_id', help='Batch ID')
    results_parser.add_argument('-o', '--output', help='Output file for results (JSONL)')
    
    args = parser.parse_args()
    
    if args.command == 'submit':
        submit_batch(args.jsonl_file)
    elif args.command == 'status':
        check_status(args.batch_id)
    elif args.command == 'list':
        list_batches(args.limit)
    elif args.command == 'cancel':
        cancel_batch(args.batch_id)
    elif args.command == 'results':
        stream_results(args.batch_id, args.output)


if __name__ == '__main__':
    main()
```

### scripts/build_batch.py

```python
#!/usr/bin/env python3
"""
Build Batch - Helper to create batch request JSONL from various data sources

Usage:
    python build_batch.py csv <input.csv> [--output requests.jsonl]
    python build_batch.py text <input.txt> [--output requests.jsonl]
    python build_batch.py json <input.json> [--output requests.jsonl]
    python build_batch.py custom <script.py> [--output requests.jsonl]
"""

import json
import csv
import sys
import argparse
from pathlib import Path
from typing import List, Dict, Any


def build_from_csv(input_file: str, output_file: str, 
                   prompt_column: str = None, 
                   model: str = "claude-opus-4-6",
                   max_tokens: int = 1024) -> None:
    """Build batch requests from CSV file"""
    
    if not Path(input_file).exists():
        print(f"Error: File not found: {input_file}")
        sys.exit(1)
    
    requests = []
    
    with open(input_file) as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, 1):
            # Try to find prompt column
            if prompt_column and prompt_column in row:
                prompt = row[prompt_column]
            else:
                # Use first non-empty value
                prompt = next((v for v in row.values() if v), None)
            
            if not prompt:
                print(f"Warning: Row {i} has no content, skipping")
                continue
            
            request = {
                "custom_id": f"csv-row-{i}",
                "params": {
                    "model": model,
                    "max_tokens": max_tokens,
                    "messages": [
                        {"role": "user", "content": prompt}
                    ]
                }
            }
            
            # Include original data as context if needed
            if len(row) > 1:
                request["original_row"] = row
            
            requests.append(request)
    
    print(f"Created {len(requests)} requests from {input_file}")
    
    with open(output_file, 'w') as f:
        for req in requests:
            f.write(json.dumps(req) + "\n")
    
    print(f"✓ Batch requests written to {output_file}")


def build_from_text(input_file: str, output_file: str,
                   model: str = "claude-opus-4-6",
                   max_tokens: int = 1024,
                   split_by: str = "line") -> None:
    """Build batch requests from text file"""
    
    if not Path(input_file).exists():
        print(f"Error: File not found: {input_file}")
        sys.exit(1)
    
    requests = []
    
    with open(input_file) as f:
        if split_by == "line":
            lines = [line.strip() for line in f if line.strip()]
            for i, line in enumerate(lines, 1):
                request = {
                    "custom_id": f"text-line-{i}",
                    "params": {
                        "model": model,
                        "max_tokens": max_tokens,
                        "messages": [
                            {"role": "user", "content": line}
                        ]
                    }
                }
                requests.append(request)
        
        elif split_by == "paragraph":
            content = f.read()
            paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
            for i, para in enumerate(paragraphs, 1):
                request = {
                    "custom_id": f"text-para-{i}",
                    "params": {
                        "model": model,
                        "max_tokens": max_tokens,
                        "messages": [
                            {"role": "user", "content": para}
                        ]
                    }
                }
                requests.append(request)
    
    print(f"Created {len(requests)} requests from {input_file}")
    
    with open(output_file, 'w') as f:
        for req in requests:
            f.write(json.dumps(req) + "\n")
    
    print(f"✓ Batch requests written to {output_file}")


def build_from_json(input_file: str, output_file: str,
                    prompt_field: str = "prompt",
                    model: str = "claude-opus-4-6",
                    max_tokens: int = 1024) -> None:
    """Build batch requests from JSON file"""
    
    if not Path(input_file).exists():
        print(f"Error: File not found: {input_file}")
        sys.exit(1)
    
    with open(input_file) as f:
        data = json.load(f)
    
    # Handle both list and dict inputs
    if isinstance(data, dict):
        items = data.get('items', [data])
    else:
        items = data if isinstance(data, list) else [data]
    
    requests = []
    for i, item in enumerate(items, 1):
        if isinstance(item, dict):
            # Extract prompt from specified field
            prompt = item.get(prompt_field, json.dumps(item))
        else:
            prompt = str(item)
        
        request = {
            "custom_id": f"json-item-{i}",
            "params": {
                "model": model,
                "max_tokens": max_tokens,
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            }
        }
        
        if isinstance(item, dict):
            request["original_data"] = item
        
        requests.append(request)
    
    print(f"Created {len(requests)} requests from {input_file}")
    
    with open(output_file, 'w') as f:
        for req in requests:
            f.write(json.dumps(req) + "\n")
    
    print(f"✓ Batch requests written to {output_file}")


def build_from_custom(script_file: str, output_file: str) -> None:
    """Build batch requests from custom Python script"""
    
    if not Path(script_file).exists():
        print(f"Error: File not found: {script_file}")
        sys.exit(1)
    
    # Load and execute custom script
    import importlib.util
    spec = importlib.util.spec_from_file_location("batch_builder", script_file)
    module = importlib.util.module_from_spec(spec)
    
    try:
        spec.loader.exec_module(module)
    except Exception as e:
        print(f"Error loading script: {e}")
        sys.exit(1)
    
    # Call build_requests function
    if not hasattr(module, 'build_requests'):
        print("Error: Script must define 'build_requests()' function")
        print("Example:")
        print("  def build_requests():")
        print("      return [")
        print("          {")
        print("              'custom_id': 'task-1',")
        print("              'params': {...}")
        print("          }")
        print("      ]")
        sys.exit(1)
    
    try:
        requests = module.build_requests()
    except Exception as e:
        print(f"Error executing build_requests: {e}")
        sys.exit(1)
    
    if not requests:
        print("Error: build_requests() returned no requests")
        sys.exit(1)
    
    print(f"Created {len(requests)} requests from {script_file}")
    
    with open(output_file, 'w') as f:
        for req in requests:
            f.write(json.dumps(req) + "\n")
    
    print(f"✓ Batch requests written to {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="Build batch request JSONL files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:

CSV input:
  python build_batch.py csv data.csv --output requests.jsonl
  python build_batch.py csv data.csv --prompt-column content

Text input (line by line):
  python build_batch.py text documents.txt --output requests.jsonl

Text input (paragraph by paragraph):
  python build_batch.py text documents.txt --split-by paragraph

JSON input:
  python build_batch.py json items.json --output requests.jsonl
  python build_batch.py json items.json --prompt-field description

Custom Python script:
  python build_batch.py custom my_builder.py --output requests.jsonl

Custom script template (my_builder.py):
  def build_requests():
      return [
          {
              "custom_id": "task-1",
              "params": {
                  "model": "claude-opus-4-6",
                  "max_tokens": 1024,
                  "messages": [{"role": "user", "content": "..."}]
              }
          }
      ]
        """
    )
    
    subparsers = parser.add_subparsers(dest='source_type', required=True)
    
    # CSV subcommand
    csv_parser = subparsers.add_parser('csv', help='Build from CSV file')
    csv_parser.add_argument('input_file', help='Input CSV file')
    csv_parser.add_argument('-o', '--output', default='batch_requests.jsonl')
    csv_parser.add_argument('--prompt-column', help='Column name for prompts')
    csv_parser.add_argument('--model', default='claude-opus-4-6')
    csv_parser.add_argument('--max-tokens', type=int, default=1024)
    
    # Text subcommand
    text_parser = subparsers.add_parser('text', help='Build from text file')
    text_parser.add_argument('input_file', help='Input text file')
    text_parser.add_argument('-o', '--output', default='batch_requests.jsonl')
    text_parser.add_argument('--split-by', choices=['line', 'paragraph'], 
                            default='line')
    text_parser.add_argument('--model', default='claude-opus-4-6')
    text_parser.add_argument('--max-tokens', type=int, default=1024)
    
    # JSON subcommand
    json_parser = subparsers.add_parser('json', help='Build from JSON file')
    json_parser.add_argument('input_file', help='Input JSON file')
    json_parser.add_argument('-o', '--output', default='batch_requests.jsonl')
    json_parser.add_argument('--prompt-field', default='prompt')
    json_parser.add_argument('--model', default='claude-opus-4-6')
    json_parser.add_argument('--max-tokens', type=int, default=1024)
    
    # Custom subcommand
    custom_parser = subparsers.add_parser('custom', help='Build from custom Python script')
    custom_parser.add_argument('input_file', help='Python script with build_requests()')
    custom_parser.add_argument('-o', '--output', default='batch_requests.jsonl')
    
    args = parser.parse_args()
    
    if args.source_type == 'csv':
        build_from_csv(args.input_file, args.output, args.prompt_column,
                      args.model, args.max_tokens)
    elif args.source_type == 'text':
        build_from_text(args.input_file, args.output, args.model,
                       args.max_tokens, args.split_by)
    elif args.source_type == 'json':
        build_from_json(args.input_file, args.output, args.prompt_field,
                       args.model, args.max_tokens)
    elif args.source_type == 'custom':
        build_from_custom(args.input_file, args.output)


if __name__ == '__main__':
    main()
```

