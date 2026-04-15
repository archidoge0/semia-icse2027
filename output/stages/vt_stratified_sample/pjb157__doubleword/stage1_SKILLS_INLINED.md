---
name: doubleword-batches
description: Create and manage batch inference jobs using the Doubleword API (api.doubleword.ai). Use when users want to: (1) Process multiple AI requests in batch mode, (2) Submit JSONL batch files for async inference, (3) Monitor batch job progress and retrieve results, (4) Work with OpenAI-compatible batch endpoints, (5) Handle large-scale inference workloads that don't require immediate responses, (6) Use tool calling or structured outputs in batches, (7) Automatically batch API calls with autobatcher.
---

# Doubleword Batch Inference

Process multiple AI inference requests asynchronously using the Doubleword batch API with high throughput and low cost.

## Prerequisites

Before submitting batches, you need:
1. **Doubleword Account** - Sign up at https://app.doubleword.ai/
2. **API Key** - Create one in the API Keys section of your dashboard
3. **Account Credits** - Add credits to process requests (see pricing below)

## When to Use Batches

Batches are ideal for:
- Multiple independent requests that can run simultaneously
- Workloads that don't require immediate responses
- Large volumes that would exceed rate limits if sent individually
- Cost-sensitive workloads (24h window = 50-60% cheaper than realtime)
- Tool calling and structured output generation at scale

## Available Models & Pricing

Pricing is per 1 million tokens (input / output):

**Qwen3-VL-30B-A3B-Instruct-FP8** (mid-size):
- Realtime SLA: $0.16 / $0.80
- 1-hour SLA: $0.07 / $0.30 (56% cheaper)
- 24-hour SLA: $0.05 / $0.20 (69% cheaper)

**Qwen3-VL-235B-A22B-Instruct-FP8** (flagship):
- Realtime SLA: $0.60 / $1.20
- 1-hour SLA: $0.15 / $0.55 (75% cheaper)
- 24-hour SLA: $0.10 / $0.40 (83% cheaper)
- Supports up to 262K total tokens, 16K new tokens per request

**Cost estimation:** Upload files to the Doubleword Console to preview expenses before submitting.

## Quick Start

Two ways to submit batches:

**Via API:**
1. Create JSONL file with requests
2. Upload file to get file ID
3. Create batch using file ID
4. Poll status until complete
5. Download results from output_file_id

**Via Web Console:**
1. Navigate to Batches section at https://app.doubleword.ai/
2. Upload JSONL file
3. Configure batch settings (model, completion window)
4. Monitor progress in real-time dashboard
5. Download results when ready

## Workflow

### Step 1: Create Batch Request File

Create a `.jsonl` file where each line contains a complete, valid JSON object with no line breaks within the object:

```json
{"custom_id": "req-1", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "anthropic/claude-3-5-sonnet", "messages": [{"role": "user", "content": "What is 2+2?"}]}}
{"custom_id": "req-2", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "anthropic/claude-3-5-sonnet", "messages": [{"role": "user", "content": "What is the capital of France?"}]}}
```

**Required fields per line:**
- `custom_id`: Unique identifier (max 64 chars) - use descriptive IDs like `"user-123-question-5"` for easier result mapping
- `method`: Always `"POST"`
- `url`: API endpoint - `"/v1/chat/completions"` or `"/v1/embeddings"`
- `body`: Standard API request with `model` and `messages`

**Optional body parameters:**
- `temperature`: 0-2 (default: 1.0)
- `max_tokens`: Maximum response tokens
- `top_p`: Nucleus sampling parameter
- `stop`: Stop sequences
- `tools`: Tool definitions for tool calling (see Tool Calling section)
- `response_format`: JSON schema for structured outputs (see Structured Outputs section)

**File requirements:**
- Max size: 200MB
- Format: JSONL only (JSON Lines - newline-delimited JSON)
- Each line must be valid JSON with no internal line breaks
- No duplicate `custom_id` values
- Split large batches into multiple files if needed

**Common pitfalls:**
- Line breaks within JSON objects (will cause parsing errors)
- Invalid JSON syntax
- Duplicate `custom_id` values

**Helper script:**
Use `scripts/create_batch_file.py` to generate JSONL files programmatically:

```bash
python scripts/create_batch_file.py output.jsonl
```

Modify the script's `requests` list to generate your specific batch requests.

### Step 2: Upload File

**Via API:**
```bash
curl https://api.doubleword.ai/v1/files \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY" \
  -F purpose="batch" \
  -F file="@batch_requests.jsonl"
```

**Via Console:**
Upload through the Batches section at https://app.doubleword.ai/

Response contains `id` field - save this file ID for next step.

### Step 3: Create Batch

**Via API:**
```bash
curl https://api.doubleword.ai/v1/batches \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "input_file_id": "file-abc123",
    "endpoint": "/v1/chat/completions",
    "completion_window": "24h"
  }'
```

**Via Console:**
Configure batch settings in the web interface.

**Parameters:**
- `input_file_id`: File ID from upload step
- `endpoint`: API endpoint (`"/v1/chat/completions"` or `"/v1/embeddings"`)
- `completion_window`: Choose based on urgency and budget:
  - `"24h"`: Best pricing, results within 24 hours (typically faster)
  - `"1h"`: 50% price premium, results within 1 hour (typically faster)
  - Realtime: Limited capacity, highest cost (batch service optimized for async)

Response contains batch `id` - save this for status polling.

**Before submitting, verify:**
- You have access to the specified model
- Your API key is active
- You have sufficient account credits

### Step 4: Poll Status

**Via API:**
```bash
curl https://api.doubleword.ai/v1/batches/batch-xyz789 \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY"
```

**Via Console:**
Monitor real-time progress in the Batches dashboard.

**Status progression:**
1. `validating` - Checking input file format
2. `in_progress` - Processing requests
3. `completed` - All requests finished

**Other statuses:**
- `failed` - Batch failed (check `error_file_id`)
- `expired` - Batch timed out
- `cancelling`/`cancelled` - Batch cancelled

**Response includes:**
- `output_file_id` - Download results here
- `error_file_id` - Failed requests (if any)
- `request_counts` - Total/completed/failed counts

**Polling frequency:** Check every 30-60 seconds during processing.

**Early access:** Results available via `output_file_id` before batch fully completes - check `X-Incomplete` header.

### Step 5: Download Results

**Via API:**
```bash
curl https://api.doubleword.ai/v1/files/file-output123/content \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY" \
  > results.jsonl
```

**Via Console:**
Download results directly from the Batches dashboard.

**Response headers:**
- `X-Incomplete: true` - Batch still processing, more results coming
- `X-Last-Line: 45` - Resume point for partial downloads

**Output format (each line):**
```json
{
  "id": "batch-req-abc",
  "custom_id": "request-1",
  "response": {
    "status_code": 200,
    "body": {
      "id": "chatcmpl-xyz",
      "choices": [{
        "message": {
          "role": "assistant",
          "content": "The answer is 4."
        }
      }]
    }
  }
}
```

**Download errors (if any):**
```bash
curl https://api.doubleword.ai/v1/files/file-error123/content \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY" \
  > errors.jsonl
```

**Error format (each line):**
```json
{
  "id": "batch-req-def",
  "custom_id": "request-2",
  "error": {
    "code": "invalid_request",
    "message": "Missing required parameter"
  }
}
```

## Tool Calling in Batches

Tool calling (function calling) enables models to intelligently select and use external tools. Doubleword maintains full OpenAI compatibility.

**Example batch request with tools:**
```json
{
  "custom_id": "tool-req-1",
  "method": "POST",
  "url": "/v1/chat/completions",
  "body": {
    "model": "anthropic/claude-3-5-sonnet",
    "messages": [{"role": "user", "content": "What's the weather in Paris?"}],
    "tools": [{
      "type": "function",
      "function": {
        "name": "get_weather",
        "description": "Get current weather for a location",
        "parameters": {
          "type": "object",
          "properties": {
            "location": {"type": "string"}
          },
          "required": ["location"]
        }
      }
    }]
  }
}
```

**Use cases:**
- Agents that interact with APIs at scale
- Fetching real-time information for multiple queries
- Executing actions through standardized tool definitions

## Structured Outputs in Batches

Structured outputs guarantee that model responses conform to your JSON Schema, eliminating issues with missing fields or invalid enum values.

**Example batch request with structured output:**
```json
{
  "custom_id": "structured-req-1",
  "method": "POST",
  "url": "/v1/chat/completions",
  "body": {
    "model": "anthropic/claude-3-5-sonnet",
    "messages": [{"role": "user", "content": "Extract key info from: John Doe, 30 years old, lives in NYC"}],
    "response_format": {
      "type": "json_schema",
      "json_schema": {
        "name": "person_info",
        "schema": {
          "type": "object",
          "properties": {
            "name": {"type": "string"},
            "age": {"type": "integer"},
            "city": {"type": "string"}
          },
          "required": ["name", "age", "city"]
        }
      }
    }
  }
}
```

**Benefits:**
- Guaranteed schema compliance
- No missing required keys
- No hallucinated enum values
- Seamless OpenAI compatibility

## autobatcher: Automatic Batching

autobatcher is a Python client that automatically converts individual API calls into batched requests, reducing costs without code changes.

**Installation:**
```bash
pip install autobatcher
```

**How it works:**
1. **Collection Phase**: Requests accumulate during a time window (default: 1 second) or until batch size threshold
2. **Batch Submission**: Collected requests are submitted together
3. **Result Polling**: System monitors for completed responses
4. **Transparent Response**: Your code receives standard ChatCompletion responses

**Key benefit:** Significant cost reduction through automatic batching while writing normal async code using the familiar OpenAI interface.

**Documentation:** https://github.com/doublewordai/autobatcher

## Additional Operations

### List All Batches

**Via API:**
```bash
curl https://api.doubleword.ai/v1/batches?limit=10 \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY"
```

**Via Console:**
View all batches in the dashboard.

### Cancel Batch

**Via API:**
```bash
curl https://api.doubleword.ai/v1/batches/batch-xyz789/cancel \
  -X POST \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY"
```

**Via Console:**
Click cancel in the batch details view.

**Notes:**
- Unprocessed requests are cancelled
- Already-processed results remain downloadable
- Only charged for completed work
- Cannot cancel completed batches

## Common Patterns

### Processing Results

Parse JSONL output line-by-line:

```python
import json

with open('results.jsonl') as f:
    for line in f:
        result = json.loads(line)
        custom_id = result['custom_id']
        content = result['response']['body']['choices'][0]['message']['content']
        print(f"{custom_id}: {content}")
```

### Handling Partial Results

Check for incomplete batches and resume:

```python
import requests

response = requests.get(
    'https://api.doubleword.ai/v1/files/file-output123/content',
    headers={'Authorization': f'Bearer {api_key}'}
)

if response.headers.get('X-Incomplete') == 'true':
    last_line = int(response.headers.get('X-Last-Line', 0))
    print(f"Batch incomplete. Processed {last_line} requests so far.")
    # Continue polling and download again later
```

### Retry Failed Requests

Extract failed requests from error file and resubmit:

```python
import json

failed_ids = []
with open('errors.jsonl') as f:
    for line in f:
        error = json.loads(line)
        failed_ids.append(error['custom_id'])

print(f"Failed requests: {failed_ids}")
# Create new batch with only failed requests
```

### Processing Tool Calls

Handle tool call responses:

```python
import json

with open('results.jsonl') as f:
    for line in f:
        result = json.loads(line)
        message = result['response']['body']['choices'][0]['message']

        if message.get('tool_calls'):
            for tool_call in message['tool_calls']:
                print(f"Tool: {tool_call['function']['name']}")
                print(f"Args: {tool_call['function']['arguments']}")
```

## Best Practices

1. **Descriptive custom_ids**: Include context in IDs for easier result mapping
   - Good: `"user-123-question-5"`, `"dataset-A-row-42"`
   - Bad: `"1"`, `"req1"`

2. **Validate JSONL locally**: Ensure each line is valid JSON with no internal line breaks before upload

3. **No duplicate IDs**: Each `custom_id` must be unique within the batch

4. **Split large files**: Keep under 200MB limit by splitting into multiple batches

5. **Choose appropriate window**: Use `24h` for cost savings (50-83% cheaper), `1h` only when time-sensitive

6. **Handle errors gracefully**: Always check `error_file_id` and retry failed requests

7. **Monitor request_counts**: Track progress via `completed`/`total` ratio

8. **Save file IDs**: Store batch_id, input_file_id, output_file_id for later retrieval

9. **Use cost estimator**: Preview expenses in console before submitting large batches

10. **Consider autobatcher**: For ongoing workloads, use autobatcher to automatically batch individual API calls

## Reference Documentation

For complete API details, see:
- **API Reference**: `references/api_reference.md` - Full endpoint documentation and schemas
- **Getting Started Guide**: `references/getting_started.md` - Detailed setup and account management
- **Pricing Details**: `references/pricing.md` - Model costs and SLA comparison

## [Additional Markdown]

### references/api_reference.md

# Doubleword Batch API Reference

## Base URL

```
https://api.doubleword.ai/v1
```

## Authentication

Use API key in `Authorization` header:

```
Authorization: Bearer YOUR_API_KEY
```

## Endpoints

### 1. Upload File

**POST** `/v1/files`

Upload a JSONL batch file.

**Request:**
- Content-Type: `multipart/form-data`
- Body:
  - `file`: The JSONL file
  - `purpose`: Must be `"batch"`

**Response:**
```json
{
  "id": "file-abc123",
  "object": "file",
  "bytes": 120000,
  "created_at": 1234567890,
  "filename": "batch_requests.jsonl",
  "purpose": "batch"
}
```

**Limits:**
- Max file size: 200MB
- Format: JSONL only

### 2. Create Batch

**POST** `/v1/batches`

Create a batch job from an uploaded file.

**Request:**
```json
{
  "input_file_id": "file-abc123",
  "endpoint": "/v1/chat/completions",
  "completion_window": "24h"
}
```

**Parameters:**
- `input_file_id` (required): File ID from upload endpoint
- `endpoint` (required): API endpoint, typically `/v1/chat/completions`
- `completion_window` (required): `"24h"` (better pricing) or `"1h"` (faster)

**Response:**
```json
{
  "id": "batch-xyz789",
  "object": "batch",
  "endpoint": "/v1/chat/completions",
  "input_file_id": "file-abc123",
  "completion_window": "24h",
  "status": "validating",
  "created_at": 1234567890
}
```

### 3. Get Batch Status

**GET** `/v1/batches/{batch_id}`

Check status and progress of a batch.

**Response:**
```json
{
  "id": "batch-xyz789",
  "object": "batch",
  "endpoint": "/v1/chat/completions",
  "input_file_id": "file-abc123",
  "completion_window": "24h",
  "status": "in_progress",
  "output_file_id": "file-output123",
  "error_file_id": "file-error123",
  "created_at": 1234567890,
  "completed_at": null,
  "request_counts": {
    "total": 100,
    "completed": 45,
    "failed": 2
  }
}
```

**Status values:**
- `validating`: Checking input file format
- `in_progress`: Processing requests
- `completed`: All requests finished
- `failed`: Batch failed (check error_file_id)
- `expired`: Batch expired without completion
- `cancelling`: Cancellation in progress
- `cancelled`: Batch cancelled

### 4. List Batches

**GET** `/v1/batches?limit=10`

List all batches.

**Query Parameters:**
- `limit`: Number of batches to return (default: 20)
- `after`: Cursor for pagination

**Response:**
```json
{
  "object": "list",
  "data": [
    { /* batch object */ },
    { /* batch object */ }
  ],
  "has_more": false
}
```

### 5. Cancel Batch

**POST** `/v1/batches/{batch_id}/cancel`

Cancel a running batch.

**Response:**
```json
{
  "id": "batch-xyz789",
  "status": "cancelling",
  ...
}
```

**Notes:**
- Unprocessed requests are cancelled
- Already-processed results remain available
- Cannot cancel completed batches

### 6. Retrieve Results

**GET** `/v1/files/{file_id}/content`

Download batch results (output or error file).

**Response:**
- Content-Type: `application/jsonl`
- Body: JSONL file with results

**Response Headers:**
- `X-Incomplete: true` - Batch still processing, more results coming
- `X-Last-Line: 45` - Resume point for partial downloads

**Output Format:**
Each line contains:
```json
{
  "id": "batch-req-abc",
  "custom_id": "request-1",
  "response": {
    "status_code": 200,
    "body": {
      "id": "chatcmpl-xyz",
      "choices": [
        {
          "message": {
            "role": "assistant",
            "content": "Response text here"
          }
        }
      ]
    }
  }
}
```

**Error Format:**
Each line contains:
```json
{
  "id": "batch-req-def",
  "custom_id": "request-2",
  "error": {
    "code": "invalid_request",
    "message": "Error description"
  }
}
```

## JSONL Request Format

Each line must be valid JSON:

```json
{
  "custom_id": "request-1",
  "method": "POST",
  "url": "/v1/chat/completions",
  "body": {
    "model": "anthropic/claude-3-5-sonnet",
    "messages": [
      {"role": "user", "content": "Your prompt here"}
    ],
    "temperature": 1.0,
    "max_tokens": 4096
  }
}
```

**Required fields:**
- `custom_id`: Unique string (max 64 chars)
- `method`: Always `"POST"`
- `url`: API endpoint path
- `body`: Standard API request parameters

**Body parameters:**
- `model` (required): Model identifier
- `messages` (required): Chat messages array
- `temperature` (optional): 0-2, default 1.0
- `max_tokens` (optional): Max response tokens
- `top_p` (optional): Nucleus sampling
- `stop` (optional): Stop sequences
- `stream` (optional): Must be false for batches

## Rate Limits & Pricing

**Completion windows:**
- `24h`: Better pricing, results within 24 hours
- `1h`: 50% price premium, results within 1 hour

**File limits:**
- Max file size: 200MB
- Split large batches into multiple files if needed

## Best Practices

1. **Use descriptive custom_ids**: Include metadata for easier result mapping
   ```
   "custom_id": "user-123-question-5"
   ```

2. **Split large files**: Keep files under 200MB
3. **Poll status efficiently**: Check every 30-60 seconds during processing
4. **Handle partial results**: Results available before batch completes
5. **Check error_file_id**: Review failed requests for debugging
6. **Set appropriate completion_window**: Use 24h unless time-sensitive
7. **Validate JSONL locally**: Ensure each line is valid JSON before upload

### references/getting_started.md

# Getting Started with Doubleword Batch API

Complete guide to account setup and submitting your first batch.

## Prerequisites

Before you can submit batches, you need three things:

### 1. Doubleword Account

Sign up at https://app.doubleword.ai/ to create your account.

The Doubleword Console provides:
- Web-based batch submission interface
- Real-time batch monitoring dashboard
- Cost estimation tool (upload files to preview expenses)
- API key management
- Credit management and billing

### 2. API Key

**Creating an API Key:**

1. Log into your Doubleword Console at https://app.doubleword.ai/
2. Navigate to the API Keys section
3. Click to create a new API key
4. Copy and securely store your key - it won't be shown again
5. Use this key in the `Authorization: Bearer YOUR_API_KEY` header for all API requests

**Best practices:**
- Store API keys securely (environment variables, secrets manager)
- Never commit API keys to version control
- Rotate keys periodically for security
- Create separate keys for different environments (dev, staging, prod)

### 3. Account Credits

You need credits in your account to process batch requests. Charges are based on token usage.

**Adding Credits:**

Detailed information about adding credits is available in the Doubleword Console's billing section. Navigate to the account settings to add credits to your account.

**Credit Usage:**
- Charges are calculated based on actual token usage (input + output tokens)
- You're only charged for completed requests
- Cancelled requests are not charged
- Failed requests are not charged
- View remaining credits in your dashboard

## Submission Methods

You can submit and manage batches in two ways:

### Method 1: API (Programmatic)

Use HTTP requests to automate batch workflows:

```bash
# 1. Upload file
curl https://api.doubleword.ai/v1/files \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY" \
  -F purpose="batch" \
  -F file="@batch_requests.jsonl"

# 2. Create batch
curl https://api.doubleword.ai/v1/batches \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "input_file_id": "file-abc123",
    "endpoint": "/v1/chat/completions",
    "completion_window": "24h"
  }'

# 3. Check status
curl https://api.doubleword.ai/v1/batches/batch-xyz789 \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY"

# 4. Download results
curl https://api.doubleword.ai/v1/files/file-output123/content \
  -H "Authorization: Bearer $DOUBLEWORD_API_KEY" \
  > results.jsonl
```

**Best for:**
- Automated workflows
- Integration with existing systems
- Programmatic batch generation
- CI/CD pipelines

### Method 2: Web Console (Interactive)

Use the web interface for manual batch management:

1. Navigate to https://app.doubleword.ai/
2. Go to the Batches section
3. Upload your JSONL file
4. Configure batch settings (model, completion window, metadata)
5. Monitor progress in real-time dashboard
6. Download results when complete

**Best for:**
- One-off batch submissions
- Cost estimation before submission
- Visual monitoring of batch progress
- Quick testing and experimentation
- Users unfamiliar with APIs

## OpenAI Compatibility

Doubleword maintains full OpenAI compatibility. If you're familiar with OpenAI's Batch API, you can use the same:

- JSONL file format
- API request structure
- Tool calling specifications
- Structured output format (JSON Schema)
- Response format

**Migration from OpenAI:**

Simply change your base URL from OpenAI to Doubleword:

```python
# OpenAI
base_url = "https://api.openai.com/v1"

# Doubleword
base_url = "https://api.doubleword.ai/v1"
```

All other code remains unchanged.

## Common Setup Issues

### Issue: "Unauthorized" or "Invalid API Key"

**Solutions:**
- Verify your API key is correct
- Check that you're using `Authorization: Bearer YOUR_API_KEY` header format
- Ensure the API key hasn't been deleted or rotated
- Create a new API key if needed

### Issue: "Insufficient Credits"

**Solutions:**
- Check your account balance in the Console
- Add more credits to your account
- Verify the estimated cost of your batch

### Issue: "Model Not Available"

**Solutions:**
- Check that you have access to the specified model
- Verify the model name is correct (e.g., `"anthropic/claude-3-5-sonnet"`)
- Contact support if you need access to specific models

### Issue: "File Upload Failed" or "File Too Large"

**Solutions:**
- Ensure file is under 200MB limit
- Split large batches into multiple files
- Verify JSONL format is correct (no line breaks within JSON objects)
- Check for invalid JSON syntax

### Issue: Batch Stuck in "Validating"

**Solutions:**
- Check JSONL file format - each line must be valid JSON
- Ensure no duplicate `custom_id` values
- Verify all required fields are present (`custom_id`, `method`, `url`, `body`)
- Check error_file_id for validation errors

## Next Steps

Once setup is complete:

1. **Test with small batch**: Start with 5-10 requests to validate your workflow
2. **Use cost estimator**: Upload files to preview expenses before large batches
3. **Set up monitoring**: Decide whether to use API polling or Console dashboard
4. **Consider autobatcher**: For ongoing workloads, explore the autobatcher Python client for automatic batching
5. **Review pricing**: Choose appropriate completion windows based on urgency and budget

## Support Resources

- **Documentation**: https://docs.doubleword.ai/batches
- **GitHub**: https://github.com/doublewordai
- **Dashboard**: https://app.doubleword.ai/
- **Get Support**: Available through the documentation site

### references/pricing.md

# Doubleword Batch API Pricing

Complete pricing details for models and service level agreements.

## Pricing Model

Doubleword charges based on **token usage**, with separate pricing for input and output tokens. Prices are quoted per 1 million tokens (1M tokens).

**Cost Calculation:**
```
Total Cost = (Input Tokens / 1,000,000 × Input Price) + (Output Tokens / 1,000,000 × Output Price)
```

## Available Models

### Qwen3-VL-30B-A3B-Instruct-FP8 (Mid-Size Model)

A balanced model suitable for most batch inference workloads.

| SLA | Input (per 1M tokens) | Output (per 1M tokens) | Savings vs Realtime |
|-----|----------------------|------------------------|---------------------|
| Realtime | $0.16 | $0.80 | Baseline |
| 1-hour | $0.07 | $0.30 | 56% cheaper (input)<br>63% cheaper (output) |
| 24-hour | $0.05 | $0.20 | 69% cheaper (input)<br>75% cheaper (output) |

**Specifications:**
- 30B active parameters
- 3B active parameters in MoE routing
- FP8 quantization for efficient inference
- Suitable for general-purpose tasks

### Qwen3-VL-235B-A22B-Instruct-FP8 (Flagship Model)

The most capable model with extended context support.

| SLA | Input (per 1M tokens) | Output (per 1M tokens) | Savings vs Realtime |
|-----|----------------------|------------------------|---------------------|
| Realtime | $0.60 | $1.20 | Baseline |
| 1-hour | $0.15 | $0.55 | 75% cheaper (input)<br>54% cheaper (output) |
| 24-hour | $0.10 | $0.40 | 83% cheaper (input)<br>67% cheaper (output) |

**Specifications:**
- 235B active parameters
- 22B active parameters in MoE routing
- FP8 quantization for efficient inference
- **Up to 262,144 total tokens** (262K context window)
- **Up to 16,384 new tokens per request** (16K output)
- Ideal for extended processing tasks, large documents, and complex reasoning

## Service Level Agreements (SLAs)

### Realtime SLA

**When to use:**
- Immediate results required
- Interactive applications
- User-facing requests

**Characteristics:**
- Highest cost per token
- Limited capacity (batch service optimized for async)
- Results typically available in seconds to minutes
- Not recommended for batch workloads

### 1-Hour SLA

**When to use:**
- Time-sensitive batch processing
- Results needed within the hour
- Balance between cost and speed

**Characteristics:**
- 50-75% cheaper than realtime (depending on model)
- Results within 1 hour (typically faster)
- Suitable for workflows with moderate urgency

### 24-Hour SLA (Recommended for Batches)

**When to use:**
- Cost-sensitive workloads
- Large-scale batch processing
- Overnight or background jobs
- When immediate results aren't required

**Characteristics:**
- 67-83% cheaper than realtime (depending on model and token type)
- Results within 24 hours (typically much faster)
- Best value for batch processing
- Recommended default for most batch use cases

**Important Note:** SLAs represent maximum processing times. Actual completion typically occurs much faster than the stated guarantee, especially for smaller batches.

## Cost Optimization Strategies

### 1. Choose Appropriate SLA

The single biggest cost optimization is choosing the right completion window:

```
Example: 1M input tokens + 1M output tokens on Qwen3-VL-235B
- Realtime:  $0.60 + $1.20 = $1.80
- 1-hour:    $0.15 + $0.55 = $0.70 (61% savings)
- 24-hour:   $0.10 + $0.40 = $0.50 (72% savings)
```

**Recommendation:** Default to 24h SLA unless you have specific time requirements.

### 2. Use Cost Estimator

Before submitting large batches:
1. Navigate to the Doubleword Console at https://app.doubleword.ai/
2. Go to the Batches section
3. Upload your JSONL file
4. Use the cost estimation tool to preview expenses
5. Adjust completion window based on budget

### 3. Optimize Token Usage

**Input tokens:**
- Remove unnecessary context from prompts
- Use clear, concise instructions
- Avoid repetitive information across requests

**Output tokens:**
- Set appropriate `max_tokens` limits
- Use structured outputs to constrain response length
- Request specific formats (bullet points vs paragraphs)

### 4. Choose Right Model

**Use Qwen3-VL-30B when:**
- Tasks don't require extended context
- General-purpose inference
- Cost is primary concern
- 30B parameters sufficient for task complexity

**Use Qwen3-VL-235B when:**
- Extended context required (up to 262K tokens)
- Long output generation needed (up to 16K tokens)
- Complex reasoning tasks
- Highest quality results required

### 5. Batch Size Optimization

Larger batches don't cost more per token, but consider:
- Split very large batches to stay under 200MB file limit
- Test with small batches first to validate cost estimates
- Monitor `request_counts` to identify and retry only failed requests

### 6. Use autobatcher for Ongoing Workloads

For continuous API usage, the autobatcher Python client automatically batches individual requests:
- Reduces per-token costs by converting to batch pricing
- No code changes required
- Transparent batching with configurable collection windows

Install: `pip install autobatcher`

## Billing and Credits

### How Credits Work

1. **Add Credits**: Purchase credits through the Doubleword Console
2. **Credit Deduction**: Credits are deducted as batches complete based on actual token usage
3. **Failed Requests**: Not charged (only successful completions)
4. **Cancelled Requests**: Not charged (only processed requests)
5. **View Balance**: Check remaining credits in dashboard

### Cost Visibility

**Before submission:**
- Use cost estimation tool in Console
- Calculate manually: `(input_tokens / 1M × input_price) + (output_tokens / 1M × output_price)`

**During processing:**
- Monitor `request_counts` in batch status to estimate partial costs
- Track completed requests vs total requests

**After completion:**
- View actual costs in Console billing section
- Download output file to verify token counts in responses

## Example Cost Calculations

### Example 1: Research Paper Summarization

**Task:** Summarize 100 research papers

**Assumptions:**
- Model: Qwen3-VL-235B (needs extended context)
- Input: 150K tokens per paper (full paper text)
- Output: 2K tokens per summary
- Completion window: 24h

**Calculation:**
```
Input cost:  (100 × 150,000 / 1,000,000) × $0.10 = $1.50
Output cost: (100 × 2,000 / 1,000,000) × $0.40 = $0.08
Total: $1.58
```

**Savings with 24h vs Realtime:** $9.12 (85% cheaper)

### Example 2: Customer Support Ticket Classification

**Task:** Classify 10,000 support tickets

**Assumptions:**
- Model: Qwen3-VL-30B (sufficient for classification)
- Input: 500 tokens per ticket
- Output: 50 tokens per classification
- Completion window: 24h

**Calculation:**
```
Input cost:  (10,000 × 500 / 1,000,000) × $0.05 = $0.25
Output cost: (10,000 × 50 / 1,000,000) × $0.20 = $0.10
Total: $0.35
```

**Savings with 24h vs Realtime:** $4.65 (93% cheaper)

### Example 3: Data Extraction at Scale

**Task:** Extract structured data from 1,000 documents

**Assumptions:**
- Model: Qwen3-VL-30B
- Input: 5K tokens per document
- Output: 1K tokens per extraction (structured JSON)
- Completion window: 1h (time-sensitive)

**Calculation:**
```
Input cost:  (1,000 × 5,000 / 1,000,000) × $0.07 = $0.35
Output cost: (1,000 × 1,000 / 1,000,000) × $0.30 = $0.30
Total: $0.65
```

**Savings with 1h vs Realtime:** $4.35 (87% cheaper)

## Pricing Comparison: Realtime vs Batch

For the same workload (1M input + 1M output tokens):

| Model | Realtime | 1-hour | 24-hour | Max Savings |
|-------|----------|--------|---------|-------------|
| Qwen3-VL-30B | $0.96 | $0.37 | $0.25 | 74% |
| Qwen3-VL-235B | $1.80 | $0.70 | $0.50 | 72% |

**Key Insight:** Batch processing with 24h SLA offers 72-74% cost savings compared to realtime, with minimal impact on actual completion time for most workloads.

## Frequently Asked Questions

**Q: Am I charged for failed requests?**
A: No, you're only charged for successfully completed requests.

**Q: What happens if I cancel a batch mid-processing?**
A: You're only charged for requests that completed before cancellation. Unprocessed requests are not charged.

**Q: Can I get a refund if my batch completes faster than the SLA?**
A: No, pricing is based on the SLA chosen, not actual completion time. However, faster completion is a benefit, not a penalty.

**Q: Do I need to pay upfront?**
A: Yes, you need account credits before submitting batches. Credits are deducted as batches complete.

**Q: Is there a minimum batch size?**
A: No minimum. However, very small batches may be more efficiently processed through realtime API.

**Q: Are there volume discounts?**
A: Contact Doubleword support for enterprise pricing and volume discounts.

## Support

For pricing questions or enterprise inquiries:
- Documentation: https://docs.doubleword.ai/batches
- Console: https://app.doubleword.ai/
- Support: Available through documentation site


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pjb157",
  "slug": "doubleword",
  "displayName": "Doubleword API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769547140805,
    "commit": "https://github.com/clawdbot/skills/commit/4e33f7c4cf2078360ead26962a72a65e0cb7941d"
  },
  "history": []
}
```

### scripts/create_batch_file.py

```python
#!/usr/bin/env python3
"""
Create a batch request JSONL file for Doubleword API.

Usage:
    python create_batch_file.py output.jsonl

The script reads requests from stdin (JSON array) or can be modified to
accept other input formats.
"""

import json
import sys
from typing import List, Dict, Any


def create_batch_request(
    custom_id: str,
    model: str,
    messages: List[Dict[str, str]],
    temperature: float = 1.0,
    max_tokens: int | None = None,
    **kwargs: Any
) -> Dict[str, Any]:
    """
    Create a single batch request object.

    Args:
        custom_id: Unique identifier for this request (max 64 characters)
        model: Model name to use
        messages: List of message dicts with 'role' and 'content'
        temperature: Sampling temperature (default: 1.0)
        max_tokens: Maximum tokens in response (optional)
        **kwargs: Additional API parameters

    Returns:
        Dict representing a single batch request line
    """
    body = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }

    if max_tokens is not None:
        body["max_tokens"] = max_tokens

    # Add any additional parameters
    body.update(kwargs)

    return {
        "custom_id": custom_id,
        "method": "POST",
        "url": "/v1/chat/completions",
        "body": body
    }


def write_batch_file(requests: List[Dict[str, Any]], output_path: str) -> None:
    """
    Write batch requests to JSONL file.

    Args:
        requests: List of batch request objects
        output_path: Path to output JSONL file
    """
    with open(output_path, 'w') as f:
        for request in requests:
            f.write(json.dumps(request) + '\n')


def main():
    if len(sys.argv) != 2:
        print("Usage: python create_batch_file.py output.jsonl", file=sys.stderr)
        sys.exit(1)

    output_path = sys.argv[1]

    # Example: Create sample batch requests
    requests = [
        create_batch_request(
            custom_id="request-1",
            model="anthropic/claude-3-5-sonnet",
            messages=[
                {"role": "user", "content": "What is the capital of France?"}
            ]
        ),
        create_batch_request(
            custom_id="request-2",
            model="anthropic/claude-3-5-sonnet",
            messages=[
                {"role": "user", "content": "Explain quantum computing in one sentence."}
            ],
            max_tokens=100
        ),
    ]

    write_batch_file(requests, output_path)
    print(f"Created batch file: {output_path} with {len(requests)} requests")


if __name__ == "__main__":
    main()
```

