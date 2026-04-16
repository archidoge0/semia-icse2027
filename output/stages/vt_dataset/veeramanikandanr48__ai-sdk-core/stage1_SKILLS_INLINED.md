---
name: ai-sdk-core
description: |
  Build backend AI with Vercel AI SDK v6 stable. Covers Output API (replaces generateObject/streamObject), speech synthesis, transcription, embeddings, MCP tools with security guidance. Includes v4→v5 migration and 15 error solutions with workarounds.

  Use when: implementing AI SDK v5/v6, migrating versions, troubleshooting AI_APICallError, Workers startup issues, Output API errors, Gemini caching issues, Anthropic tool errors, MCP tools, or stream resumption failures.
user-invocable: true
---

# AI SDK Core

Backend AI with Vercel AI SDK v5 and v6.

**Installation:**
```bash
npm install ai @ai-sdk/openai @ai-sdk/anthropic @ai-sdk/google zod
```

---

## AI SDK 6 (Stable - January 2026)

**Status:** Stable
**Latest:** ai@6.0.26 (Jan 2026)

### BREAKING: Output API Replaces generateObject/streamObject

⚠️ **CRITICAL**: `generateObject()` and `streamObject()` are **DEPRECATED** and will be removed in a future version. Use the new Output API instead.

**Before (v5 - DEPRECATED):**
```typescript
// ❌ DEPRECATED - will be removed
import { generateObject } from 'ai';

const result = await generateObject({
  model: openai('gpt-5'),
  schema: z.object({ name: z.string(), age: z.number() }),
  prompt: 'Generate a person',
});
```

**After (v6 - USE THIS):**
```typescript
// ✅ NEW OUTPUT API
import { generateText, Output } from 'ai';

const result = await generateText({
  model: openai('gpt-5'),
  output: Output.object({ schema: z.object({ name: z.string(), age: z.number() }) }),
  prompt: 'Generate a person',
});

// Access the typed object
console.log(result.object); // { name: "Alice", age: 30 }
```

### Output Types

```typescript
import { generateText, Output } from 'ai';

// Object with Zod schema
output: Output.object({ schema: myZodSchema })

// Array of typed objects
output: Output.array({ schema: personSchema })

// Enum/choice from options
output: Output.choice({ choices: ['positive', 'negative', 'neutral'] })

// Plain text (explicit)
output: Output.text()

// Unstructured JSON (no schema validation)
output: Output.json()
```

### Streaming with Output API

```typescript
import { streamText, Output } from 'ai';

const result = streamText({
  model: openai('gpt-5'),
  output: Output.object({ schema: personSchema }),
  prompt: 'Generate a person',
});

// Stream partial objects
for await (const partialObject of result.objectStream) {
  console.log(partialObject); // { name: "Ali..." } -> { name: "Alice", age: ... }
}

// Get final object
const finalObject = await result.object;
```

### v6 New Features

**1. Agent Abstraction**
Unified interface for building agents with `ToolLoopAgent` class:
- Full control over execution flow, tool loops, and state management
- Replaces manual tool calling orchestration

**2. Tool Execution Approval (Human-in-the-Loop)**

Use selective approval for better UX. Not every tool call needs approval.

```typescript
tools: {
  payment: tool({
    // Dynamic approval based on input
    needsApproval: async ({ amount }) => amount > 1000,
    inputSchema: z.object({ amount: z.number() }),
    execute: async ({ amount }) => { /* process payment */ },
  }),

  readFile: tool({
    needsApproval: false, // Safe operations don't need approval
    inputSchema: z.object({ path: z.string() }),
    execute: async ({ path }) => fs.readFile(path),
  }),

  deleteFile: tool({
    needsApproval: true, // Destructive operations always need approval
    inputSchema: z.object({ path: z.string() }),
    execute: async ({ path }) => fs.unlink(path),
  }),
}
```

**Best Practices**:
- Use dynamic approval for operations where risk depends on parameters (e.g., payment amount)
- Always require approval for destructive operations (delete, modify, purchase)
- Don't require approval for safe read operations
- Add system instruction: "When a tool execution is not approved, do not retry it"
- Implement timeout for approval requests to prevent stuck states
- Store user preferences for repeat actions

**Sources**:
- [Next.js Human-in-the-Loop Guide](https://ai-sdk.dev/cookbook/next/human-in-the-loop)
- [Cloudflare Agents Human-in-the-Loop](https://developers.cloudflare.com/agents/guides/human-in-the-loop/)
- [Permit.io Best Practices](https://www.permit.io/blog/human-in-the-loop-for-ai-agents-best-practices-frameworks-use-cases-and-demo)

**3. Reranking for RAG**
```typescript
import { rerank } from 'ai';

const result = await rerank({
  model: cohere.reranker('rerank-v3.5'),
  query: 'user question',
  documents: searchResults,
  topK: 5,
});
```

**4. MCP Tools (Model Context Protocol)**

⚠️ **SECURITY WARNING**: MCP tools have significant production risks. See security section below.

```typescript
import { experimental_createMCPClient } from 'ai';

const mcpClient = await experimental_createMCPClient({
  transport: { type: 'stdio', command: 'npx', args: ['-y', '@modelcontextprotocol/server-filesystem'] },
});

const tools = await mcpClient.tools();

const result = await generateText({
  model: openai('gpt-5'),
  tools,
  prompt: 'List files in the current directory',
});
```

**Known Issue**: MCP tools may not execute in streaming mode ([Vercel Community Discussion](https://community.vercel.com/t/question-how-to-properly-pass-mcp-tools-to-backend-using-ai-sdk-uis-usechat/29714)). Use `generateText()` instead of `streamText()` for MCP tools.

**MCP Security Considerations**

⚠️ **CRITICAL**: Dynamic MCP tools in production have security risks:

**Risks**:
- Tool definitions become part of your agent's prompt
- Can change unexpectedly without warning
- Compromised MCP server can inject malicious prompts
- New tools can escalate user privileges (e.g., adding delete to read-only server)

**Solution - Use Static Tool Generation**:

```typescript
// ❌ RISKY: Dynamic tools change without your control
const mcpClient = await experimental_createMCPClient({ /* ... */ });
const tools = await mcpClient.tools(); // Can change anytime!

// ✅ SAFE: Generate static, versioned tool definitions
// Step 1: Install mcp-to-ai-sdk
npm install -g mcp-to-ai-sdk

// Step 2: Generate static tools (one-time, version controlled)
npx mcp-to-ai-sdk generate stdio 'npx -y @modelcontextprotocol/server-filesystem'

// Step 3: Import static tools
import { tools } from './generated-mcp-tools';

const result = await generateText({
  model: openai('gpt-5'),
  tools, // Static, reviewed, versioned
  prompt: 'Use tools',
});
```

**Best Practice**: Generate static tools, review them, commit to version control, and only update intentionally.

**Source**: [Vercel Blog: MCP Security](https://vercel.com/blog/generate-static-ai-sdk-tools-from-mcp-servers-with-mcp-to-ai-sdk)

**5. Language Model Middleware**
```typescript
import { wrapLanguageModel, extractReasoningMiddleware } from 'ai';

const wrappedModel = wrapLanguageModel({
  model: anthropic('claude-sonnet-4-5-20250929'),
  middleware: extractReasoningMiddleware({ tagName: 'think' }),
});

// Reasoning extracted automatically from <think>...</think> tags
```

**6. Telemetry (OpenTelemetry)**
```typescript
const result = await generateText({
  model: openai('gpt-5'),
  prompt: 'Hello',
  experimental_telemetry: {
    isEnabled: true,
    functionId: 'my-chat-function',
    metadata: { userId: '123' },
    recordInputs: true,
    recordOutputs: true,
  },
});
```

**Official Docs:** https://ai-sdk.dev/docs

---

## Latest AI Models (2025-2026)

### OpenAI

**GPT-5.2** (Dec 2025):
- 400k context window, 128k output tokens
- Enhanced reasoning capabilities
- Available in API platform

**GPT-5.1** (Nov 2025):
- Improved speed and efficiency over GPT-5
- "Warmer" and more intelligent responses

**GPT-5** (Aug 2025):
- 45% less hallucination than GPT-4o
- State-of-the-art in math, coding, visual perception

**o3 Reasoning Models** (Dec 2025):
- o3, o3-pro, o3-mini - Advanced reasoning
- o4-mini - Fast reasoning

```typescript
import { openai } from '@ai-sdk/openai';
const gpt52 = openai('gpt-5.2');
const gpt51 = openai('gpt-5.1');
const gpt5 = openai('gpt-5');
const o3 = openai('o3');
const o3mini = openai('o3-mini');
```

### Anthropic

**Claude 4 Family** (May-Oct 2025):
- **Opus 4** (May 22): Best for complex reasoning, $15/$75 per million tokens
- **Sonnet 4** (May 22): Balanced performance, $3/$15 per million tokens
- **Opus 4.1** (Aug 5): Enhanced agentic tasks, real-world coding
- **Sonnet 4.5** (Sept 29): Most capable for coding, agents, computer use
- **Haiku 4.5** (Oct 15): Small, fast, low-latency model

```typescript
import { anthropic } from '@ai-sdk/anthropic';
const sonnet45 = anthropic('claude-sonnet-4-5-20250929');  // Latest
const opus41 = anthropic('claude-opus-4-1-20250805');
const haiku45 = anthropic('claude-haiku-4-5-20251015');
```

### Google

**Gemini 2.5 Family** (Mar-Sept 2025):
- **Pro** (March 2025): Most intelligent, #1 on LMArena at launch
- **Pro Deep Think** (May 2025): Enhanced reasoning mode
- **Flash** (May 2025): Fast, cost-effective
- **Flash-Lite** (Sept 2025): Updated efficiency

```typescript
import { google } from '@ai-sdk/google';
const pro = google('gemini-2.5-pro');
const flash = google('gemini-2.5-flash');
const lite = google('gemini-2.5-flash-lite');
```

---

## Core Functions

### Text Generation

**generateText()** - Text completion with tools
**streamText()** - Real-time streaming

### Structured Output (v6 Output API)

**Output.object()** - Typed objects with Zod schema (replaces generateObject)
**Output.array()** - Typed arrays
**Output.choice()** - Enum selection
**Output.json()** - Unstructured JSON

See "AI SDK 6" section above for usage examples.

### Multi-Modal Capabilities

#### Speech Synthesis (Text-to-Speech)

```typescript
import { experimental_generateSpeech as generateSpeech } from 'ai';
import { openai } from '@ai-sdk/openai';

const result = await generateSpeech({
  model: openai.speech('tts-1-hd'),
  voice: 'alloy',
  text: 'Hello, how can I help you today?',
});

// result.audio is an ArrayBuffer containing the audio
const audioBuffer = result.audio;
```

**Supported Providers:**
- OpenAI: tts-1, tts-1-hd, gpt-4o-mini-tts
- ElevenLabs: eleven_multilingual_v2, eleven_turbo_v2
- LMNT, Hume

#### Transcription (Speech-to-Text)

```typescript
import { experimental_transcribe as transcribe } from 'ai';
import { openai } from '@ai-sdk/openai';

const result = await transcribe({
  model: openai.transcription('whisper-1'),
  audio: audioFile, // File, Blob, ArrayBuffer, or URL
});

console.log(result.text); // Transcribed text
console.log(result.segments); // Timestamped segments
```

**Supported Providers:**
- OpenAI: whisper-1
- ElevenLabs, Deepgram, AssemblyAI, Groq, Rev.ai

#### Image Generation

```typescript
import { generateImage } from 'ai';
import { openai } from '@ai-sdk/openai';

const result = await generateImage({
  model: openai.image('dall-e-3'),
  prompt: 'A futuristic city at sunset',
  size: '1024x1024',
  n: 1,
});

// result.images is an array of generated images
const imageUrl = result.images[0].url;
const imageBase64 = result.images[0].base64;
```

**Supported Providers:**
- OpenAI: dall-e-2, dall-e-3
- Google: imagen-3.0
- Fal AI, Black Forest Labs (Flux), Luma AI, Replicate

#### Embeddings

```typescript
import { embed, embedMany, cosineSimilarity } from 'ai';
import { openai } from '@ai-sdk/openai';

// Single embedding
const result = await embed({
  model: openai.embedding('text-embedding-3-small'),
  value: 'Hello world',
});
console.log(result.embedding); // number[]

// Multiple embeddings (parallel processing)
const results = await embedMany({
  model: openai.embedding('text-embedding-3-small'),
  values: ['Hello', 'World', 'AI'],
  maxParallelCalls: 5, // Parallel processing
});

// Compare similarity
const similarity = cosineSimilarity(
  results.embeddings[0],
  results.embeddings[1]
);
console.log(`Similarity: ${similarity}`); // 0.0 to 1.0
```

**Supported Providers:**
- OpenAI: text-embedding-3-small, text-embedding-3-large
- Google: text-embedding-004
- Cohere, Voyage AI, Mistral, Amazon Bedrock

#### Multi-Modal Prompts (Files, Images, PDFs)

```typescript
import { generateText } from 'ai';
import { google } from '@ai-sdk/google';

const result = await generateText({
  model: google('gemini-2.5-pro'),
  messages: [{
    role: 'user',
    content: [
      { type: 'text', text: 'Summarize this document' },
      { type: 'file', data: pdfBuffer, mimeType: 'application/pdf' },
    ],
  }],
});

// Or with images
const result = await generateText({
  model: openai('gpt-5'),
  messages: [{
    role: 'user',
    content: [
      { type: 'text', text: 'What is in this image?' },
      { type: 'image', image: imageBuffer },
    ],
  }],
});
```

See official docs for full API: https://ai-sdk.dev/docs/ai-sdk-core

---

## v5 Stream Response Methods

When returning streaming responses from an API, use the correct method:

| Method | Output Format | Use Case |
|--------|---------------|----------|
| `toTextStreamResponse()` | Plain text chunks | Simple text streaming |
| `toUIMessageStreamResponse()` | SSE with JSON events | **Chat UIs** (text-start, text-delta, text-end, finish) |

**For chat widgets and UIs, always use `toUIMessageStreamResponse()`:**

```typescript
const result = streamText({
  model: workersai('@cf/qwen/qwen3-30b-a3b-fp8'),
  messages,
  system: 'You are helpful.',
});

// ✅ For chat UIs - returns SSE with JSON events
return result.toUIMessageStreamResponse({
  headers: { 'Access-Control-Allow-Origin': '*' },
});

// ❌ For simple text - returns plain text chunks only
return result.toTextStreamResponse();
```

**Note:** `toDataStreamResponse()` does NOT exist in AI SDK v5 (common misconception).

---

## workers-ai-provider Version Compatibility

**IMPORTANT:** `workers-ai-provider@2.x` requires AI SDK v5, NOT v4.

```bash
# ✅ Correct - AI SDK v5 with workers-ai-provider v2
npm install ai@^5.0.0 workers-ai-provider@^2.0.0 zod@^3.25.0

# ❌ Wrong - AI SDK v4 causes error
npm install ai@^4.0.0 workers-ai-provider@^2.0.0
# Error: "AI SDK 4 only supports models that implement specification version v1"
```

**Zod Version:** AI SDK v5 requires `zod@^3.25.0` or later for `zod/v3` and `zod/v4` exports. Older versions (3.22.x) cause build errors: "Could not resolve zod/v4".

---

## Cloudflare Workers Startup Fix

**Problem:** AI SDK v5 + Zod causes >270ms startup time (exceeds Workers 400ms limit).

**Solution:**
```typescript
// ❌ BAD: Top-level imports cause startup overhead
import { createWorkersAI } from 'workers-ai-provider';
const workersai = createWorkersAI({ binding: env.AI });

// ✅ GOOD: Lazy initialization inside handler
app.post('/chat', async (c) => {
  const { createWorkersAI } = await import('workers-ai-provider');
  const workersai = createWorkersAI({ binding: c.env.AI });
  // ...
});
```

**Additional:**
- Minimize top-level Zod schemas
- Move complex schemas into route handlers
- Monitor startup time with Wrangler

---

## v5 Tool Calling Changes

**Breaking Changes:**
- `parameters` → `inputSchema` (Zod schema)
- Tool properties: `args` → `input`, `result` → `output`
- `ToolExecutionError` removed (now `tool-error` content parts)
- `maxSteps` parameter removed → Use `stopWhen(stepCountIs(n))`

**New in v5:**
- Dynamic tools (add tools at runtime based on context)
- Agent class (multi-step execution with tools)

---

## Critical v4→v5 Migration

AI SDK v5 introduced extensive breaking changes. If migrating from v4, follow this guide.

### Breaking Changes Overview

1. **Parameter Renames**
   - `maxTokens` → `maxOutputTokens`
   - `providerMetadata` → `providerOptions`

2. **Tool Definitions**
   - `parameters` → `inputSchema`
   - Tool properties: `args` → `input`, `result` → `output`

3. **Message Types**
   - `CoreMessage` → `ModelMessage`
   - `Message` → `UIMessage`
   - `convertToCoreMessages` → `convertToModelMessages`

4. **Tool Error Handling**
   - `ToolExecutionError` class removed
   - Now `tool-error` content parts
   - Enables automated retry

5. **Multi-Step Execution**
   - `maxSteps` → `stopWhen`
   - Use `stepCountIs()` or `hasToolCall()`

6. **Message Structure**
   - Simple `content` string → `parts` array
   - Parts: text, file, reasoning, tool-call, tool-result

7. **Streaming Architecture**
   - Single chunk → start/delta/end lifecycle
   - Unique IDs for concurrent streams

8. **Tool Streaming**
   - Enabled by default
   - `toolCallStreaming` option removed

9. **Package Reorganization**
   - `ai/rsc` → `@ai-sdk/rsc`
   - `ai/react` → `@ai-sdk/react`
   - `LangChainAdapter` → `@ai-sdk/langchain`

### Migration Examples

**Before (v4):**
```typescript
import { generateText } from 'ai';

const result = await generateText({
  model: openai.chat('gpt-4-turbo'),
  maxTokens: 500,
  providerMetadata: { openai: { user: 'user-123' } },
  tools: {
    weather: {
      description: 'Get weather',
      parameters: z.object({ location: z.string() }),
      execute: async (args) => { /* args.location */ },
    },
  },
  maxSteps: 5,
});
```

**After (v5):**
```typescript
import { generateText, tool, stopWhen, stepCountIs } from 'ai';

const result = await generateText({
  model: openai('gpt-4-turbo'),
  maxOutputTokens: 500,
  providerOptions: { openai: { user: 'user-123' } },
  tools: {
    weather: tool({
      description: 'Get weather',
      inputSchema: z.object({ location: z.string() }),
      execute: async ({ location }) => { /* input.location */ },
    }),
  },
  stopWhen: stepCountIs(5),
});
```

### Migration Checklist

- [ ] Update all `maxTokens` to `maxOutputTokens`
- [ ] Update `providerMetadata` to `providerOptions`
- [ ] Convert tool `parameters` to `inputSchema`
- [ ] Update tool execute functions: `args` → `input`
- [ ] Replace `maxSteps` with `stopWhen(stepCountIs(n))`
- [ ] Update message types: `CoreMessage` → `ModelMessage`
- [ ] Remove `ToolExecutionError` handling
- [ ] Update package imports (`ai/rsc` → `@ai-sdk/rsc`)
- [ ] Test streaming behavior (architecture changed)
- [ ] Update TypeScript types

### Automated Migration

AI SDK provides a migration tool:

```bash
npx ai migrate
```

This will update most breaking changes automatically. Review changes carefully.

**Official Migration Guide:**
https://ai-sdk.dev/docs/migration-guides/migration-guide-5-0

---

## Top 15 Errors & Solutions

### 1. AI_APICallError

**Cause:** API request failed (network, auth, rate limit).

**Solution:**
```typescript
import { AI_APICallError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-4-turbo'),
    prompt: 'Hello',
  });
} catch (error) {
  if (error instanceof AI_APICallError) {
    console.error('API call failed:', error.message);
    console.error('Status code:', error.statusCode);
    console.error('Response:', error.responseBody);

    // Check common causes
    if (error.statusCode === 401) {
      // Invalid API key
    } else if (error.statusCode === 429) {
      // Rate limit - implement backoff
    } else if (error.statusCode >= 500) {
      // Provider issue - retry
    }
  }
}
```

**Prevention:**
- Validate API keys at startup
- Implement retry logic with exponential backoff
- Monitor rate limits
- Handle network errors gracefully

---

### 2. AI_NoObjectGeneratedError

**Cause:** Model didn't generate valid object matching schema.

**Solution:**
```typescript
import { AI_NoObjectGeneratedError } from 'ai';

try {
  const result = await generateObject({
    model: openai('gpt-4-turbo'),
    schema: z.object({ /* complex schema */ }),
    prompt: 'Generate data',
  });
} catch (error) {
  if (error instanceof AI_NoObjectGeneratedError) {
    console.error('No valid object generated');

    // Solutions:
    // 1. Simplify schema
    // 2. Add more context to prompt
    // 3. Provide examples in prompt
    // 4. Try different model (gpt-5 or claude-sonnet-4-5 for complex objects)
  }
}
```

**Prevention:**
- Start with simple schemas, add complexity incrementally
- Include examples in prompt: "Generate a person like: { name: 'Alice', age: 30 }"
- Use GPT-4 for complex structured output
- Test schemas with sample data first

---

### 3. Worker Startup Limit (270ms+)

**Cause:** AI SDK v5 + Zod initialization overhead in Cloudflare Workers exceeds startup limits.

**Solution:**
```typescript
// BAD: Top-level imports cause startup overhead
import { createWorkersAI } from 'workers-ai-provider';
import { complexSchema } from './schemas';

const workersai = createWorkersAI({ binding: env.AI });

// GOOD: Lazy initialization inside handler
export default {
  async fetch(request, env) {
    const { createWorkersAI } = await import('workers-ai-provider');
    const workersai = createWorkersAI({ binding: env.AI });

    // Use workersai here
  }
}
```

**Prevention:**
- Move AI SDK imports inside route handlers
- Minimize top-level Zod schemas
- Monitor Worker startup time (must be <400ms)
- Use Wrangler's startup time reporting

**GitHub Issue:** Search for "Workers startup limit" in Vercel AI SDK issues

---

### 4. streamText Fails Silently

**Cause:** Stream errors can be swallowed by `createDataStreamResponse`.

**Status:** ✅ **RESOLVED** - Fixed in ai@4.1.22 (February 2025)

**Solution (Recommended):**
```typescript
// Use the onError callback (added in v4.1.22)
const stream = streamText({
  model: openai('gpt-4-turbo'),
  prompt: 'Hello',
  onError({ error }) {
    console.error('Stream error:', error);
    // Custom error logging and handling
  },
});

// Stream safely
for await (const chunk of stream.textStream) {
  process.stdout.write(chunk);
}
```

**Alternative (Manual try-catch):**
```typescript
// Fallback if not using onError callback
try {
  const stream = streamText({
    model: openai('gpt-4-turbo'),
    prompt: 'Hello',
  });

  for await (const chunk of stream.textStream) {
    process.stdout.write(chunk);
  }
} catch (error) {
  console.error('Stream error:', error);
}
```

**Prevention:**
- **Use `onError` callback** for proper error capture (recommended)
- Implement server-side error monitoring
- Test stream error handling explicitly
- Always log on server side in production

**GitHub Issue:** #4726 (RESOLVED)

---

### 5. AI_LoadAPIKeyError

**Cause:** Missing or invalid API key.

**Solution:**
```typescript
import { AI_LoadAPIKeyError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-4-turbo'),
    prompt: 'Hello',
  });
} catch (error) {
  if (error instanceof AI_LoadAPIKeyError) {
    console.error('API key error:', error.message);

    // Check:
    // 1. .env file exists and loaded
    // 2. Correct env variable name (OPENAI_API_KEY)
    // 3. Key format is valid (starts with sk-)
  }
}
```

**Prevention:**
- Validate API keys at application startup
- Use environment variable validation (e.g., zod)
- Provide clear error messages in development
- Document required environment variables

---

### 6. AI_InvalidArgumentError

**Cause:** Invalid parameters passed to function.

**Solution:**
```typescript
import { AI_InvalidArgumentError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-4-turbo'),
    maxOutputTokens: -1,  // Invalid!
    prompt: 'Hello',
  });
} catch (error) {
  if (error instanceof AI_InvalidArgumentError) {
    console.error('Invalid argument:', error.message);
    // Check parameter types and values
  }
}
```

**Prevention:**
- Use TypeScript for type checking
- Validate inputs before calling AI SDK functions
- Read function signatures carefully
- Check official docs for parameter constraints

---

### 7. AI_NoContentGeneratedError

**Cause:** Model generated no content (safety filters, etc.).

**Solution:**
```typescript
import { AI_NoContentGeneratedError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-4-turbo'),
    prompt: 'Some prompt',
  });
} catch (error) {
  if (error instanceof AI_NoContentGeneratedError) {
    console.error('No content generated');

    // Possible causes:
    // 1. Safety filters blocked output
    // 2. Prompt triggered content policy
    // 3. Model configuration issue

    // Handle gracefully:
    return { text: 'Unable to generate response. Please try different input.' };
  }
}
```

**Prevention:**
- Sanitize user inputs
- Avoid prompts that may trigger safety filters
- Have fallback messaging
- Log occurrences for analysis

---

### 8. AI_TypeValidationError

**Cause:** Zod schema validation failed on generated output.

**Solution:**
```typescript
import { AI_TypeValidationError } from 'ai';

try {
  const result = await generateObject({
    model: openai('gpt-4-turbo'),
    schema: z.object({
      age: z.number().min(0).max(120),  // Strict validation
    }),
    prompt: 'Generate person',
  });
} catch (error) {
  if (error instanceof AI_TypeValidationError) {
    console.error('Validation failed:', error.message);

    // Solutions:
    // 1. Relax schema constraints
    // 2. Add more guidance in prompt
    // 3. Use .optional() for unreliable fields
  }
}
```

**Prevention:**
- Start with lenient schemas, tighten gradually
- Use `.optional()` for fields that may not always be present
- Add validation hints in field descriptions
- Test with various prompts

---

### 9. AI_RetryError

**Cause:** All retry attempts failed.

**Solution:**
```typescript
import { AI_RetryError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-4-turbo'),
    prompt: 'Hello',
    maxRetries: 3,  // Default is 2
  });
} catch (error) {
  if (error instanceof AI_RetryError) {
    console.error('All retries failed');
    console.error('Last error:', error.lastError);

    // Check root cause:
    // - Persistent network issue
    // - Provider outage
    // - Invalid configuration
  }
}
```

**Prevention:**
- Investigate root cause of failures
- Adjust retry configuration if needed
- Implement circuit breaker pattern for provider outages
- Have fallback providers

---

### 10. Rate Limiting Errors

**Cause:** Exceeded provider rate limits (RPM/TPM).

**Solution:**
```typescript
// Implement exponential backoff
async function generateWithBackoff(prompt: string, retries = 3) {
  for (let i = 0; i < retries; i++) {
    try {
      return await generateText({
        model: openai('gpt-4-turbo'),
        prompt,
      });
    } catch (error) {
      if (error instanceof AI_APICallError && error.statusCode === 429) {
        const delay = Math.pow(2, i) * 1000;  // Exponential backoff
        console.log(`Rate limited, waiting ${delay}ms`);
        await new Promise(resolve => setTimeout(resolve, delay));
      } else {
        throw error;
      }
    }
  }
  throw new Error('Rate limit retries exhausted');
}
```

**Prevention:**
- Monitor rate limit headers
- Queue requests to stay under limits
- Upgrade provider tier if needed
- Implement request throttling

---

### 11. TypeScript Performance with Zod

**Cause:** Complex Zod schemas slow down TypeScript type checking.

**Solution:**
```typescript
// Instead of deeply nested schemas at top level:
// const complexSchema = z.object({ /* 100+ fields */ });

// Define inside functions or use type assertions:
function generateData() {
  const schema = z.object({ /* complex schema */ });
  return generateObject({ model: openai('gpt-4-turbo'), schema, prompt: '...' });
}

// Or use z.lazy() for recursive schemas:
type Category = { name: string; subcategories?: Category[] };
const CategorySchema: z.ZodType<Category> = z.lazy(() =>
  z.object({
    name: z.string(),
    subcategories: z.array(CategorySchema).optional(),
  })
);
```

**Prevention:**
- Avoid top-level complex schemas
- Use `z.lazy()` for recursive types
- Split large schemas into smaller ones
- Use type assertions where appropriate

**Official Docs:**
https://ai-sdk.dev/docs/troubleshooting/common-issues/slow-type-checking

---

### 12. Invalid JSON Response (Provider-Specific)

**Cause:** Some models occasionally return invalid JSON.

**Solution:**
```typescript
// Use built-in retry and mode selection
const result = await generateObject({
  model: openai('gpt-4-turbo'),
  schema: mySchema,
  prompt: 'Generate data',
  mode: 'json',  // Force JSON mode (supported by GPT-4)
  maxRetries: 3,  // Retry on invalid JSON
});

// Or catch and retry manually:
try {
  const result = await generateObject({
    model: openai('gpt-4-turbo'),
    schema: mySchema,
    prompt: 'Generate data',
  });
} catch (error) {
  // Retry with different model
  const result = await generateObject({
    model: openai('gpt-4-turbo'),
    schema: mySchema,
    prompt: 'Generate data',
  });
}
```

**Prevention:**
- Use `mode: 'json'` when available
- Prefer GPT-4 for structured output
- Implement retry logic
- Validate responses

**GitHub Issue:** #4302 (Imagen 3.0 Invalid JSON)

---

### 13. Gemini Implicit Caching Fails with Tools

**Error**: No error, but higher API costs due to disabled caching
**Cause**: Google Gemini 3 Flash's cost-saving implicit caching doesn't work when any tools are defined, even if never used.
**Source**: [GitHub Issue #11513](https://github.com/vercel/ai/issues/11513)

**Why It Happens**: Gemini API disables caching when tools are present in the request, regardless of whether they're invoked.

**Prevention**:
```typescript
// Conditionally add tools only when needed
const needsTools = await analyzePrompt(userInput);

const result = await generateText({
  model: google('gemini-3-flash'),
  tools: needsTools ? { weather: weatherTool } : undefined,
  prompt: userInput,
});
```

**Impact**: High - Can significantly increase API costs for repeated context

---

### 14. Anthropic Tool Error Results Cause JSON Parse Crash

**Error**: `SyntaxError: "[object Object]" is not valid JSON`
**Cause**: Anthropic provider built-in tools (web_fetch, etc.) return error objects that SDK tries to JSON.parse
**Source**: [GitHub Issue #11856](https://github.com/vercel/ai/issues/11856)

**Why It Happens**: When Anthropic built-in tools fail (e.g., url_not_allowed), they return error objects. AI SDK incorrectly tries to parse these as JSON strings.

**Prevention**:
```typescript
try {
  const result = await generateText({
    model: anthropic('claude-sonnet-4-5-20250929'),
    tools: { web_fetch: { type: 'anthropic_defined', name: 'web_fetch' } },
    prompt: userPrompt,
  });
} catch (error) {
  if (error.message.includes('is not valid JSON')) {
    // Tool returned error result, handle gracefully
    console.error('Tool execution failed - likely blocked URL or permission issue');
    // Retry without tool or use custom tool
  }
  throw error;
}
```

**Impact**: High - Production crashes when using Anthropic built-in tools

---

### 15. Tool-Result in Assistant Message (Anthropic)

**Error**: Anthropic API error - `tool-result` in assistant message not allowed
**Cause**: Server-executed tools incorrectly place `tool-result` parts in assistant messages
**Source**: [GitHub Issue #11855](https://github.com/vercel/ai/issues/11855)

**Why It Happens**: When using server-executed tools (tools where `execute` runs on server, not sent to model), the AI SDK incorrectly includes `tool-result` parts in the assistant message. Anthropic expects tool-result only in user messages.

**Prevention**:
```typescript
// Workaround: Filter messages before sending
const filteredMessages = messages.map(msg => {
  if (msg.role === 'assistant') {
    return {
      ...msg,
      content: msg.content.filter(part => part.type !== 'tool-result'),
    };
  }
  return msg;
});

const result = await generateText({
  model: anthropic('claude-sonnet-4-5-20250929'),
  tools: { database: databaseTool },
  messages: filteredMessages,
  prompt: 'Get user data',
});
```

**Impact**: High - Breaks server-executed tool pattern with Anthropic provider

**Status**: Known issue, PR #11854 submitted

---

**More Errors:** https://ai-sdk.dev/docs/reference/ai-sdk-errors (31 total)

---

## Known Issues & Limitations

### useChat Stale Closures with Memoized Options

**Issue**: When using `useChat` with memoized options (common for performance), the `onData` and `onFinish` callbacks have stale closures and don't see updated state variables.

**Source**: [GitHub Issue #11686](https://github.com/vercel/ai/issues/11686)

**Reproduction**:
```typescript
const [count, setCount] = useState(0);

const chatOptions = useMemo(() => ({
  onFinish: (message) => {
    console.log('Count:', count); // ALWAYS 0, never updates!
  },
}), []); // Empty deps = stale closure

const { messages, append } = useChat(chatOptions);
```

**Workaround 1 - Don't Memoize Callbacks**:
```typescript
const { messages, append } = useChat({
  onFinish: (message) => {
    console.log('Count:', count); // Now sees current count
  },
});
```

**Workaround 2 - Use useRef**:
```typescript
const countRef = useRef(count);
useEffect(() => { countRef.current = count; }, [count]);

const chatOptions = useMemo(() => ({
  onFinish: (message) => {
    console.log('Count:', countRef.current); // Always current
  },
}), []);
```

**Full Repro**: https://github.com/alechoey/ai-sdk-stale-ondata-repro

---

### Stream Resumption Fails on Tab Switch

**Issue**: When users switch browser tabs or background the app during an AI stream, the stream does not resume when they return. The connection is lost and does not automatically reconnect.

**Source**: [GitHub Issue #11865](https://github.com/vercel/ai/issues/11865)

**Impact**: High - Major UX issue for long-running streams

**Workaround 1 - Implement onError Handler**:
```typescript
const { messages, append, reload } = useChat({
  api: '/api/chat',
  onError: (error) => {
    if (error.message.includes('stream') || error.message.includes('aborted')) {
      // Attempt to reload last message
      reload();
    }
  },
});
```

**Workaround 2 - Detect Visibility Change**:
```typescript
useEffect(() => {
  const handleVisibilityChange = () => {
    if (document.visibilityState === 'visible') {
      // Check if stream was interrupted
      const lastMessage = messages[messages.length - 1];
      if (lastMessage?.role === 'assistant' && !lastMessage.content) {
        reload();
      }
    }
  };

  document.addEventListener('visibilitychange', handleVisibilityChange);
  return () => document.removeEventListener('visibilitychange', handleVisibilityChange);
}, [messages, reload]);
```

**Status**: Known limitation, no auto-reconnection built-in

---

## When to Use This Skill

### Use ai-sdk-core when:

- Building backend AI features (server-side text generation)
- Implementing server-side text generation (Node.js, Workers, Next.js)
- Creating structured AI outputs (JSON, forms, data extraction)
- Building AI agents with tools (multi-step workflows)
- Integrating multiple AI providers (OpenAI, Anthropic, Google, Cloudflare)
- Migrating from AI SDK v4 to v5
- Encountering AI SDK errors (AI_APICallError, AI_NoObjectGeneratedError, etc.)
- Using AI in Cloudflare Workers (with workers-ai-provider)
- Using AI in Next.js Server Components/Actions
- Need consistent API across different LLM providers

### Don't use this skill when:

- Building React chat UIs (use **ai-sdk-ui** skill instead)
- Need frontend hooks like useChat (use **ai-sdk-ui** skill instead)
- Need advanced topics like embeddings or image generation (check official docs)
- Building native Cloudflare Workers AI apps without multi-provider (use **cloudflare-workers-ai** skill instead)
- Need Generative UI / RSC (see https://ai-sdk.dev/docs/ai-sdk-rsc)

---

## Versions

**AI SDK:**
- Stable: ai@6.0.26 (Jan 2026)
- ⚠️ **Skip v6.0.40** - Breaking streaming change (reverted in v6.0.41)
- Legacy v5: ai@5.0.117 (ai-v5 tag)
- Zod 3.x/4.x both supported

**Latest Models (2026):**
- OpenAI: GPT-5.2, GPT-5.1, GPT-5, o3, o3-mini, o4-mini
- Anthropic: Claude Sonnet 4.5, Opus 4.1, Haiku 4.5
- Google: Gemini 2.5 Pro/Flash/Lite

**Check Latest:**
```bash
npm view ai version
npm view ai dist-tags
```

---

## Official Docs

**Core:**
- AI SDK v6: https://ai-sdk.dev/docs
- AI SDK Core: https://ai-sdk.dev/docs/ai-sdk-core/overview
- Output API: https://ai-sdk.dev/docs/ai-sdk-core/generating-structured-data
- v4→v5 Migration: https://ai-sdk.dev/docs/migration-guides/migration-guide-5-0
- All Errors (31): https://ai-sdk.dev/docs/reference/ai-sdk-errors
- Providers (69+): https://ai-sdk.dev/providers/overview

**Multi-Modal:**
- Speech: https://ai-sdk.dev/docs/ai-sdk-core/speech
- Transcription: https://ai-sdk.dev/docs/ai-sdk-core/transcription
- Image Generation: https://ai-sdk.dev/docs/ai-sdk-core/image-generation
- Embeddings: https://ai-sdk.dev/docs/ai-sdk-core/embeddings

**GitHub:**
- Repository: https://github.com/vercel/ai
- Issues: https://github.com/vercel/ai/issues

---

**Last Updated:** 2026-01-20
**Skill Version:** 2.1.0
**Changes:** Added 3 new errors (Gemini caching, Anthropic tool errors, tool-result placement), MCP security guidance, tool approval best practices, React hooks edge cases, stream resumption workarounds
**AI SDK:** 6.0.26 stable (avoid v6.0.40)

## [Additional Markdown]

### README.md

# AI SDK Core

Backend AI with Vercel AI SDK v5/v6 - text generation, structured output, multi-modal (speech, transcription, image gen), embeddings, tools, and agents.

## Auto-Trigger Keywords

This skill should be discovered when working with:

### Primary Keywords (High Priority)
- ai sdk core, vercel ai sdk, ai sdk v5, ai sdk v6
- generateText, streamText, generate text ai
- Output.object, Output.array, Output.choice (v6)
- ai sdk node, ai sdk server, ai sdk backend
- zod ai schema, zod ai validation
- ai tools calling, ai agent class, agent with tools
- openai sdk, anthropic sdk, google gemini sdk
- multi-provider ai, ai provider switching

### v6 Output API Keywords (CRITICAL)
- Output API, Output.object, Output.array, Output.choice
- generateObject deprecated, streamObject deprecated
- ai sdk v6 migration, v6 breaking changes
- structured output v6, ai sdk structured data

### Multi-Modal Keywords
- ai sdk speech, generateSpeech, text to speech ai
- ai sdk transcription, transcribe audio, speech to text ai
- ai sdk image generation, generateImage, dall-e api
- ai sdk embeddings, embed, embedMany, cosineSimilarity
- multi-modal prompts, pdf ai, image ai, file ai

### Advanced Features Keywords
- ai sdk reranking, rerank documents, rag relevance
- ai sdk middleware, wrapLanguageModel, extractReasoningMiddleware
- ai sdk telemetry, opentelemetry ai, ai tracing
- ai sdk mcp, model context protocol, mcp tools
- tool approval, human in the loop ai, needsApproval

### Secondary Keywords (Medium Priority)
- ai streaming backend, stream ai responses
- ai server actions, nextjs ai server
- cloudflare workers ai sdk, workers-ai-provider
- ai sdk migration, v4 to v5 migration, v5 to v6 migration
- ai chat completion, llm text generation
- ai sdk typescript, typed ai responses
- stopWhen ai sdk, multi-step ai execution
- dynamic tools ai, runtime tools ai

### Error Keywords (Discovery on Errors)
- AI_APICallError, ai api call error
- AI_NoObjectGeneratedError, no object generated
- AI_LoadAPIKeyError, ai api key error
- AI_InvalidArgumentError, invalid argument ai
- AI_TypeValidationError, zod validation failed
- AI_RetryError, ai retry failed
- AI_NoSpeechGeneratedError, speech generation failed
- AI_NoTranscriptGeneratedError, transcription failed
- streamText fails silently, stream error swallowed
- worker startup limit ai sdk, 270ms startup
- ai rate limit, rate limiting ai
- maxTokens maxOutputTokens, v5 breaking changes
- providerMetadata providerOptions, tool inputSchema
- ToolExecutionError removed, tool-error parts

### Framework Keywords
- nextjs ai sdk, next.js server actions ai
- cloudflare workers ai integration
- node.js ai sdk, nodejs llm
- vercel ai deployment, serverless ai

### Provider Keywords
- openai integration, gpt-5 api, gpt-5.2 api, chatgpt api
- anthropic claude, claude api integration, claude 4 api
- google gemini api, gemini 2.5 integration
- cloudflare llama, workers ai llm
- elevenlabs ai sdk, deepgram ai sdk

## What This Skill Provides

- **v6 Output API**: Output.object/array/choice replaces deprecated generateObject/streamObject
- **Multi-Modal**: Speech synthesis, transcription, image generation, embeddings
- **Core Functions**: generateText, streamText with structured output
- **MCP Integration**: Model Context Protocol tools
- **Middleware**: Language model middleware patterns
- **Telemetry**: OpenTelemetry integration
- **Top Providers**: OpenAI, Anthropic, Google, Cloudflare, ElevenLabs, 60+ more
- **v4→v5 Migration**: Complete breaking changes guide
- **Top 12 Errors**: Common issues with solutions
- **Production Patterns**: Best practices for deployment

## Quick Links

- **Official Docs**: https://ai-sdk.dev/docs
- **Output API**: https://ai-sdk.dev/docs/ai-sdk-core/generating-structured-data
- **Multi-Modal**: https://ai-sdk.dev/docs/ai-sdk-core/speech
- **Migration Guide**: https://ai-sdk.dev/docs/migration-guides/migration-guide-5-0
- **Error Reference**: https://ai-sdk.dev/docs/reference/ai-sdk-errors
- **GitHub**: https://github.com/vercel/ai

## Installation

```bash
npm install ai @ai-sdk/openai @ai-sdk/anthropic @ai-sdk/google zod
```

## Usage

See `SKILL.md` for comprehensive documentation and examples.

## Version

- **Skill Version**: 2.0.0
- **AI SDK Version**: 6.1.0
- **Last Updated**: 2026-01-03

## Recent Updates (v2.0.0 - 2026-01-03)

- **BREAKING: Output API**: Added v6 Output.object/array/choice documentation (generateObject/streamObject deprecated)
- **Multi-Modal**: Added speech synthesis, transcription, image generation sections
- **Embeddings**: Added embed(), embedMany(), cosineSimilarity() with full examples
- **MCP Tools**: Added Model Context Protocol integration
- **Middleware**: Added wrapLanguageModel and extractReasoningMiddleware patterns
- **Telemetry**: Added OpenTelemetry integration
- **Models**: Added GPT-5.2, o3, o3-mini, o4-mini model references
- **Providers**: Updated to 69+ providers (was ~25)
- **Errors**: Updated to 31 error types (was 12 documented)

## Previous Updates (v1.2.0 - 2025-11-22)

- **v6 Beta**: Added AI SDK 6 beta features (Agent abstraction, tool approval, reranking)
- **Updated Models**: GPT-5.1, Claude Sonnet 4.5, Gemini 2.5 models

## License

MIT

### VERIFICATION_REPORT.md

# Skill Verification Report: ai-sdk-core

**Date**: 2025-10-29
**Verifier**: Claude Code (Sonnet 4.5)
**Standard**: claude-code-skill-standards.md
**Last Skill Update**: 2025-10-21 (38 days ago)

---

## Executive Summary

**Status**: ⚠️ **WARNING - Multiple Updates Needed**

**Issues Found**: 12 total
- **Critical**: 3 (Claude models outdated, model availability statements, Zod version)
- **Moderate**: 5 (package versions, fixed issue still documented)
- **Minor**: 4 (missing new features, documentation enhancements)

**Overall Assessment**: The skill's core API patterns and architecture are correct, but model information is significantly outdated (Claude 3.x → 4.x transition missed), and several package versions need updating. One documented issue (#4726) has been fixed but is still listed as active.

---

## Detailed Findings

### 1. YAML Frontmatter ✅ **PASS**

**Status**: Compliant with official standards

**Validation**:
- [x] YAML frontmatter present (lines 1-17)
- [x] `name` field present: "AI SDK Core" (matches directory)
- [x] `description` field comprehensive (3+ sentences, use cases, keywords)
- [x] Third-person voice used correctly
- [x] `license` field present: MIT
- [x] No non-standard frontmatter fields
- [x] Keywords comprehensive (technologies, errors, use cases)

**Notes**: Frontmatter is well-structured and follows all standards.

---

### 2. Package Versions ⚠️ **WARNING**

**Status**: Multiple packages outdated (not critical, but recommended to update)

| Package | Documented | Latest (npm) | Gap | Severity |
|---------|------------|--------------|-----|----------|
| `ai` | ^5.0.76 | **5.0.81** | +5 patches | LOW |
| `@ai-sdk/openai` | ^2.0.53 | **2.0.56** | +3 patches | LOW |
| `@ai-sdk/anthropic` | ^2.0.0 | **2.0.38** | +38 patches | MODERATE |
| `@ai-sdk/google` | ^2.0.0 | **2.0.24** | +24 patches | MODERATE |
| `workers-ai-provider` | ^2.0.0 | **2.0.0** | ✅ Current | ✅ |
| `zod` | ^3.23.8 | **4.1.12** | Major version | MODERATE |

**Findings**:

1. **ai (5.0.76 → 5.0.81)**: +5 patch versions
   - **Impact**: Minor bug fixes and improvements
   - **Breaking changes**: None (patch updates)
   - **Recommendation**: Update to latest

2. **@ai-sdk/anthropic (2.0.0 → 2.0.38)**: +38 patch versions (!!)
   - **Impact**: Significant bug fixes accumulated
   - **Breaking changes**: None (patch updates)
   - **Recommendation**: **Update immediately** (most outdated)

3. **@ai-sdk/google (2.0.0 → 2.0.24)**: +24 patch versions
   - **Impact**: Multiple bug fixes
   - **Breaking changes**: None (patch updates)
   - **Recommendation**: Update to latest

4. **zod (3.23.8 → 4.1.12)**: Major version jump
   - **Impact**: Zod 4.0 has breaking changes (error APIs, `.default()` behavior, `ZodError.errors` removed)
   - **AI SDK Compatibility**: AI SDK 5 officially supports both Zod 3 and Zod 4 (Zod 4 support added July 31, 2025)
   - **Vercel Recommendation**: Use Zod 4 for new projects
   - **Known Issues**: Some peer dependency warnings with `zod-to-json-schema` package
   - **Recommendation**: Document Zod 4 compatibility, keep examples compatible with both versions

**Sources**:
- npm registry (checked 2025-10-29)
- Vercel AI SDK 5 blog: https://vercel.com/blog/ai-sdk-5
- Zod v4 migration guide: https://zod.dev/v4/changelog
- AI SDK Zod 4 support: https://github.com/vercel/ai/issues/5682

---

### 3. Model Names ❌ **CRITICAL**

**Status**: Significant inaccuracies - Claude models are a full generation behind, availability statements outdated

#### Finding 3.1: Claude Models **MAJOR VERSION BEHIND** ❌

**Documented**:
```typescript
const sonnet = anthropic('claude-3-5-sonnet-20241022');  // OLD
const opus = anthropic('claude-3-opus-20240229');        // OLD
const haiku = anthropic('claude-3-haiku-20240307');      // OLD
```

**Current Reality**:
- **Claude Sonnet 4** released: May 22, 2025
- **Claude Opus 4** released: May 22, 2025
- **Claude Sonnet 4.5** released: September 29, 2025
- **Naming convention changed**: `claude-sonnet-4-5-20250929` (not `claude-3-5-sonnet-YYYYMMDD`)
- **Anthropic deprecated Claude 3.x models** to focus on Claude 4.x family

**Lines affected**: 71, 605-610, references throughout

**Severity**: **CRITICAL** - Users following this skill will use deprecated models

**Recommendation**:
1. Update all Claude model examples to Claude 4.x
2. Add Claude 3.x to legacy/migration section with deprecation warning
3. Document new naming convention

**Sources**:
- Anthropic Claude models: https://docs.claude.com/en/docs/about-claude/models/overview
- Claude Sonnet 4.5 announcement: https://www.anthropic.com/claude/sonnet

---

#### Finding 3.2: GPT-5 and Gemini 2.5 Availability ⚠️ **MODERATE**

**Documented**:
```typescript
const gpt5 = openai('gpt-5');  // If available (line 573)
const lite = google('gemini-2.5-flash-lite');  // If available (line 642)
```

**Current Reality**:
- **GPT-5**: Released August 7, 2025 (nearly 3 months ago)
  - Models available: `gpt-5`, `gpt-5-mini`, `gpt-5-nano`
  - Status: Generally available through OpenAI API
  - Default model in ChatGPT for all users

- **Gemini 2.5**: All models generally available
  - Gemini 2.5 Pro: GA since June 17, 2025
  - Gemini 2.5 Flash: GA since June 17, 2025
  - Gemini 2.5 Flash-Lite: GA since July 2025

**Lines affected**: 32, 573, 642

**Severity**: **MODERATE** - Not critical but creates confusion

**Recommendation**:
1. Remove "If available" comments
2. Update to "Currently available" or similar
3. Verify exact model identifiers with providers

**Sources**:
- OpenAI GPT-5: https://openai.com/index/introducing-gpt-5/
- Google Gemini 2.5: https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/

---

### 4. Documentation Accuracy ⚠️ **WARNING**

**Status**: Core patterns correct, but missing new features and has outdated information

#### Finding 4.1: Missing New Features (Minor)

**New AI SDK 5 Features Not Documented**:

1. **`onError` callback for streamText** (IMPORTANT!)
   - Added in ai@4.1.22 (now standard in v5)
   - Critical for proper error handling
   - Fixes the "silent failure" issue (#4726)
   - **Recommendation**: Add section on streamText error handling

   ```typescript
   streamText({
     model: openai('gpt-4'),
     prompt: 'Hello',
     onError({ error }) {
       console.error('Stream error:', error);
     }
   });
   ```

2. **`experimental_transform` for stream transformations**
   - Allows custom pipeline support (e.g., `smoothStream()`)
   - **Recommendation**: Add to advanced features or mention in "not covered"

3. **`sources` support**
   - Web references from providers like Perplexity/Google
   - **Recommendation**: Add to "Advanced Topics (Not Replicated in This Skill)"

4. **`fullStream` property**
   - Fine-grained event handling for tool calls and reasoning
   - Already mentioned briefly, but could be expanded

**Severity**: **LOW** - Core functionality documented correctly

**Recommendation**: Add section on new v5 features or update "Advanced Topics" list

---

#### Finding 4.2: Code Examples (Pass)

**Status**: All tested code patterns are valid for AI SDK 5.0.76+

**Validation**:
- [x] Function signatures correct (`generateText`, `streamText`, `generateObject`, `streamObject`)
- [x] Parameter names accurate (`maxOutputTokens`, `temperature`, `stopWhen`)
- [x] Tool calling patterns correct (`tool()` function, `inputSchema`)
- [x] Agent class usage correct
- [x] Error handling classes correct
- [x] TypeScript types valid

**Notes**: Core API documentation is accurate and production-ready.

---

### 5. Known Issues Accuracy ⚠️ **WARNING**

**Status**: One issue fixed but still documented as active, one correctly documented

#### Finding 5.1: Issue #4726 (streamText fails silently) - **FIXED BUT STILL DOCUMENTED** ⚠️

**Documented** (lines 1130-1161):
```typescript
// Add explicit error handling
const stream = streamText({
  model: openai('gpt-4'),
  prompt: 'Hello',
});

try {
  for await (const chunk of stream.textStream) {
    process.stdout.write(chunk);
  }
} catch (error) {
  console.error('Stream error:', error);
  // Check server logs - errors may not reach client
}

// GitHub Issue: #4726
```

**Actual Status**:
- **CLOSED**: February 6, 2025
- **Fixed in**: ai@4.1.22
- **Solution**: `onError` callback parameter added

**Impact**: Users may think this is still an unsolved issue when it's actually fixed

**Recommendation**:
1. Update to note issue was resolved
2. Show the `onError` callback as the preferred solution
3. Keep the manual try-catch as secondary approach
4. Update line: `// GitHub Issue: #4726 (RESOLVED in v4.1.22)`

**Source**: https://github.com/vercel/ai/issues/4726

---

#### Finding 5.2: Issue #4302 (Imagen 3.0 Invalid JSON) - **CORRECTLY DOCUMENTED** ✅

**Documented** (lines 1406-1445):
```typescript
// GitHub Issue: #4302 (Imagen 3.0 Invalid JSON)
```

**Actual Status**:
- **OPEN**: Reported January 7, 2025
- **Still unresolved**: Intermittent empty JSON responses from Vertex AI
- **Affects**: `@ai-sdk/google-vertex` version 2.0.13+

**Impact**: Correctly informs users of ongoing issue

**Status**: ✅ **ACCURATE** - No changes needed

**Source**: https://github.com/vercel/ai/issues/4302

---

### 6. Templates Functionality ✅ **NOT TESTED**

**Status**: Not tested in this verification (would require creating test project)

**Files to Test** (13 templates):
- `templates/generate-text-basic.ts`
- `templates/stream-text-chat.ts`
- `templates/generate-object-zod.ts`
- `templates/stream-object-zod.ts`
- `templates/tools-basic.ts`
- `templates/agent-with-tools.ts`
- `templates/multi-step-execution.ts`
- `templates/openai-setup.ts`
- `templates/anthropic-setup.ts`
- `templates/google-setup.ts`
- `templates/cloudflare-worker-integration.ts`
- `templates/nextjs-server-action.ts`
- `templates/package.json`

**Recommendation**: Test templates in Phase 3 verification (create test project with latest packages)

**Assumption**: Templates follow documented patterns, so likely work correctly (but need verification)

---

### 7. Standards Compliance ✅ **PASS**

**Status**: Fully compliant with Anthropic official standards

**Validation**:
- [x] Follows agent_skills_spec.md structure
- [x] Directory structure correct (`scripts/`, `references/`, `templates/`)
- [x] README.md has comprehensive auto-trigger keywords
- [x] Writing style: imperative instructions, third-person descriptions
- [x] No placeholder text (TODO, FIXME) found
- [x] Skill installed correctly in `~/.claude/skills/`

**Comparison**:
- Matches gold standard: `tailwind-v4-shadcn/`
- Follows repo standards: `claude-code-skill-standards.md`
- Example audit: `CLOUDFLARE_SKILLS_AUDIT.md` patterns

---

### 8. Metadata & Metrics ✅ **PASS**

**Status**: Well-documented and credible

**Validation**:
- [x] Production testing mentioned: "Production-ready backend AI"
- [x] Token efficiency: Implied by "13 templates, comprehensive docs"
- [x] Errors prevented: "Top 12 Errors" documented with solutions
- [x] Status: "Production Ready" (implicit, no beta/experimental warnings)
- [x] Last Updated: 2025-10-21 (38 days ago - reasonable)
- [x] Version tracking: Skill v1.0.0, AI SDK v5.0.76+

**Notes**:
- No explicit "N% token savings" metric (consider adding)
- "Errors prevented: 12" is clear
- Production evidence: Comprehensive documentation suggests real-world usage

---

### 9. Links & External Resources ⚠️ **NOT TESTED**

**Status**: Not tested in this verification (would require checking each URL)

**Links to Verify** (sample):
- https://ai-sdk.dev/docs/introduction
- https://ai-sdk.dev/docs/ai-sdk-core/overview
- https://github.com/vercel/ai
- https://vercel.com/blog/ai-sdk-5
- https://developers.cloudflare.com/workers-ai/
- [50+ more links in SKILL.md]

**Recommendation**: Automated link checker or manual spot-check in Phase 3

**Assumption**: Official Vercel/Anthropic/OpenAI/Google docs are stable

---

### 10. v4→v5 Migration Guide ✅ **PASS**

**Status**: Comprehensive and accurate

**Sections Reviewed**:
- Breaking changes overview (lines 908-1018)
- Migration examples (lines 954-990)
- Migration checklist (lines 993-1004)
- Automated migration tool mentioned (lines 1007-1017)

**Validation**:
- [x] Breaking changes match official guide
- [x] `maxTokens` → `maxOutputTokens` documented
- [x] `providerMetadata` → `providerOptions` documented
- [x] Tool API changes documented
- [x] `maxSteps` → `stopWhen` migration documented
- [x] Package reorganization noted

**Source**: https://ai-sdk.dev/docs/migration-guides/migration-guide-5-0

---

## Recommendations by Priority

### 🔴 Critical (Fix Immediately)

1. **Update Claude Model Names** (Finding 3.1)
   - Replace all Claude 3.x references with Claude 4.x
   - Document new naming convention: `claude-sonnet-4-5-YYYYMMDD`
   - Add deprecation warning for Claude 3.x models
   - **Files**: SKILL.md (lines 71, 605-610, examples throughout)

2. **Remove "If Available" for GPT-5 and Gemini 2.5** (Finding 3.2)
   - GPT-5 released August 7, 2025 (3 months ago)
   - Gemini 2.5 models GA since June-July 2025
   - **Files**: SKILL.md (lines 32, 573, 642)

3. **Update Anthropic Provider Package** (Finding 2)
   - `@ai-sdk/anthropic`: 2.0.0 → 2.0.38 (+38 patches!)
   - Most outdated package, likely includes Claude 4 support
   - **Files**: SKILL.md (line 1678), templates/package.json

---

### 🟡 Moderate (Update Soon)

4. **Update GitHub Issue #4726 Status** (Finding 5.1)
   - Mark as RESOLVED (closed Feb 6, 2025)
   - Document `onError` callback as the solution
   - **Files**: SKILL.md (lines 1130-1161)

5. **Update Package Versions** (Finding 2)
   - `ai`: 5.0.76 → 5.0.81
   - `@ai-sdk/openai`: 2.0.53 → 2.0.56
   - `@ai-sdk/google`: 2.0.0 → 2.0.24
   - **Files**: SKILL.md (lines 1673-1687), templates/package.json

6. **Document Zod 4 Compatibility** (Finding 2)
   - Add note that AI SDK 5 supports both Zod 3 and 4
   - Mention Zod 4 is recommended for new projects
   - Note potential peer dependency warnings
   - **Files**: SKILL.md (lines 1690-1695, dependencies section)

---

### 🟢 Minor (Nice to Have)

7. **Add `onError` Callback Documentation** (Finding 4.1)
   - Document the `onError` callback for streamText
   - Show as preferred error handling method
   - **Files**: SKILL.md (streamText section, error handling)

8. **Add "New in v5" Section** (Finding 4.1)
   - Document: `onError`, `experimental_transform`, `sources`, `fullStream`
   - Or add to "Advanced Topics (Not Replicated in This Skill)"

9. **Update "Last Verified" Date** (Metadata)
   - Change from 2025-10-21 to 2025-10-29
   - **Files**: SKILL.md (line 1778), README.md (line 87)

10. **Add Token Efficiency Metric** (Finding 8)
    - Calculate approximate token savings vs manual implementation
    - Add to metadata section
    - Example: "~60% token savings (12k → 4.5k tokens)"

---

## Verification Checklist Progress

- [x] YAML frontmatter valid ✅
- [x] Package versions checked ⚠️ (outdated)
- [x] Model names verified ❌ (critical issues)
- [x] API patterns checked ✅ (mostly correct)
- [x] Known issues validated ⚠️ (one fixed but documented as active)
- [ ] Templates tested ⏸️ (not tested - requires project creation)
- [x] Standards compliance verified ✅
- [x] Metadata reviewed ✅
- [ ] Links checked ⏸️ (not tested - would need automated tool)
- [x] Documentation accuracy ⚠️ (missing new features)

---

## Next Steps

### Phase 1: Critical Updates (Immediate)
1. Update Claude model names to 4.x throughout
2. Remove "if available" comments for GPT-5 and Gemini 2.5
3. Update `@ai-sdk/anthropic` to 2.0.38

### Phase 2: Moderate Updates (This Week)
4. Mark issue #4726 as resolved, document onError callback
5. Update remaining package versions
6. Add Zod 4 compatibility note

### Phase 3: Testing & Verification (Next Session)
7. Create test project with all templates
8. Verify templates work with latest packages
9. Test with updated model names
10. Check external links (automated or spot-check)

### Phase 4: Enhancements (Optional)
11. Add new v5 features documentation
12. Add token efficiency metrics
13. Update "Last Verified" date
14. Consider adding examples for Claude 4.5 Sonnet

---

## Next Verification

**Scheduled**: 2026-01-29 (3 months from now, per quarterly maintenance policy)

**Priority Items to Check**:
- AI SDK version (watch for v6 GA)
- Claude 5.x release (if any)
- GPT-6 announcements (unlikely but monitor)
- Zod 5.x release (if any)
- New AI SDK features

---

## Appendix: Version Comparison Table

| Component | Documented | Current | Status | Action |
|-----------|------------|---------|--------|--------|
| **Skill** | 1.0.0 | 1.0.0 | ✅ | - |
| **AI SDK** | 5.0.76+ | 5.0.81 | ⚠️ | Update to 5.0.81 |
| **OpenAI Provider** | 2.0.53 | 2.0.56 | ⚠️ | Update to 2.0.56 |
| **Anthropic Provider** | 2.0.0 | 2.0.38 | ❌ | **Update to 2.0.38** |
| **Google Provider** | 2.0.0 | 2.0.24 | ⚠️ | Update to 2.0.24 |
| **Workers AI Provider** | 2.0.0 | 2.0.0 | ✅ | - |
| **Zod** | 3.23.8 | 4.1.12 | ⚠️ | Document Zod 4 support |
| | | | | |
| **GPT-5** | "If available" | Available (Aug 2025) | ❌ | **Update availability** |
| **Gemini 2.5** | "If available" | GA (Jun-Jul 2025) | ❌ | **Update availability** |
| **Claude 3.x** | Primary examples | Deprecated | ❌ | **Migrate to Claude 4.x** |
| **Claude 4.x** | Not mentioned | Current (May 2025) | ❌ | **Add as primary** |
| **Claude 4.5** | Not mentioned | Current (Sep 2025) | ❌ | **Add as recommended** |

---

**Report Generated**: 2025-10-29 by Claude Code (Sonnet 4.5)
**Review Status**: Ready for implementation
**Estimated Update Time**: 2-3 hours for all changes

### references/links-to-official-docs.md

# AI SDK Core - Official Documentation Links

Organized links to official AI SDK and provider documentation.

---

## AI SDK Core Documentation

### Getting Started

- **Introduction:** https://ai-sdk.dev/docs/introduction
- **AI SDK Core Overview:** https://ai-sdk.dev/docs/ai-sdk-core/overview
- **Foundations:** https://ai-sdk.dev/docs/foundations/overview

### Core Functions

- **Generating Text:** https://ai-sdk.dev/docs/ai-sdk-core/generating-text
- **Streaming Text:** https://ai-sdk.dev/docs/ai-sdk-core/streaming-text
- **Generating Structured Data:** https://ai-sdk.dev/docs/ai-sdk-core/generating-structured-data
- **Streaming Structured Data:** https://ai-sdk.dev/docs/ai-sdk-core/streaming-structured-data

### Tool Calling & Agents

- **Tools and Tool Calling:** https://ai-sdk.dev/docs/ai-sdk-core/tools-and-tool-calling
- **Agents Overview:** https://ai-sdk.dev/docs/agents/overview
- **Building Agents:** https://ai-sdk.dev/docs/agents/building-agents

### Advanced Topics (Not Replicated in This Skill)

- **Embeddings:** https://ai-sdk.dev/docs/ai-sdk-core/embeddings
- **Image Generation:** https://ai-sdk.dev/docs/ai-sdk-core/generating-images
- **Transcription (Audio to Text):** https://ai-sdk.dev/docs/ai-sdk-core/generating-transcriptions
- **Speech (Text to Audio):** https://ai-sdk.dev/docs/ai-sdk-core/generating-speech
- **MCP Tools:** https://ai-sdk.dev/docs/ai-sdk-core/mcp-tools
- **Telemetry:** https://ai-sdk.dev/docs/ai-sdk-core/telemetry
- **Generative UI (RSC):** https://ai-sdk.dev/docs/ai-sdk-rsc

---

## Migration & Troubleshooting

- **v4 → v5 Migration Guide:** https://ai-sdk.dev/docs/migration-guides/migration-guide-5-0
- **All Error Types (28 total):** https://ai-sdk.dev/docs/reference/ai-sdk-errors
- **Troubleshooting Guide:** https://ai-sdk.dev/docs/troubleshooting
- **Common Issues:** https://ai-sdk.dev/docs/troubleshooting/common-issues
- **Slow Type Checking:** https://ai-sdk.dev/docs/troubleshooting/common-issues/slow-type-checking

---

## Provider Documentation

### Provider Overview

- **All Providers:** https://ai-sdk.dev/providers/overview
- **Provider Selection Guide:** https://ai-sdk.dev/providers/overview#provider-selection

### OpenAI

- **OpenAI Provider Docs:** https://ai-sdk.dev/providers/ai-sdk-providers/openai
- **OpenAI Platform:** https://platform.openai.com/
- **API Keys:** https://platform.openai.com/api-keys
- **Rate Limits:** https://platform.openai.com/account/rate-limits
- **Pricing:** https://openai.com/api/pricing/

### Anthropic

- **Anthropic Provider Docs:** https://ai-sdk.dev/providers/ai-sdk-providers/anthropic
- **Anthropic Console:** https://console.anthropic.com/
- **Claude Models:** https://docs.anthropic.com/en/docs/models-overview
- **Rate Limits:** https://docs.anthropic.com/en/api/rate-limits
- **Pricing:** https://www.anthropic.com/pricing

### Google

- **Google Provider Docs:** https://ai-sdk.dev/providers/ai-sdk-providers/google
- **Google AI Studio:** https://aistudio.google.com/
- **API Keys:** https://aistudio.google.com/app/apikey
- **Gemini Models:** https://ai.google.dev/models/gemini
- **Pricing:** https://ai.google.dev/pricing

### Cloudflare Workers AI

- **Workers AI Provider (Community):** https://ai-sdk.dev/providers/community-providers/cloudflare-workers-ai
- **Cloudflare Workers AI Docs:** https://developers.cloudflare.com/workers-ai/
- **AI SDK Configuration:** https://developers.cloudflare.com/workers-ai/configuration/ai-sdk/
- **Available Models:** https://developers.cloudflare.com/workers-ai/models/
- **GitHub (workers-ai-provider):** https://github.com/cloudflare/ai/tree/main/packages/workers-ai-provider
- **Pricing:** https://developers.cloudflare.com/workers-ai/platform/pricing/

### Community Providers

- **Community Providers List:** https://ai-sdk.dev/providers/community-providers
- **Ollama:** https://ai-sdk.dev/providers/community-providers/ollama
- **FriendliAI:** https://ai-sdk.dev/providers/community-providers/friendliai
- **LM Studio:** https://ai-sdk.dev/providers/community-providers/lmstudio

---

## Framework Integration

### Next.js

- **Next.js App Router Integration:** https://ai-sdk.dev/docs/getting-started/nextjs-app-router
- **Next.js Pages Router Integration:** https://ai-sdk.dev/docs/getting-started/nextjs-pages-router
- **Next.js Documentation:** https://nextjs.org/docs

### Node.js

- **Node.js Integration:** https://ai-sdk.dev/docs/getting-started/nodejs

### Vercel Deployment

- **Vercel Functions:** https://vercel.com/docs/functions
- **Vercel Streaming:** https://vercel.com/docs/functions/streaming
- **Vercel Environment Variables:** https://vercel.com/docs/projects/environment-variables

### Cloudflare Workers

- **Cloudflare Workers Docs:** https://developers.cloudflare.com/workers/
- **Wrangler CLI:** https://developers.cloudflare.com/workers/wrangler/
- **Workers Configuration:** https://developers.cloudflare.com/workers/wrangler/configuration/

---

## API Reference

- **generateText:** https://ai-sdk.dev/docs/reference/ai-sdk-core/generate-text
- **streamText:** https://ai-sdk.dev/docs/reference/ai-sdk-core/stream-text
- **generateObject:** https://ai-sdk.dev/docs/reference/ai-sdk-core/generate-object
- **streamObject:** https://ai-sdk.dev/docs/reference/ai-sdk-core/stream-object
- **Tool:** https://ai-sdk.dev/docs/reference/ai-sdk-core/tool
- **Agent:** https://ai-sdk.dev/docs/reference/ai-sdk-core/agent

---

## GitHub & Community

- **GitHub Repository:** https://github.com/vercel/ai
- **GitHub Issues:** https://github.com/vercel/ai/issues
- **GitHub Discussions:** https://github.com/vercel/ai/discussions
- **Discord Community:** https://discord.gg/vercel

---

## Blog Posts & Announcements

- **AI SDK 5.0 Release:** https://vercel.com/blog/ai-sdk-5
- **Vercel AI Blog:** https://vercel.com/blog/category/ai
- **Engineering Blog (Agents):** https://www.anthropic.com/engineering

---

## TypeScript & Zod

- **Zod Documentation:** https://zod.dev/
- **TypeScript Handbook:** https://www.typescriptlang.org/docs/

---

## Complementary Skills

For complete AI SDK coverage, also see:

- **ai-sdk-ui skill:** Frontend React hooks (useChat, useCompletion, useObject)
- **cloudflare-workers-ai skill:** Native Cloudflare Workers AI binding (no multi-provider)

---

## Quick Navigation

### I want to...

**Generate text:**
- Docs: https://ai-sdk.dev/docs/ai-sdk-core/generating-text
- Template: `templates/generate-text-basic.ts`

**Stream text:**
- Docs: https://ai-sdk.dev/docs/ai-sdk-core/streaming-text
- Template: `templates/stream-text-chat.ts`

**Generate structured output:**
- Docs: https://ai-sdk.dev/docs/ai-sdk-core/generating-structured-data
- Template: `templates/generate-object-zod.ts`

**Use tools:**
- Docs: https://ai-sdk.dev/docs/ai-sdk-core/tools-and-tool-calling
- Template: `templates/tools-basic.ts`

**Build an agent:**
- Docs: https://ai-sdk.dev/docs/agents/overview
- Template: `templates/agent-with-tools.ts`

**Migrate from v4:**
- Docs: https://ai-sdk.dev/docs/migration-guides/migration-guide-5-0
- Reference: `references/v5-breaking-changes.md`

**Fix an error:**
- Docs: https://ai-sdk.dev/docs/reference/ai-sdk-errors
- Reference: `references/top-errors.md`

**Set up a provider:**
- Reference: `references/providers-quickstart.md`

**Deploy to production:**
- Reference: `references/production-patterns.md`

---

**Last Updated:** 2025-10-21

### references/production-patterns.md

# AI SDK Core - Production Patterns

Best practices for deploying AI SDK Core in production environments.

---

## Performance Optimization

### 1. Streaming for Long-Form Content

**Always use streaming for user-facing long-form content:**

```typescript
// ✅ GOOD: User-facing (better perceived performance)
app.post('/chat', async (req, res) => {
  const stream = streamText({
    model: openai('gpt-5'),
    prompt: req.body.message,
  });

  return stream.toDataStreamResponse();
});

// ❌ BAD: User waits for entire response
app.post('/chat', async (req, res) => {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt: req.body.message,
  });

  return res.json({ response: result.text });
});

// ✅ GOOD: Background tasks (no user waiting)
async function processDocument(doc: string) {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt: `Analyze: ${doc}`,
  });

  await saveToDatabase(result.text);
}
```

### 2. Set Appropriate maxOutputTokens

```typescript
// ✅ GOOD: Limit token usage based on use case
const shortSummary = await generateText({
  model: openai('gpt-5'),
  prompt: 'Summarize in 2 sentences',
  maxOutputTokens: 100,  // Prevents over-generation
});

const article = await generateText({
  model: openai('gpt-5'),
  prompt: 'Write article',
  maxOutputTokens: 2000,  // Appropriate for long-form
});

// ❌ BAD: No limit (can waste tokens/money)
const unlimited = await generateText({
  model: openai('gpt-5'),
  prompt: 'Write something',
  // No maxOutputTokens
});
```

### 3. Cache Provider Instances

```typescript
// ✅ GOOD: Reuse provider instances
const gpt4 = openai('gpt-4-turbo');
const claude = anthropic('claude-3-5-sonnet-20241022');

app.post('/chat', async (req, res) => {
  const result = await generateText({
    model: gpt4,  // Reuse
    prompt: req.body.message,
  });
  return res.json({ response: result.text });
});

// ❌ BAD: Create new instance every time
app.post('/chat', async (req, res) => {
  const result = await generateText({
    model: openai('gpt-4-turbo'),  // New instance each call
    prompt: req.body.message,
  });
});
```

### 4. Optimize Zod Schemas (Especially in Workers)

```typescript
// ❌ BAD: Complex schema at top level (slow startup)
const ComplexSchema = z.object({
  // 50+ fields with deep nesting
});

// ✅ GOOD: Define schemas inside functions
function generateStructuredData() {
  const schema = z.object({
    // Schema definition here
  });

  return generateObject({ model: openai('gpt-5'), schema, prompt: '...' });
}

// ✅ GOOD: Split into smaller reusable schemas
const AddressSchema = z.object({ street: z.string(), city: z.string() });
const PersonSchema = z.object({ name: z.string(), address: AddressSchema });
```

---

## Error Handling

### 1. Wrap All AI Calls in Try-Catch

```typescript
async function generateSafely(prompt: string) {
  try {
    const result = await generateText({
      model: openai('gpt-5'),
      prompt,
    });

    return { success: true, data: result.text };
  } catch (error) {
    if (error instanceof AI_APICallError) {
      console.error('API call failed:', error.statusCode, error.message);
      return { success: false, error: 'AI service temporarily unavailable' };
    } else if (error instanceof AI_NoContentGeneratedError) {
      console.error('No content generated');
      return { success: false, error: 'Unable to generate response' };
    } else {
      console.error('Unknown error:', error);
      return { success: false, error: 'An error occurred' };
    }
  }
}
```

### 2. Handle Specific Error Types

```typescript
import {
  AI_APICallError,
  AI_NoObjectGeneratedError,
  AI_TypeValidationError,
  AI_RetryError,
} from 'ai';

async function robustGeneration(prompt: string) {
  try {
    return await generateText({ model: openai('gpt-5'), prompt });
  } catch (error) {
    switch (error.constructor) {
      case AI_APICallError:
        if (error.statusCode === 429) {
          // Rate limit - wait and retry
          await wait(5000);
          return retry();
        } else if (error.statusCode >= 500) {
          // Provider issue - try fallback
          return generateText({ model: anthropic('claude-3-5-sonnet-20241022'), prompt });
        }
        break;

      case AI_RetryError:
        // All retries failed - use fallback provider
        return generateText({ model: google('gemini-2.5-pro'), prompt });

      case AI_NoContentGeneratedError:
        // Content filtered - return safe message
        return { text: 'Unable to generate response for this input.' };

      default:
        throw error;
    }
  }
}
```

### 3. Implement Retry Logic

```typescript
async function generateWithRetry(prompt: string, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await generateText({
        model: openai('gpt-5'),
        prompt,
        maxRetries: 2,  // Built-in retry
      });
    } catch (error) {
      if (i === maxRetries - 1) throw error; // Last attempt failed

      // Exponential backoff
      const delay = Math.pow(2, i) * 1000;
      console.log(`Retry ${i + 1}/${maxRetries} after ${delay}ms`);
      await new Promise(resolve => setTimeout(resolve, delay));
    }
  }
}
```

### 4. Log Errors Properly

```typescript
function logAIError(error: any, context: Record<string, any>) {
  const errorLog = {
    timestamp: new Date().toISOString(),
    type: error.constructor.name,
    message: error.message,
    statusCode: error.statusCode,
    responseBody: error.responseBody,
    context,
    stack: error.stack,
  };

  // Send to monitoring service (e.g., Sentry, Datadog)
  console.error('AI SDK Error:', JSON.stringify(errorLog));

  // Track metrics
  metrics.increment('ai.error', {
    type: error.constructor.name,
    statusCode: error.statusCode,
  });
}

try {
  const result = await generateText({ model: openai('gpt-5'), prompt });
} catch (error) {
  logAIError(error, { prompt, model: 'gpt-5' });
  throw error;
}
```

---

## Cost Optimization

### 1. Choose Appropriate Models

```typescript
// Model selection based on task complexity
async function generateWithCostOptimization(prompt: string, complexity: 'simple' | 'medium' | 'complex') {
  const models = {
    simple: openai('gpt-3.5-turbo'),     // $0.50 / 1M tokens
    medium: openai('gpt-4-turbo'),       // $10 / 1M tokens
    complex: openai('gpt-5'),            // $30 / 1M tokens
  };

  return generateText({
    model: models[complexity],
    prompt,
  });
}

// Usage
await generateWithCostOptimization('Translate to Spanish', 'simple');
await generateWithCostOptimization('Analyze sentiment', 'medium');
await generateWithCostOptimization('Complex reasoning task', 'complex');
```

### 2. Set Token Limits

```typescript
// Prevent runaway costs
const result = await generateText({
  model: openai('gpt-5'),
  prompt: 'Write essay',
  maxOutputTokens: 500,  // Hard limit
});

// Adjust limits per use case
const limits = {
  chatMessage: 200,
  summary: 300,
  article: 2000,
  analysis: 1000,
};
```

### 3. Cache Results

```typescript
import { LRUCache } from 'lru-cache';

const cache = new LRUCache<string, string>({
  max: 1000,  // Max 1000 items
  ttl: 1000 * 60 * 60,  // 1 hour TTL
});

async function generateWithCache(prompt: string) {
  const cacheKey = `ai:${hash(prompt)}`;

  // Check cache
  const cached = cache.get(cacheKey);
  if (cached) {
    console.log('Cache hit');
    return { text: cached, cached: true };
  }

  // Generate
  const result = await generateText({
    model: openai('gpt-5'),
    prompt,
  });

  // Store in cache
  cache.set(cacheKey, result.text);

  return { text: result.text, cached: false };
}
```

### 4. Monitor Usage

```typescript
// Track token usage
let totalTokensUsed = 0;
let totalCost = 0;

async function generateWithTracking(prompt: string) {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt,
  });

  // Track tokens
  totalTokensUsed += result.usage.totalTokens;

  // Estimate cost (GPT-4: $30/1M tokens)
  const cost = (result.usage.totalTokens / 1_000_000) * 30;
  totalCost += cost;

  console.log(`Tokens: ${result.usage.totalTokens}, Cost: $${cost.toFixed(4)}`);
  console.log(`Total tokens: ${totalTokensUsed}, Total cost: $${totalCost.toFixed(2)}`);

  return result;
}
```

---

## Cloudflare Workers Best Practices

### 1. Lazy Initialization

```typescript
// ✅ GOOD: Import inside handler
export default {
  async fetch(request, env) {
    const { generateText } = await import('ai');
    const { createWorkersAI } = await import('workers-ai-provider');

    const workersai = createWorkersAI({ binding: env.AI });

    const result = await generateText({
      model: workersai('@cf/meta/llama-3.1-8b-instruct'),
      prompt: 'Hello',
    });

    return new Response(result.text);
  }
};

// ❌ BAD: Top-level imports (startup overhead)
import { generateText } from 'ai';
const workersai = createWorkersAI({ binding: env.AI }); // Runs at startup!
```

### 2. Monitor Startup Time

```bash
# Wrangler reports startup time
npx wrangler deploy

# Output shows:
# Startup Time: 287ms (must be <400ms)
```

### 3. Handle Streaming Properly

```typescript
app.post('/chat/stream', async (c) => {
  const workersai = createWorkersAI({ binding: c.env.AI });

  const stream = streamText({
    model: workersai('@cf/meta/llama-3.1-8b-instruct'),
    prompt: 'Hello',
  });

  // Return ReadableStream for Workers
  return new Response(stream.toTextStream(), {
    headers: {
      'Content-Type': 'text/plain; charset=utf-8',
      'X-Content-Type-Options': 'nosniff',
    },
  });
});
```

---

## Next.js / Vercel Best Practices

### 1. Server Actions for Mutations

```typescript
// app/actions.ts
'use server';

export async function generateContent(input: string) {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt: input,
    maxOutputTokens: 500,
  });

  return result.text;
}

// app/page.tsx (Client Component)
'use client';

import { generateContent } from './actions';

export default function Page() {
  const [loading, setLoading] = useState(false);

  async function handleSubmit(formData: FormData) {
    setLoading(true);
    const result = await generateContent(formData.get('input') as string);
    setLoading(false);
  }

  return <form action={handleSubmit}>...</form>;
}
```

### 2. Server Components for Initial Loads

```typescript
// app/page.tsx (Server Component)
export default async function Page() {
  // Generate on server
  const result = await generateText({
    model: openai('gpt-5'),
    prompt: 'Welcome message',
  });

  // No loading state needed
  return <div>{result.text}</div>;
}
```

### 3. API Routes for Streaming

```typescript
// app/api/chat/route.ts
import { streamText } from 'ai';
import { openai } from '@ai-sdk/openai';

export async function POST(request: Request) {
  const { messages } = await request.json();

  const stream = streamText({
    model: openai('gpt-4-turbo'),
    messages,
  });

  return stream.toDataStreamResponse();
}
```

---

## Monitoring and Logging

### 1. Track Key Metrics

```typescript
// Token usage
metrics.gauge('ai.tokens.total', result.usage.totalTokens);
metrics.gauge('ai.tokens.prompt', result.usage.promptTokens);
metrics.gauge('ai.tokens.completion', result.usage.completionTokens);

// Response time
const startTime = Date.now();
const result = await generateText({ model: openai('gpt-5'), prompt });
metrics.timing('ai.response_time', Date.now() - startTime);

// Error rate
metrics.increment('ai.errors', { type: error.constructor.name });
```

### 2. Structured Logging

```typescript
import winston from 'winston';

const logger = winston.createLogger({
  format: winston.format.json(),
  transports: [new winston.transports.Console()],
});

logger.info('AI generation started', {
  model: 'gpt-5',
  promptLength: prompt.length,
  userId: user.id,
});

const result = await generateText({ model: openai('gpt-5'), prompt });

logger.info('AI generation completed', {
  model: 'gpt-5',
  tokensUsed: result.usage.totalTokens,
  responseLength: result.text.length,
  duration: Date.now() - startTime,
});
```

---

## Rate Limiting

### 1. Queue Requests

```typescript
import PQueue from 'p-queue';

// Limit: 50 requests per minute
const queue = new PQueue({
  concurrency: 5,
  interval: 60000,
  intervalCap: 50,
});

async function generateQueued(prompt: string) {
  return queue.add(() =>
    generateText({ model: openai('gpt-5'), prompt })
  );
}
```

### 2. Monitor Rate Limits

```typescript
async function generateWithRateCheck(prompt: string) {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt,
  });

  // Check rate limit headers (provider-specific)
  console.log('Remaining requests:', response.headers['x-ratelimit-remaining']);
  console.log('Resets at:', response.headers['x-ratelimit-reset']);

  return result;
}
```

---

## Security

### 1. Sanitize User Inputs

```typescript
function sanitizePrompt(userInput: string): string {
  // Remove potential prompt injections
  return userInput
    .replace(/system:/gi, '')
    .replace(/ignore previous/gi, '')
    .slice(0, 1000);  // Limit length
}

const result = await generateText({
  model: openai('gpt-5'),
  prompt: sanitizePrompt(req.body.message),
});
```

### 2. Validate API Keys

```typescript
// Startup validation
function validateEnv() {
  const required = ['OPENAI_API_KEY', 'ANTHROPIC_API_KEY'];

  for (const key of required) {
    if (!process.env[key]) {
      throw new Error(`Missing: ${key}`);
    }

    if (!process.env[key].match(/^sk-/)) {
      throw new Error(`Invalid format: ${key}`);
    }
  }
}

validateEnv();
```

---

## Deployment

See Vercel's official deployment documentation:
https://vercel.com/docs/functions

For Cloudflare Workers:
https://developers.cloudflare.com/workers/

---

**Last Updated:** 2025-10-21

### references/providers-quickstart.md

# AI SDK Core - Providers Quick Start

Quick reference for setting up the top 4 AI providers with AI SDK v5.

---

## OpenAI

**Package:** `@ai-sdk/openai`
**Version:** 2.0.53+
**Maturity:** Excellent

### Setup

```bash
npm install @ai-sdk/openai
```

```bash
# .env
OPENAI_API_KEY=sk-...
```

### Usage

```typescript
import { openai } from '@ai-sdk/openai';
import { generateText } from 'ai';

const result = await generateText({
  model: openai('gpt-4-turbo'),
  prompt: 'Hello',
});
```

### Available Models

| Model | Use Case | Cost | Speed |
|-------|----------|------|-------|
| gpt-5 | Latest (if available) | High | Medium |
| gpt-4-turbo | Complex reasoning | High | Medium |
| gpt-5 | Flagship model | High | Slow |
| gpt-3.5-turbo | Simple tasks | Low | Fast |

### Common Errors

- **401 Unauthorized**: Invalid API key
- **429 Rate Limit**: Exceeded RPM/TPM limits
- **500 Server Error**: OpenAI service issue

### Links

- Docs: https://ai-sdk.dev/providers/ai-sdk-providers/openai
- API Keys: https://platform.openai.com/api-keys
- Rate Limits: https://platform.openai.com/account/rate-limits

---

## Anthropic

**Package:** `@ai-sdk/anthropic`
**Version:** 2.0.0+
**Maturity:** Excellent

### Setup

```bash
npm install @ai-sdk/anthropic
```

```bash
# .env
ANTHROPIC_API_KEY=sk-ant-...
```

### Usage

```typescript
import { anthropic } from '@ai-sdk/anthropic';
import { generateText } from 'ai';

const result = await generateText({
  model: anthropic('claude-3-5-sonnet-20241022'),
  prompt: 'Hello',
});
```

### Available Models

| Model | Use Case | Context | Speed |
|-------|----------|---------|-------|
| claude-3-5-sonnet-20241022 | Best balance | 200K | Medium |
| claude-3-opus-20240229 | Highest intelligence | 200K | Slow |
| claude-3-haiku-20240307 | Fast and cheap | 200K | Fast |

### Common Errors

- **authentication_error**: Invalid API key
- **rate_limit_error**: Rate limit exceeded
- **overloaded_error**: Service overloaded, retry

### Links

- Docs: https://ai-sdk.dev/providers/ai-sdk-providers/anthropic
- API Keys: https://console.anthropic.com/
- Model Details: https://docs.anthropic.com/en/docs/models-overview

---

## Google

**Package:** `@ai-sdk/google`
**Version:** 2.0.0+
**Maturity:** Excellent

### Setup

```bash
npm install @ai-sdk/google
```

```bash
# .env
GOOGLE_GENERATIVE_AI_API_KEY=...
```

### Usage

```typescript
import { google } from '@ai-sdk/google';
import { generateText } from 'ai';

const result = await generateText({
  model: google('gemini-2.5-pro'),
  prompt: 'Hello',
});
```

### Available Models

| Model | Use Case | Context | Free Tier |
|-------|----------|---------|-----------|
| gemini-2.5-pro | Complex reasoning | 1M | Generous |
| gemini-2.5-flash | Fast & efficient | 1M | Generous |
| gemini-2.5-flash-lite | Ultra-fast | 1M | Generous |

### Common Errors

- **SAFETY**: Content filtered by safety settings
- **QUOTA_EXCEEDED**: Rate limit exceeded
- **INVALID_ARGUMENT**: Invalid parameters

### Links

- Docs: https://ai-sdk.dev/providers/ai-sdk-providers/google
- API Keys: https://aistudio.google.com/app/apikey
- Model Details: https://ai.google.dev/models/gemini

---

## Cloudflare Workers AI

**Package:** `workers-ai-provider`
**Version:** 2.0.0+
**Type:** Community Provider
**Maturity:** Good

### Setup

```bash
npm install workers-ai-provider
```

```jsonc
// wrangler.jsonc
{
  "ai": {
    "binding": "AI"
  }
}
```

### Usage

```typescript
import { createWorkersAI } from 'workers-ai-provider';
import { generateText } from 'ai';

// In Cloudflare Worker handler
const workersai = createWorkersAI({ binding: env.AI });

const result = await generateText({
  model: workersai('@cf/meta/llama-3.1-8b-instruct'),
  prompt: 'Hello',
});
```

### Available Models

| Model | Use Case | Notes |
|-------|----------|-------|
| @cf/meta/llama-3.1-8b-instruct | General purpose | Recommended |
| @cf/meta/llama-3.1-70b-instruct | Complex tasks | Slower |
| @cf/mistral/mistral-7b-instruct-v0.1 | Alternative | Good quality |

### Common Issues

- **Startup Limit**: Move imports inside handlers
- **270ms+**: Lazy-load AI SDK to avoid startup overhead

### Important Notes

1. **Startup Optimization Required:**
   ```typescript
   // BAD: Top-level import causes startup overhead
   const workersai = createWorkersAI({ binding: env.AI });

   // GOOD: Lazy initialization
   export default {
     async fetch(request, env) {
       const workersai = createWorkersAI({ binding: env.AI });
       // Use here
     }
   }
   ```

2. **When to Use:**
   - Multi-provider scenarios (OpenAI + Workers AI)
   - Using AI SDK UI hooks
   - Need consistent API across providers

3. **When to Use Native Binding:**
   - Cloudflare-only deployment
   - Maximum performance
   - See: `cloudflare-workers-ai` skill

### Links

- Docs: https://ai-sdk.dev/providers/community-providers/cloudflare-workers-ai
- Models: https://developers.cloudflare.com/workers-ai/models/
- GitHub: https://github.com/cloudflare/ai/tree/main/packages/workers-ai-provider

---

## Provider Comparison

| Feature | OpenAI | Anthropic | Google | Cloudflare |
|---------|--------|-----------|--------|------------|
| **Quality** | Excellent | Excellent | Excellent | Good |
| **Speed** | Medium | Medium | Fast | Fast |
| **Cost** | Medium | Medium | Low | Lowest |
| **Context** | 128K | 200K | 1M | 128K |
| **Structured Output** | ✅ | ✅ | ✅ | ⚠️ |
| **Tool Calling** | ✅ | ✅ | ✅ | ⚠️ |
| **Streaming** | ✅ | ✅ | ✅ | ✅ |
| **Free Tier** | ❌ | ❌ | ✅ | ✅ |

---

## Multi-Provider Setup

```typescript
import { openai } from '@ai-sdk/openai';
import { anthropic } from '@ai-sdk/anthropic';
import { google } from '@ai-sdk/google';
import { generateText } from 'ai';

// Use different providers for different tasks
const complexTask = await generateText({
  model: openai('gpt-5'),  // Best reasoning
  prompt: 'Complex analysis...',
});

const longContext = await generateText({
  model: anthropic('claude-3-5-sonnet-20241022'),  // Long context
  prompt: 'Document: ' + longDocument,
});

const fastTask = await generateText({
  model: google('gemini-2.5-flash'),  // Fast and cheap
  prompt: 'Quick summary...',
});
```

---

## Fallback Pattern

```typescript
async function generateWithFallback(prompt: string) {
  try {
    return await generateText({ model: openai('gpt-5'), prompt });
  } catch (error) {
    console.error('OpenAI failed, trying Anthropic...');
    try {
      return await generateText({ model: anthropic('claude-3-5-sonnet-20241022'), prompt });
    } catch (error2) {
      console.error('Anthropic failed, trying Google...');
      return await generateText({ model: google('gemini-2.5-pro'), prompt });
    }
  }
}
```

---

## All Providers

AI SDK supports 25+ providers. See full list:
https://ai-sdk.dev/providers/overview

**Other Official Providers:**
- xAI (Grok)
- Mistral
- Azure OpenAI
- Amazon Bedrock
- DeepSeek
- Groq

**Community Providers:**
- Ollama (local models)
- FriendliAI
- Portkey
- LM Studio
- Baseten

---

**Last Updated:** 2025-10-21

### references/top-errors.md

# AI SDK Core - Top 12 Errors & Solutions

Comprehensive guide to the most common AI SDK Core errors with actionable solutions.

---

## 1. AI_APICallError

**Type:** Network/API Error
**Frequency:** Very Common
**Severity:** High

### Cause

API request to provider failed due to:
- Invalid API key
- Network connectivity issues
- Rate limit exceeded
- Provider service outage

### Solution

```typescript
import { AI_APICallError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt: 'Hello',
  });
} catch (error) {
  if (error instanceof AI_APICallError) {
    console.error('API call failed:', error.message);
    console.error('Status code:', error.statusCode);
    console.error('Response:', error.responseBody);

    // Handle specific status codes
    if (error.statusCode === 401) {
      // Invalid API key
      console.error('Check OPENAI_API_KEY environment variable');
    } else if (error.statusCode === 429) {
      // Rate limit - implement exponential backoff
      await wait(Math.pow(2, retryCount) * 1000);
      // retry...
    } else if (error.statusCode >= 500) {
      // Provider issue - retry later
      console.error('Provider service issue, retry in 1 minute');
    }
  }
}
```

### Prevention

- Validate API keys at application startup
- Implement retry logic with exponential backoff
- Monitor rate limits via response headers
- Handle network errors gracefully
- Set reasonable timeouts

### Resources

- Docs: https://ai-sdk.dev/docs/reference/ai-sdk-errors/ai-api-call-error

---

## 2. AI_NoObjectGeneratedError

**Type:** Generation Error
**Frequency:** Common
**Severity:** Medium

### Cause

Model didn't generate a valid object matching the Zod schema:
- Schema too complex for model
- Prompt doesn't provide enough context
- Model capabilities exceeded
- Safety filters triggered

### Solution

```typescript
import { AI_NoObjectGeneratedError } from 'ai';

try {
  const result = await generateObject({
    model: openai('gpt-5'),
    schema: z.object({
      // Complex schema
      name: z.string(),
      age: z.number(),
      nested: z.object({ /* ... */ }),
    }),
    prompt: 'Generate a person',
  });
} catch (error) {
  if (error instanceof AI_NoObjectGeneratedError) {
    console.error('No valid object generated');

    // Solutions:
    // 1. Simplify schema
    const simpler = z.object({
      name: z.string(),
      age: z.number(),
    });

    // 2. Add more context
    const betterPrompt = 'Generate a person profile with name (string) and age (number, 18-80)';

    // 3. Try different model
    const result2 = await generateObject({
      model: openai('gpt-5'), // GPT-4 better than 3.5 for complex objects
      schema: simpler,
      prompt: betterPrompt,
    });
  }
}
```

### Prevention

- Start with simple schemas, add complexity gradually
- Include examples in prompt: `"Generate like: { name: 'Alice', age: 30 }"`
- Use GPT-4 or Claude for complex structured output
- Test schemas with sample data first
- Add descriptions to schema fields using `.describe()`

### Resources

- Docs: https://ai-sdk.dev/docs/reference/ai-sdk-errors/ai-no-object-generated-error

---

## 3. Worker Startup Limit (270ms+)

**Type:** Cloudflare Workers Issue
**Frequency:** Common (Workers only)
**Severity:** High (blocks deployment)

### Cause

AI SDK v5 + Zod initialization overhead exceeds Cloudflare Workers startup limit (must be <400ms):
- Top-level imports of AI SDK packages
- Complex Zod schemas at module level
- Provider initialization at startup

### Solution

```typescript
// ❌ BAD: Top-level imports cause startup overhead
import { createWorkersAI } from 'workers-ai-provider';
import { generateText } from 'ai';
import { complexSchema } from './schemas'; // Heavy Zod schemas

const workersai = createWorkersAI({ binding: env.AI }); // Runs at startup!

// ✅ GOOD: Lazy initialization inside handler
export default {
  async fetch(request, env) {
    // Import inside handler
    const { createWorkersAI } = await import('workers-ai-provider');
    const { generateText } = await import('ai');

    const workersai = createWorkersAI({ binding: env.AI });

    const result = await generateText({
      model: workersai('@cf/meta/llama-3.1-8b-instruct'),
      prompt: 'Hello',
    });

    return new Response(result.text);
  }
};
```

### Alternative Solution (Move Schemas Inside Routes)

```typescript
// ❌ BAD: Top-level schema
import { z } from 'zod';
const PersonSchema = z.object({ /* complex schema */ });

// ✅ GOOD: Schema inside handler
export default {
  async fetch(request, env) {
    const { z } = await import('zod');
    const PersonSchema = z.object({ /* complex schema */ });

    // Use schema here
  }
};
```

### Prevention

- Never initialize AI SDK at module top-level in Workers
- Move all imports inside route handlers
- Minimize top-level Zod schemas
- Monitor Worker startup time: `wrangler deploy` shows startup duration
- Target < 270ms startup time to be safe (limit is 400ms)

### Resources

- Cloudflare Workers AI Docs: https://developers.cloudflare.com/workers-ai/configuration/ai-sdk/
- GitHub: Search "Workers startup limit" in Vercel AI SDK issues

---

## 4. streamText Fails Silently

**Type:** Streaming Error
**Frequency:** Occasional
**Severity:** Medium (hard to debug)

### Cause

Stream errors are swallowed by `createDataStreamResponse()` or framework response handling:
- Error occurs during streaming
- Error handler not set up
- Response already committed
- Client disconnects

### Solution

```typescript
// ✅ GOOD: Add explicit error handling
const stream = streamText({
  model: openai('gpt-5'),
  prompt: 'Hello',
});

try {
  for await (const chunk of stream.textStream) {
    process.stdout.write(chunk);
  }
} catch (error) {
  // Error may not reach here if stream swallows it
  console.error('Stream error:', error);
}

// ✅ BETTER: Always log on server side
console.log('Starting stream...');
const stream = streamText({
  model: openai('gpt-5'),
  prompt: 'Hello',
});

stream.result.then(
  (result) => console.log('Stream success:', result.usage),
  (error) => console.error('Stream failed:', error) // This will catch errors!
);

return stream.toDataStreamResponse();
```

### Prevention

- Always check server logs for stream errors
- Implement server-side error monitoring (e.g., Sentry)
- Test stream error handling explicitly
- Use `try-catch` around stream consumption
- Monitor for unexpected stream terminations

### Resources

- GitHub Issue: #4726

---

## 5. AI_LoadAPIKeyError

**Type:** Configuration Error
**Frequency:** Very Common (setup)
**Severity:** High (blocks usage)

### Cause

API key missing or invalid:
- `.env` file not loaded
- Wrong environment variable name
- API key format invalid
- Environment variable not set in deployment

### Solution

```typescript
import { AI_LoadAPIKeyError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt: 'Hello',
  });
} catch (error) {
  if (error instanceof AI_LoadAPIKeyError) {
    console.error('API key error:', error.message);

    // Debugging steps:
    console.log('OPENAI_API_KEY exists:', !!process.env.OPENAI_API_KEY);
    console.log('Key starts with sk-:', process.env.OPENAI_API_KEY?.startsWith('sk-'));

    // Common issues:
    // 1. .env not loaded → use dotenv or similar
    // 2. Wrong variable name → check provider docs
    // 3. Key format wrong → verify in provider dashboard
  }
}
```

### Prevention

```typescript
// Validate at startup
function validateEnv() {
  const required = ['OPENAI_API_KEY', 'ANTHROPIC_API_KEY'];

  for (const key of required) {
    if (!process.env[key]) {
      throw new Error(`Missing required environment variable: ${key}`);
    }
  }
}

validateEnv();
```

### Environment Variable Names

| Provider | Variable Name |
|----------|---------------|
| OpenAI | `OPENAI_API_KEY` |
| Anthropic | `ANTHROPIC_API_KEY` |
| Google | `GOOGLE_GENERATIVE_AI_API_KEY` |

### Resources

- Docs: https://ai-sdk.dev/docs/reference/ai-sdk-errors/ai-load-api-key-error

---

## 6. AI_InvalidArgumentError

**Type:** Validation Error
**Frequency:** Common (development)
**Severity:** Low (easy to fix)

### Cause

Invalid parameters passed to AI SDK function:
- Negative `maxOutputTokens`
- Invalid temperature (must be 0-2)
- Wrong parameter types
- Missing required parameters

### Solution

```typescript
import { AI_InvalidArgumentError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-5'),
    maxOutputTokens: -1,  // ❌ Invalid!
    temperature: 3.0,      // ❌ Must be 0-2
    prompt: 'Hello',
  });
} catch (error) {
  if (error instanceof AI_InvalidArgumentError) {
    console.error('Invalid argument:', error.message);
    // Fix: Check parameter types and values
  }
}
```

### Prevention

- Use TypeScript for compile-time type checking
- Validate inputs before calling AI SDK functions
- Read function signatures carefully
- Check official docs for parameter constraints
- Use IDE autocomplete

### Resources

- Docs: https://ai-sdk.dev/docs/reference/ai-sdk-errors/ai-invalid-argument-error

---

## 7. AI_NoContentGeneratedError

**Type:** Generation Error
**Frequency:** Occasional
**Severity:** Medium

### Cause

Model generated no content:
- Safety filters blocked output
- Prompt triggered content policy
- Model configuration issue
- Empty prompt

### Solution

```typescript
import { AI_NoContentGeneratedError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt: 'Some potentially problematic prompt',
  });
} catch (error) {
  if (error instanceof AI_NoContentGeneratedError) {
    console.error('No content generated');

    // Return user-friendly message
    return {
      text: 'Unable to generate response. Please try different input.',
      error: true,
    };
  }
}
```

### Prevention

- Sanitize user inputs
- Avoid prompts that may trigger safety filters
- Have fallback messaging
- Log occurrences for analysis
- Test with edge cases

### Resources

- Docs: https://ai-sdk.dev/docs/reference/ai-sdk-errors/ai-no-content-generated-error

---

## 8. AI_TypeValidationError

**Type:** Validation Error
**Frequency:** Common (with generateObject)
**Severity:** Medium

### Cause

Zod schema validation failed on generated output:
- Model output doesn't match schema
- Schema too strict
- Model misunderstood schema
- Invalid JSON generated

### Solution

```typescript
import { AI_TypeValidationError } from 'ai';

try {
  const result = await generateObject({
    model: openai('gpt-5'),
    schema: z.object({
      age: z.number().min(0).max(120),  // Strict validation
      email: z.string().email(),         // Strict format
    }),
    prompt: 'Generate person',
  });
} catch (error) {
  if (error instanceof AI_TypeValidationError) {
    console.error('Validation failed:', error.message);

    // Solutions:
    // 1. Relax schema
    const relaxed = z.object({
      age: z.number(),  // Remove min/max
      email: z.string().optional(),  // Make optional
    });

    // 2. Add guidance in prompt
    const better = await generateObject({
      model: openai('gpt-5'),
      schema: relaxed,
      prompt: 'Generate person with age 18-80 and valid email',
    });
  }
}
```

### Prevention

- Start with lenient schemas, tighten gradually
- Use `.optional()` for unreliable fields
- Add validation hints in field descriptions
- Test with various prompts
- Use mode: 'json' when available

### Resources

- Docs: https://ai-sdk.dev/docs/reference/ai-sdk-errors/ai-type-validation-error

---

## 9. AI_RetryError

**Type:** Network Error
**Frequency:** Occasional
**Severity:** High

### Cause

All retry attempts failed:
- Persistent network issue
- Provider outage
- Invalid configuration
- Unreachable API endpoint

### Solution

```typescript
import { AI_RetryError } from 'ai';

try {
  const result = await generateText({
    model: openai('gpt-5'),
    prompt: 'Hello',
    maxRetries: 3,  // Default is 2
  });
} catch (error) {
  if (error instanceof AI_RetryError) {
    console.error('All retries failed');
    console.error('Last error:', error.lastError);
    console.error('Retry count:', error.retryCount);

    // Implement circuit breaker
    if (isProviderDown()) {
      switchToFallbackProvider();
    }
  }
}
```

### Prevention

- Investigate root cause of failures
- Adjust retry configuration if needed
- Implement circuit breaker pattern
- Have fallback providers
- Monitor provider status pages

### Resources

- Docs: https://ai-sdk.dev/docs/reference/ai-sdk-errors/ai-retry-error

---

## 10. Rate Limiting Errors

**Type:** API Limit Error
**Frequency:** Common (production)
**Severity:** High

### Cause

Exceeded provider rate limits:
- RPM (Requests Per Minute) exceeded
- TPM (Tokens Per Minute) exceeded
- Concurrent request limit hit
- Free tier limits reached

### Solution

```typescript
// Implement exponential backoff
async function generateWithBackoff(prompt: string, retries = 3) {
  for (let i = 0; i < retries; i++) {
    try {
      return await generateText({
        model: openai('gpt-5'),
        prompt,
      });
    } catch (error: any) {
      if (error.statusCode === 429) {
        const delay = Math.pow(2, i) * 1000;  // 1s, 2s, 4s, 8s...
        console.log(`Rate limited, waiting ${delay}ms`);
        await new Promise(resolve => setTimeout(resolve, delay));
      } else {
        throw error;
      }
    }
  }
  throw new Error('Rate limit retries exhausted');
}

// Or use queue
import PQueue from 'p-queue';

const queue = new PQueue({ concurrency: 5, interval: 60000, intervalCap: 50 });

async function generateQueued(prompt: string) {
  return queue.add(() => generateText({ model: openai('gpt-5'), prompt }));
}
```

### Prevention

- Monitor rate limit headers in responses
- Queue requests to stay under limits
- Upgrade provider tier if needed
- Implement request throttling
- Cache results when possible

### Resources

- OpenAI Rate Limits: https://platform.openai.com/account/rate-limits
- Anthropic Rate Limits: https://docs.anthropic.com/en/api/rate-limits

---

## 11. TypeScript Performance with Zod

**Type:** Development Issue
**Frequency:** Occasional
**Severity:** Low (annoying)

### Cause

Complex Zod schemas slow down TypeScript type checking:
- Deeply nested schemas
- Many union types
- Recursive types
- Top-level complex schemas

### Solution

```typescript
// ❌ BAD: Complex schema at top level
const ComplexSchema = z.object({
  // 100+ fields with nested objects...
});

// ✅ GOOD: Define inside function
function generateData() {
  const schema = z.object({
    // Complex schema here
  });

  return generateObject({ model: openai('gpt-5'), schema, prompt: '...' });
}

// ✅ GOOD: Use z.lazy() for recursive
type Category = { name: string; subcategories?: Category[] };

const CategorySchema: z.ZodType<Category> = z.lazy(() =>
  z.object({
    name: z.string(),
    subcategories: z.array(CategorySchema).optional(),
  })
);

// ✅ GOOD: Split large schemas
const AddressSchema = z.object({ /* ... */ });
const PersonSchema = z.object({
  address: AddressSchema, // Reuse smaller schema
});
```

### Prevention

- Avoid top-level complex schemas
- Use `z.lazy()` for recursive types
- Split large schemas into smaller ones
- Use type assertions where appropriate
- Enable `skipLibCheck` in tsconfig.json if desperate

### Resources

- Troubleshooting: https://ai-sdk.dev/docs/troubleshooting/common-issues/slow-type-checking

---

## 12. Invalid JSON Response (Provider-Specific)

**Type:** Provider Issue
**Frequency:** Rare
**Severity:** Medium

### Cause

Some models occasionally return invalid JSON:
- Model error
- Provider API issue
- Specific model version bug (e.g., Imagen 3.0)

### Solution

```typescript
// Use built-in retry and mode selection
try {
  const result = await generateObject({
    model: openai('gpt-5'),
    schema: mySchema,
    prompt: 'Generate data',
    mode: 'json',  // Force JSON mode (GPT-4 supports this)
    maxRetries: 3,  // Retry on invalid JSON
  });
} catch (error) {
  // Fallback to different model
  console.error('GPT-4 failed, trying Claude...');
  const result2 = await generateObject({
    model: anthropic('claude-3-5-sonnet-20241022'),
    schema: mySchema,
    prompt: 'Generate data',
  });
}
```

### Prevention

- Use `mode: 'json'` when available
- Prefer GPT-4/Claude for structured output
- Implement retry logic
- Validate responses
- Have fallback models

### Resources

- GitHub Issue: #4302 (Imagen 3.0 Invalid JSON)

---

## For More Errors

See complete error reference (28 total error types):
https://ai-sdk.dev/docs/reference/ai-sdk-errors

---

**Last Updated:** 2025-10-21

### references/v5-breaking-changes.md

# AI SDK v4 → v5 Migration Guide

Complete guide to breaking changes from AI SDK v4 to v5.

---

## Overview

AI SDK v5 introduced **extensive breaking changes** to improve consistency, type safety, and functionality. This guide covers all critical changes with before/after examples.

**Migration Effort:** Medium-High (2-8 hours depending on codebase size)

**Automated Migration Available:**
```bash
npx ai migrate
```

---

## Core API Changes

### 1. Parameter Renames

**Change:** `maxTokens` → `maxOutputTokens`, `providerMetadata` → `providerOptions`

**Before (v4):**
```typescript
const result = await generateText({
  model: openai.chat('gpt-4'),
  maxTokens: 500,
  providerMetadata: {
    openai: { user: 'user-123' }
  },
  prompt: 'Hello',
});
```

**After (v5):**
```typescript
const result = await generateText({
  model: openai('gpt-4'),
  maxOutputTokens: 500,
  providerOptions: {
    openai: { user: 'user-123' }
  },
  prompt: 'Hello',
});
```

**Why:** `maxOutputTokens` is clearer that it limits generated tokens, not prompt tokens. `providerOptions` better reflects that it's for provider-specific configuration.

---

### 2. Tool Definitions

**Change:** `parameters` → `inputSchema`, tool properties renamed

**Before (v4):**
```typescript
const tools = {
  weather: {
    description: 'Get weather',
    parameters: z.object({
      location: z.string(),
    }),
    execute: async (args) => {
      return { temp: 72, location: args.location };
    },
  },
};

// In tool call result:
console.log(toolCall.args);    // { location: "SF" }
console.log(toolCall.result);  // { temp: 72 }
```

**After (v5):**
```typescript
import { tool } from 'ai';

const tools = {
  weather: tool({
    description: 'Get weather',
    inputSchema: z.object({
      location: z.string(),
    }),
    execute: async ({ location }) => {
      return { temp: 72, location };
    },
  }),
};

// In tool call result:
console.log(toolCall.input);   // { location: "SF" }
console.log(toolCall.output);  // { temp: 72 }
```

**Why:** `inputSchema` clarifies it's a Zod schema. `input`/`output` are clearer than `args`/`result`.

---

### 3. Message Types

**Change:** `CoreMessage` → `ModelMessage`, `Message` → `UIMessage`

**Before (v4):**
```typescript
import { CoreMessage, convertToCoreMessages } from 'ai';

const messages: CoreMessage[] = [
  { role: 'user', content: 'Hello' },
];

const converted = convertToCoreMessages(uiMessages);
```

**After (v5):**
```typescript
import { ModelMessage, convertToModelMessages } from 'ai';

const messages: ModelMessage[] = [
  { role: 'user', content: 'Hello' },
];

const converted = convertToModelMessages(uiMessages);
```

**Why:** `ModelMessage` better reflects that these are messages for the model. `UIMessage` is for UI hooks.

---

### 4. Tool Error Handling

**Change:** `ToolExecutionError` removed, errors now appear as content parts

**Before (v4):**
```typescript
import { ToolExecutionError } from 'ai';

const tools = {
  risky: {
    execute: async (args) => {
      throw new ToolExecutionError({
        message: 'API failed',
        cause: originalError,
      });
    },
  },
};

// Error would stop execution
```

**After (v5):**
```typescript
const tools = {
  risky: tool({
    execute: async (input) => {
      // Just throw regular errors
      throw new Error('API failed');
    },
  }),
};

// Error appears as tool-error content part
// Model can see the error and retry or handle it
```

**Why:** Enables automated retry in multi-step scenarios. Model can see and respond to errors.

---

### 5. Multi-Step Execution

**Change:** `maxSteps` → `stopWhen` with conditions

**Before (v4):**
```typescript
const result = await generateText({
  model: openai.chat('gpt-4'),
  tools: { /* ... */ },
  maxSteps: 5,
  experimental_continueSteps: true,
  prompt: 'Complex task',
});
```

**After (v5):**
```typescript
import { stopWhen, stepCountIs } from 'ai';

const result = await generateText({
  model: openai('gpt-4'),
  tools: { /* ... */ },
  stopWhen: stepCountIs(5),
  prompt: 'Complex task',
});

// Or stop on specific tool:
stopWhen: hasToolCall('finalize')

// Or custom condition:
stopWhen: (step) => step.stepCount > 5 || step.hasToolCall('finish')
```

**Why:** More flexible control over when multi-step execution stops. `experimental_continueSteps` no longer needed.

---

### 6. Message Structure

**Change:** Simple `content` string → `parts` array

**Before (v4):**
```typescript
const message = {
  role: 'user',
  content: 'Hello',
};

// Tool calls embedded in message differently
```

**After (v5):**
```typescript
const message = {
  role: 'user',
  content: [
    { type: 'text', text: 'Hello' },
  ],
};

// Tool calls as parts:
const messageWithTool = {
  role: 'assistant',
  content: [
    { type: 'text', text: 'Let me check...' },
    {
      type: 'tool-call',
      toolCallId: '123',
      toolName: 'weather',
      args: { location: 'SF' },
    },
  ],
};
```

**Part Types:**
- `text`: Text content
- `file`: File attachments
- `reasoning`: Extended thinking (Claude)
- `tool-call`: Tool invocation
- `tool-result`: Tool result
- `tool-error`: Tool error (new in v5)

**Why:** Unified structure for all content types. Enables richer message formats.

---

### 7. Streaming Architecture

**Change:** Single chunk format → start/delta/end lifecycle

**Before (v4):**
```typescript
stream.on('chunk', (chunk) => {
  console.log(chunk.text);
});
```

**After (v5):**
```typescript
for await (const part of stream.fullStream) {
  if (part.type === 'text-delta') {
    console.log(part.textDelta);
  } else if (part.type === 'finish') {
    console.log('Stream finished:', part.finishReason);
  }
}

// Or use simplified textStream:
for await (const text of stream.textStream) {
  console.log(text);
}
```

**Stream Event Types:**
- `text-delta`: Text chunk
- `tool-call-delta`: Tool call chunk
- `tool-result`: Tool result
- `finish`: Stream complete
- `error`: Stream error

**Why:** Better structure for concurrent streaming and metadata.

---

### 8. Tool Streaming

**Change:** Enabled by default

**Before (v4):**
```typescript
const result = await generateText({
  model: openai.chat('gpt-4'),
  tools: { /* ... */ },
  toolCallStreaming: true,  // Opt-in
});
```

**After (v5):**
```typescript
const result = await generateText({
  model: openai('gpt-4'),
  tools: { /* ... */ },
  // Tool streaming enabled by default
});
```

**Why:** Better UX. Tools stream by default for real-time feedback.

---

### 9. Package Reorganization

**Change:** Separate packages for RSC and React

**Before (v4):**
```typescript
import { streamUI } from 'ai/rsc';
import { useChat } from 'ai/react';
import { LangChainAdapter } from 'ai';
```

**After (v5):**
```typescript
import { streamUI } from '@ai-sdk/rsc';
import { useChat } from '@ai-sdk/react';
import { LangChainAdapter } from '@ai-sdk/langchain';
```

**Install:**
```bash
npm install @ai-sdk/rsc @ai-sdk/react @ai-sdk/langchain
```

**Why:** Cleaner package structure. Easier to tree-shake unused functionality.

---

## UI Hook Changes (See ai-sdk-ui Skill)

Brief summary (detailed in `ai-sdk-ui` skill):

1. **useChat Input Management:** No longer managed by hook
2. **useChat Actions:** `append()` → `sendMessage()`
3. **useChat Props:** `initialMessages` → `messages` (controlled)
4. **StreamData Removed:** Replaced by message streams

See: `ai-sdk-ui` skill for complete UI migration guide

---

## Provider-Specific Changes

### OpenAI

**Change:** Default API changed

**Before (v4):**
```typescript
const model = openai.chat('gpt-4');  // Uses Chat Completions API
```

**After (v5):**
```typescript
const model = openai('gpt-4');  // Uses Responses API
// strictSchemas: true → strictJsonSchema: true
```

**Why:** Responses API is newer and has better features.

---

### Google

**Change:** Search grounding moved to tool

**Before (v4):**
```typescript
const model = google.generativeAI('gemini-pro', {
  googleSearchRetrieval: true,
});
```

**After (v5):**
```typescript
import { google, googleSearchRetrieval } from '@ai-sdk/google';

const result = await generateText({
  model: google('gemini-pro'),
  tools: {
    search: googleSearchRetrieval(),
  },
  prompt: 'Search for...',
});
```

**Why:** More flexible. Search is now a tool like others.

---

## Migration Checklist

- [ ] Update package versions (`ai@^5.0.76`, `@ai-sdk/openai@^2.0.53`, etc.)
- [ ] Run automated migration: `npx ai migrate`
- [ ] Review automated changes
- [ ] Update all `maxTokens` → `maxOutputTokens`
- [ ] Update `providerMetadata` → `providerOptions`
- [ ] Convert tool `parameters` → `inputSchema`
- [ ] Update tool properties: `args` → `input`, `result` → `output`
- [ ] Replace `maxSteps` with `stopWhen(stepCountIs(n))`
- [ ] Update message types: `CoreMessage` → `ModelMessage`
- [ ] Remove `ToolExecutionError` handling (just throw errors)
- [ ] Update package imports (`ai/rsc` → `@ai-sdk/rsc`)
- [ ] Test streaming behavior
- [ ] Update TypeScript types
- [ ] Test tool calling
- [ ] Test multi-step execution
- [ ] Check for message structure changes in your code
- [ ] Update any custom error handling
- [ ] Test with real API calls

---

## Common Migration Errors

### Error: "maxTokens is not a valid parameter"

**Solution:** Change to `maxOutputTokens`

### Error: "ToolExecutionError is not exported from 'ai'"

**Solution:** Remove ToolExecutionError, just throw regular errors

### Error: "Cannot find module 'ai/rsc'"

**Solution:** Install and import from `@ai-sdk/rsc`
```bash
npm install @ai-sdk/rsc
import { streamUI } from '@ai-sdk/rsc';
```

### Error: "model.chat is not a function"

**Solution:** Remove `.chat()` call
```typescript
// Before: openai.chat('gpt-4')
// After:  openai('gpt-4')
```

### Error: "maxSteps is not a valid parameter"

**Solution:** Use `stopWhen(stepCountIs(n))`

---

## Testing After Migration

```typescript
// Test basic generation
const test1 = await generateText({
  model: openai('gpt-4'),
  prompt: 'Hello',
});
console.log('✅ Basic generation:', test1.text);

// Test streaming
const test2 = streamText({
  model: openai('gpt-4'),
  prompt: 'Hello',
});
for await (const chunk of test2.textStream) {
  process.stdout.write(chunk);
}
console.log('\n✅ Streaming works');

// Test structured output
const test3 = await generateObject({
  model: openai('gpt-4'),
  schema: z.object({ name: z.string() }),
  prompt: 'Generate a person',
});
console.log('✅ Structured output:', test3.object);

// Test tools
const test4 = await generateText({
  model: openai('gpt-4'),
  tools: {
    test: tool({
      description: 'Test tool',
      inputSchema: z.object({ value: z.string() }),
      execute: async ({ value }) => ({ result: value }),
    }),
  },
  prompt: 'Use the test tool with value "hello"',
});
console.log('✅ Tools work');
```

---

## Resources

- **Official Migration Guide:** https://ai-sdk.dev/docs/migration-guides/migration-guide-5-0
- **Automated Migration:** `npx ai migrate`
- **GitHub Discussions:** https://github.com/vercel/ai/discussions
- **v5 Release Blog:** https://vercel.com/blog/ai-sdk-5

---

**Last Updated:** 2025-10-21

### rules/ai-sdk-core.md

---
paths: "**/*.ts", "**/*.tsx", package.json
---

# AI SDK v5/v6 Corrections

Claude's training may reference AI SDK v4 patterns. This project uses **AI SDK v5+**.

## Critical v4→v5 Breaking Changes

### Parameter Renames
```typescript
/* ❌ v4 (Claude may suggest this) */
maxTokens: 500
providerMetadata: { openai: { user: 'user-123' } }

/* ✅ v5 (use this) */
maxOutputTokens: 500
providerOptions: { openai: { user: 'user-123' } }
```

### Tool Definitions
```typescript
/* ❌ v4 */
tools: {
  weather: {
    parameters: z.object({ location: z.string() }),
    execute: async (args) => { /* args.location */ },
  },
}

/* ✅ v5 */
import { tool } from 'ai'
tools: {
  weather: tool({
    inputSchema: z.object({ location: z.string() }),
    execute: async ({ location }) => { /* input.location */ },
  }),
}
```

### Multi-Step Execution
```typescript
/* ❌ v4 */
maxSteps: 5

/* ✅ v5 */
import { stopWhen, stepCountIs } from 'ai'
stopWhen: stepCountIs(5)
```

### Message Types
```typescript
/* ❌ v4 */
import { CoreMessage } from 'ai'
convertToCoreMessages(messages)

/* ✅ v5 */
import { ModelMessage } from 'ai'
convertToModelMessages(messages)
```

### Package Imports
```typescript
/* ❌ v4 */
import { ... } from 'ai/rsc'
import { ... } from 'ai/react'

/* ✅ v5 */
import { ... } from '@ai-sdk/rsc'
import { ... } from '@ai-sdk/react'
```

## Cloudflare Workers Startup Fix

```typescript
/* ❌ Causes >270ms startup (exceeds 400ms limit) */
import { createWorkersAI } from 'workers-ai-provider'
const workersai = createWorkersAI({ binding: env.AI })

/* ✅ Lazy initialization inside handler */
app.post('/chat', async (c) => {
  const { createWorkersAI } = await import('workers-ai-provider')
  const workersai = createWorkersAI({ binding: c.env.AI })
})
```

## Model Names (2025)

```typescript
/* OpenAI */
openai('gpt-5')         // Latest
openai('gpt-5.1')       // Improved

/* Anthropic */
anthropic('claude-sonnet-4-5-20250929')  // Latest Sonnet
anthropic('claude-opus-4-5-20251101')    // Latest Opus

/* Google */
google('gemini-2.5-pro')
google('gemini-2.5-flash')
```

## Quick Fixes

| If Claude suggests... | Use instead... |
|----------------------|----------------|
| `maxTokens` | `maxOutputTokens` |
| `providerMetadata` | `providerOptions` |
| `parameters` (in tools) | `inputSchema` |
| `args` (in execute) | destructured input `{ location }` |
| `maxSteps: 5` | `stopWhen: stepCountIs(5)` |
| `CoreMessage` | `ModelMessage` |
| `from 'ai/rsc'` | `from '@ai-sdk/rsc'` |
| `ToolExecutionError` | `tool-error` content parts |


## [Inlined Source Files]

### .claude-plugin/plugin.json

```json
{
  "name": "ai-sdk-core",
  "description": "Build backend AI with Vercel AI SDK v6 stable. Covers Output API (replaces generateObject/streamObject), speech synthesis, transcription, embeddings, MCP tools with security guidance. Includes v4→v5 migration and 15 error solutions with workarounds. Use when: implementing AI SDK v5/v6, migrating versions, troubleshooting AI_APICallError, Workers startup issues, Output API errors, Gemini caching issues, Anthropic tool errors, MCP tools, or stream resumption failures.",
  "version": "1.0.0",
  "author": {
    "name": "Jeremy Dawes",
    "email": "jeremy@jezweb.net"
  },
  "license": "MIT",
  "repository": "https://github.com/jezweb/claude-skills",
  "keywords": [],
  "agents": []
}
```

### _meta.json

```json
{
  "owner": "veeramanikandanr48",
  "slug": "ai-sdk-core",
  "displayName": "Ai Sdk Core",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769871161364,
    "commit": "https://github.com/clawdbot/skills/commit/2411cfb26f4ab33c34dc079a2cd923b508d869dc"
  },
  "history": []
}
```

### scripts/check-versions.sh

```shell
#!/bin/bash
# Check installed AI SDK Core package versions against latest
# Usage: ./scripts/check-versions.sh

echo "==================================="
echo " AI SDK Core - Version Checker"
echo "==================================="
echo ""

packages=(
  "ai"
  "@ai-sdk/openai"
  "@ai-sdk/anthropic"
  "@ai-sdk/google"
  "workers-ai-provider"
  "zod"
)

echo "Checking package versions..."
echo ""

for package in "${packages[@]}"; do
  echo "📦 $package"

  # Get installed version
  installed=$(npm list "$package" --depth=0 2>/dev/null | grep "$package" | awk -F@ '{print $NF}')

  if [ -z "$installed" ]; then
    echo "   ❌ Not installed"
  else
    echo "   ✅ Installed: $installed"
  fi

  # Get latest version
  latest=$(npm view "$package" version 2>/dev/null)

  if [ -z "$latest" ]; then
    echo "   ⚠️  Could not fetch latest version"
  else
    echo "   📌 Latest:    $latest"

    # Compare versions
    if [ "$installed" = "$latest" ]; then
      echo "   ✨ Up to date!"
    elif [ -n "$installed" ]; then
      echo "   ⬆️  Update available"
    fi
  fi

  echo ""
done

echo "==================================="
echo " Recommended Versions (AI SDK v5)"
echo "==================================="
echo ""
echo "ai: ^5.0.76"
echo "@ai-sdk/openai: ^2.0.53"
echo "@ai-sdk/anthropic: ^2.0.0"
echo "@ai-sdk/google: ^2.0.0"
echo "workers-ai-provider: ^2.0.0"
echo "zod: ^3.23.8"
echo ""
echo "To update all packages:"
echo "npm install ai@latest @ai-sdk/openai@latest @ai-sdk/anthropic@latest @ai-sdk/google@latest workers-ai-provider@latest zod@latest"
echo ""
```

### templates/agent-with-tools.ts

```typescript
// Agent class with multiple tools
// AI SDK Core - Agent class for multi-step execution

import { Agent, tool } from 'ai';
import { anthropic } from '@ai-sdk/anthropic';
import { z } from 'zod';

// Create agent with tools
const weatherAgent = new Agent({
  model: anthropic('claude-sonnet-4-5'),
  system: 'You are a weather assistant. Always provide temperature in the user\'s preferred unit.',
  tools: {
    getWeather: tool({
      description: 'Get current weather for a location',
      inputSchema: z.object({
        location: z.string(),
      }),
      execute: async ({ location }) => {
        console.log(`[Tool] Getting weather for ${location}...`);
        // Simulate API call
        return {
          location,
          temperature: 72,
          condition: 'sunny',
          humidity: 65,
          unit: 'fahrenheit',
        };
      },
    }),

    convertTemp: tool({
      description: 'Convert temperature between Fahrenheit and Celsius',
      inputSchema: z.object({
        fahrenheit: z.number(),
      }),
      execute: async ({ fahrenheit }) => {
        console.log(`[Tool] Converting ${fahrenheit}°F to Celsius...`);
        const celsius = Math.round(((fahrenheit - 32) * 5 / 9) * 10) / 10;
        return { celsius };
      },
    }),

    getAirQuality: tool({
      description: 'Get air quality index for a location',
      inputSchema: z.object({
        location: z.string(),
      }),
      execute: async ({ location }) => {
        console.log(`[Tool] Getting air quality for ${location}...`);
        // Simulate API call
        return {
          location,
          aqi: 42,
          level: 'good',
          pollutants: {
            pm25: 8,
            pm10: 15,
            o3: 35,
          },
        };
      },
    }),
  },
});

async function main() {
  console.log('Starting agent conversation...\n');

  const result = await weatherAgent.run({
    messages: [
      {
        role: 'user',
        content: 'What is the weather in San Francisco? Tell me in Celsius and include air quality.',
      },
    ],
  });

  console.log('\n--- Agent Response ---');
  console.log(result.text);

  console.log('\n--- Execution Summary ---');
  console.log('Total steps:', result.steps);
  console.log('Tools used:', result.toolCalls?.map(tc => tc.toolName).join(', ') || 'none');
}

main().catch(console.error);
```

### templates/anthropic-setup.ts

```typescript
// Anthropic provider configuration
// AI SDK Core - Anthropic (Claude) setup and usage

import { generateText } from 'ai';
import { anthropic } from '@ai-sdk/anthropic';

async function main() {
  console.log('=== Anthropic (Claude) Provider Setup ===\n');

  // Method 1: Use environment variable (recommended)
  // ANTHROPIC_API_KEY=sk-ant-...
  const model1 = anthropic('claude-sonnet-4-5');

  // Method 2: Explicit API key
  const model2 = anthropic('claude-sonnet-4-5', {
    apiKey: process.env.ANTHROPIC_API_KEY,
  });

  // Available models (Claude 4.x family - current)
  const models = {
    sonnet45: anthropic('claude-sonnet-4-5'),  // Latest, recommended
    opus4: anthropic('claude-opus-4-0'),       // Highest intelligence
    haiku45: anthropic('claude-haiku-4-5'),    // Fastest
  };

  // Legacy models (Claude 3.x - deprecated, use Claude 4.x instead)
  // const legacyModels = {
  //   sonnet35: anthropic('claude-3-5-sonnet-20241022'),
  //   opus3: anthropic('claude-3-opus-20240229'),
  //   haiku3: anthropic('claude-3-haiku-20240307'),
  // };

  // Example: Generate text with Claude
  console.log('Generating text with Claude Sonnet 4.5...\n');

  const result = await generateText({
    model: models.sonnet45,
    prompt: 'Explain what makes Claude different from other AI assistants in 2 sentences.',
    maxOutputTokens: 150,
  });

  console.log('Response:', result.text);
  console.log('\nUsage:');
  console.log('- Prompt tokens:', result.usage.promptTokens);
  console.log('- Completion tokens:', result.usage.completionTokens);
  console.log('- Total tokens:', result.usage.totalTokens);

  // Example: Long context handling
  console.log('\n=== Long Context Example ===\n');

  const longContextResult = await generateText({
    model: models.sonnet45,
    messages: [
      {
        role: 'user',
        content: 'I will give you a long document to analyze. Here it is: ' + 'Lorem ipsum '.repeat(1000),
      },
      {
        role: 'user',
        content: 'Now summarize the key points.',
      },
    ],
    maxOutputTokens: 200,
  });

  console.log('Long context summary:', longContextResult.text);

  // Model selection guide
  console.log('\n=== Model Selection Guide ===');
  console.log('- Claude Sonnet 4.5: Latest model, best balance (recommended)');
  console.log('- Claude Opus 4.0: Highest intelligence for complex reasoning');
  console.log('- Claude Haiku 4.5: Fastest and most cost-effective');
  console.log('\nAll Claude 4.x models support extended context windows');
  console.log('Note: Claude 3.x models deprecated in 2025, use Claude 4.x instead');
}

main().catch(console.error);
```

### templates/cloudflare-worker-integration.ts

```typescript
// Cloudflare Workers with workers-ai-provider
// AI SDK Core - Cloudflare Workers AI integration

import { Hono } from 'hono';
import { generateText, streamText } from 'ai';
import { createWorkersAI } from 'workers-ai-provider';

// Environment interface for Workers AI binding
interface Env {
  AI: Ai;
}

const app = new Hono<{ Bindings: Env }>();

// Example 1: Basic text generation
app.post('/chat', async (c) => {
  // IMPORTANT: Create provider inside handler to avoid startup overhead
  const workersai = createWorkersAI({ binding: c.env.AI });

  const { message } = await c.req.json();

  const result = await generateText({
    model: workersai('@cf/meta/llama-3.1-8b-instruct'),
    prompt: message,
    maxOutputTokens: 500,
  });

  return c.json({ response: result.text });
});

// Example 2: Streaming response
app.post('/chat/stream', async (c) => {
  const workersai = createWorkersAI({ binding: c.env.AI });

  const { message } = await c.req.json();

  const stream = streamText({
    model: workersai('@cf/meta/llama-3.1-8b-instruct'),
    prompt: message,
  });

  // Return stream to client
  return stream.toDataStreamResponse();
});

// Example 3: Structured output
app.post('/extract', async (c) => {
  const workersai = createWorkersAI({ binding: c.env.AI });

  const { generateObject } = await import('ai');
  const { z } = await import('zod');

  const { text } = await c.req.json();

  const result = await generateObject({
    model: workersai('@cf/meta/llama-3.1-8b-instruct'),
    schema: z.object({
      summary: z.string(),
      keyPoints: z.array(z.string()),
    }),
    prompt: `Extract key information from: ${text}`,
  });

  return c.json(result.object);
});

// Example 4: Health check
app.get('/health', (c) => {
  return c.json({ status: 'ok', ai: 'ready' });
});

export default app;

/*
 * wrangler.jsonc configuration:
 *
 * {
 *   "name": "ai-sdk-worker",
 *   "compatibility_date": "2025-10-21",
 *   "main": "src/index.ts",
 *   "ai": {
 *     "binding": "AI"
 *   }
 * }
 */

/*
 * IMPORTANT NOTES:
 *
 * 1. Startup Optimization:
 *    - Move `createWorkersAI` inside handlers (not top-level)
 *    - Avoid importing complex Zod schemas at top level
 *    - Monitor startup time (must be <400ms)
 *
 * 2. Available Models:
 *    - @cf/meta/llama-3.1-8b-instruct (recommended)
 *    - @cf/meta/llama-3.1-70b-instruct
 *    - @cf/mistral/mistral-7b-instruct-v0.1
 *    - See: https://developers.cloudflare.com/workers-ai/models/
 *
 * 3. When to use workers-ai-provider:
 *    - Multi-provider scenarios (OpenAI + Workers AI)
 *    - Using AI SDK UI hooks
 *    - Need consistent API across providers
 *
 * 4. When to use native binding:
 *    - Cloudflare-only deployment
 *    - Maximum performance
 *    - See: cloudflare-workers-ai skill
 *
 * 5. Testing:
 *    npx wrangler dev
 *    curl -X POST http://localhost:8787/chat \
 *      -H "Content-Type: application/json" \
 *      -d '{"message": "Hello!"}'
 *
 * 6. Deployment:
 *    npx wrangler deploy
 */
```

### templates/generate-object-zod.ts

```typescript
// Structured output with Zod schema validation
// AI SDK Core - generateObject() with Zod

import { generateObject } from 'ai';
import { openai } from '@ai-sdk/openai';
import { z } from 'zod';

// Define Zod schema
const PersonSchema = z.object({
  name: z.string().describe('Person full name'),
  age: z.number().describe('Person age in years'),
  role: z.enum(['engineer', 'designer', 'manager', 'other']).describe('Job role'),
  skills: z.array(z.string()).describe('List of technical skills'),
  experience: z.object({
    years: z.number(),
    companies: z.array(z.string()),
  }),
});

async function main() {
  const result = await generateObject({
    model: openai('gpt-4'),
    schema: PersonSchema,
    prompt: 'Generate a profile for a senior software engineer with 8 years of experience.',
  });

  console.log('Generated object:');
  console.log(JSON.stringify(result.object, null, 2));

  // TypeScript knows the exact type
  console.log('\nAccessing typed properties:');
  console.log('Name:', result.object.name);
  console.log('Skills:', result.object.skills.join(', '));
  console.log('Years of experience:', result.object.experience.years);
}

main().catch(console.error);
```

### templates/generate-text-basic.ts

```typescript
// Simple text generation with OpenAI
// AI SDK Core - generateText() basic example

import { generateText } from 'ai';
import { openai } from '@ai-sdk/openai';

async function main() {
  const result = await generateText({
    model: openai('gpt-4-turbo'),
    prompt: 'What is TypeScript? Explain in 2 sentences.',
    maxOutputTokens: 100,
    temperature: 0.7,
  });

  console.log('Generated text:', result.text);
  console.log('Tokens used:', result.usage.totalTokens);
  console.log('Finish reason:', result.finishReason);
}

main().catch(console.error);
```

### templates/google-setup.ts

```typescript
// Google provider configuration
// AI SDK Core - Google (Gemini) setup and usage

import { generateText } from 'ai';
import { google } from '@ai-sdk/google';

async function main() {
  console.log('=== Google (Gemini) Provider Setup ===\n');

  // Method 1: Use environment variable (recommended)
  // GOOGLE_GENERATIVE_AI_API_KEY=...
  const model1 = google('gemini-2.5-pro');

  // Method 2: Explicit API key
  const model2 = google('gemini-2.5-pro', {
    apiKey: process.env.GOOGLE_GENERATIVE_AI_API_KEY,
  });

  // Available models
  const models = {
    pro: google('gemini-2.5-pro'), // Best for reasoning
    flash: google('gemini-2.5-flash'), // Fast and efficient
    flashLite: google('gemini-2.5-flash-lite'), // Ultra-fast (if available)
  };

  // Example: Generate text with Gemini
  console.log('Generating text with Gemini 2.5 Pro...\n');

  const result = await generateText({
    model: models.pro,
    prompt: 'Explain what makes Gemini good at multimodal tasks in 2 sentences.',
    maxOutputTokens: 150,
  });

  console.log('Response:', result.text);
  console.log('\nUsage:');
  console.log('- Prompt tokens:', result.usage.promptTokens);
  console.log('- Completion tokens:', result.usage.completionTokens);
  console.log('- Total tokens:', result.usage.totalTokens);

  // Example: Structured output with Gemini
  console.log('\n=== Structured Output Example ===\n');

  const { generateObject } = await import('ai');
  const { z } = await import('zod');

  const structuredResult = await generateObject({
    model: models.pro,
    schema: z.object({
      title: z.string(),
      summary: z.string(),
      keyPoints: z.array(z.string()),
    }),
    prompt: 'Summarize the benefits of using Gemini AI.',
  });

  console.log('Structured output:');
  console.log(JSON.stringify(structuredResult.object, null, 2));

  // Error handling example
  console.log('\n=== Error Handling ===\n');

  try {
    const result2 = await generateText({
      model: google('gemini-2.5-pro'),
      prompt: 'Hello',
    });
    console.log('Success:', result2.text);
  } catch (error: any) {
    if (error.message?.includes('SAFETY')) {
      console.error('Error: Content filtered by safety settings');
    } else if (error.message?.includes('QUOTA_EXCEEDED')) {
      console.error('Error: API quota exceeded');
    } else {
      console.error('Error:', error.message);
    }
  }

  // Model selection guide
  console.log('\n=== Model Selection Guide ===');
  console.log('- Gemini 2.5 Pro: Best for complex reasoning and analysis');
  console.log('- Gemini 2.5 Flash: Fast and cost-effective for most tasks');
  console.log('- Gemini 2.5 Flash Lite: Ultra-fast for simple tasks');
  console.log('\nGemini has generous free tier limits and excels at multimodal tasks');
}

main().catch(console.error);
```

### templates/multi-step-execution.ts

```typescript
// Multi-step execution with stopWhen conditions
// AI SDK Core - Control multi-step workflows

import { generateText, tool, stopWhen, stepCountIs, hasToolCall } from 'ai';
import { openai } from '@ai-sdk/openai';
import { z } from 'zod';

async function example1_stepCount() {
  console.log('=== Example 1: Stop after N steps ===\n');

  const result = await generateText({
    model: openai('gpt-4'),
    tools: {
      research: tool({
        description: 'Research a topic',
        inputSchema: z.object({ topic: z.string() }),
        execute: async ({ topic }) => {
          console.log(`[Tool] Researching ${topic}...`);
          return { info: `Research data about ${topic}` };
        },
      }),
      analyze: tool({
        description: 'Analyze research data',
        inputSchema: z.object({ data: z.string() }),
        execute: async ({ data }) => {
          console.log(`[Tool] Analyzing data...`);
          return { analysis: `Analysis of ${data}` };
        },
      }),
    },
    prompt: 'Research TypeScript and analyze the findings.',
    stopWhen: stepCountIs(3), // Stop after 3 steps
  });

  console.log('\nResult:', result.text);
  console.log('Steps taken:', result.steps);
}

async function example2_specificTool() {
  console.log('\n=== Example 2: Stop when specific tool called ===\n');

  const result = await generateText({
    model: openai('gpt-4'),
    tools: {
      search: tool({
        description: 'Search for information',
        inputSchema: z.object({ query: z.string() }),
        execute: async ({ query }) => {
          console.log(`[Tool] Searching for: ${query}`);
          return { results: `Search results for ${query}` };
        },
      }),
      summarize: tool({
        description: 'Create final summary',
        inputSchema: z.object({ content: z.string() }),
        execute: async ({ content }) => {
          console.log(`[Tool] Creating summary...`);
          return { summary: `Summary of ${content}` };
        },
      }),
    },
    prompt: 'Search for information about AI and create a summary.',
    stopWhen: hasToolCall('summarize'), // Stop when summarize is called
  });

  console.log('\nResult:', result.text);
  console.log('Final tool called:', result.toolCalls?.[result.toolCalls.length - 1]?.toolName);
}

async function example3_customCondition() {
  console.log('\n=== Example 3: Custom stop condition ===\n');

  const result = await generateText({
    model: openai('gpt-4'),
    tools: {
      calculate: tool({
        description: 'Perform calculation',
        inputSchema: z.object({ expression: z.string() }),
        execute: async ({ expression }) => {
          console.log(`[Tool] Calculating: ${expression}`);
          return { result: 42 };
        },
      }),
      finish: tool({
        description: 'Mark task as complete',
        inputSchema: z.object({ status: z.string() }),
        execute: async ({ status }) => {
          console.log(`[Tool] Finishing with status: ${status}`);
          return { done: true };
        },
      }),
    },
    prompt: 'Solve a math problem and finish.',
    stopWhen: (step) => {
      // Stop if:
      // - More than 5 steps, OR
      // - 'finish' tool was called
      return step.stepCount > 5 || step.hasToolCall('finish');
    },
  });

  console.log('\nResult:', result.text);
  console.log('Stopped at step:', result.steps);
}

async function main() {
  await example1_stepCount();
  await example2_specificTool();
  await example3_customCondition();
}

main().catch(console.error);
```

### templates/nextjs-server-action.ts

```typescript
// Next.js Server Action with AI SDK
// AI SDK Core - Server Actions for Next.js App Router

'use server';

import { generateObject, generateText } from 'ai';
import { openai } from '@ai-sdk/openai';
import { z } from 'zod';

// Example 1: Simple text generation
export async function generateStory(theme: string) {
  const result = await generateText({
    model: openai('gpt-4-turbo'),
    prompt: `Write a short story about: ${theme}`,
    maxOutputTokens: 500,
  });

  return result.text;
}

// Example 2: Structured output (recipe generation)
export async function generateRecipe(ingredients: string[]) {
  const RecipeSchema = z.object({
    name: z.string(),
    description: z.string(),
    ingredients: z.array(
      z.object({
        name: z.string(),
        amount: z.string(),
      })
    ),
    instructions: z.array(z.string()),
    cookingTime: z.number().describe('Cooking time in minutes'),
    servings: z.number(),
  });

  const result = await generateObject({
    model: openai('gpt-4'),
    schema: RecipeSchema,
    prompt: `Create a recipe using these ingredients: ${ingredients.join(', ')}`,
  });

  return result.object;
}

// Example 3: Data extraction
export async function extractContactInfo(text: string) {
  const ContactSchema = z.object({
    name: z.string().optional(),
    email: z.string().email().optional(),
    phone: z.string().optional(),
    company: z.string().optional(),
  });

  const result = await generateObject({
    model: openai('gpt-4'),
    schema: ContactSchema,
    prompt: `Extract contact information from this text: ${text}`,
  });

  return result.object;
}

// Example 4: Error handling in Server Action
export async function generateWithErrorHandling(prompt: string) {
  try {
    const result = await generateText({
      model: openai('gpt-4-turbo'),
      prompt,
      maxOutputTokens: 200,
    });

    return { success: true, data: result.text };
  } catch (error: any) {
    console.error('AI generation error:', error);

    return {
      success: false,
      error: 'Failed to generate response. Please try again.',
    };
  }
}

/*
 * Usage in Client Component:
 *
 * 'use client';
 *
 * import { useState } from 'react';
 * import { generateStory, generateRecipe } from './actions';
 *
 * export default function AIForm() {
 *   const [result, setResult] = useState('');
 *   const [loading, setLoading] = useState(false);
 *
 *   async function handleGenerateStory(formData: FormData) {
 *     setLoading(true);
 *     const theme = formData.get('theme') as string;
 *     const story = await generateStory(theme);
 *     setResult(story);
 *     setLoading(false);
 *   }
 *
 *   async function handleGenerateRecipe(formData: FormData) {
 *     setLoading(true);
 *     const ingredients = (formData.get('ingredients') as string).split(',');
 *     const recipe = await generateRecipe(ingredients);
 *     setResult(JSON.stringify(recipe, null, 2));
 *     setLoading(false);
 *   }
 *
 *   return (
 *     <div>
 *       <form action={handleGenerateStory}>
 *         <input name="theme" placeholder="Story theme" required />
 *         <button disabled={loading}>Generate Story</button>
 *       </form>
 *
 *       <form action={handleGenerateRecipe}>
 *         <input name="ingredients" placeholder="flour, eggs, sugar" required />
 *         <button disabled={loading}>Generate Recipe</button>
 *       </form>
 *
 *       {result && <pre>{result}</pre>}
 *     </div>
 *   );
 * }
 */

/*
 * File Structure:
 *
 * app/
 * ├── actions.ts              # This file (Server Actions)
 * ├── page.tsx                # Client component using actions
 * └── api/
 *     └── chat/
 *         └── route.ts        # Alternative: API Route for streaming
 *
 * Note: Server Actions are recommended for mutations and non-streaming AI calls.
 * For streaming, use API Routes with streamText().toDataStreamResponse()
 */

/*
 * Environment Variables (.env.local):
 *
 * OPENAI_API_KEY=sk-...
 * ANTHROPIC_API_KEY=sk-ant-...
 * GOOGLE_GENERATIVE_AI_API_KEY=...
 */
```

### templates/openai-setup.ts

```typescript
// OpenAI provider configuration
// AI SDK Core - OpenAI setup and usage

import { generateText } from 'ai';
import { openai } from '@ai-sdk/openai';

async function main() {
  console.log('=== OpenAI Provider Setup ===\n');

  // Method 1: Use environment variable (recommended)
  // OPENAI_API_KEY=sk-...
  const model1 = openai('gpt-4-turbo');

  // Method 2: Explicit API key
  const model2 = openai('gpt-4', {
    apiKey: process.env.OPENAI_API_KEY,
  });

  // Available models (latest)
  const models = {
    gpt51: openai('gpt-5.1'),            // Latest flagship model (Nov 2025)
    gpt5Pro: openai('gpt-5-pro'),        // Advanced reasoning
    gpt41: openai('gpt-4.1'),            // Latest GPT-4 series
    o3: openai('o3'),                    // Reasoning model
    gpt4Turbo: openai('gpt-4-turbo'),    // Previous generation (still excellent)
    gpt35Turbo: openai('gpt-3.5-turbo'), // Fast, cost-effective
  };

  // Older models (still functional)
  // const olderModels = {
  //   gpt5: openai('gpt-5'),      // Superseded by gpt-5.1
  //   gpt4: openai('gpt-4'),      // Use gpt-4-turbo instead
  // };

  // Example: Generate text with GPT-4
  console.log('Generating text with GPT-4 Turbo...\n');

  const result = await generateText({
    model: models.gpt4Turbo,
    prompt: 'Explain the difference between GPT-3.5 and GPT-4 in one sentence.',
    maxOutputTokens: 100,
  });

  console.log('Response:', result.text);
  console.log('\nUsage:');
  console.log('- Prompt tokens:', result.usage.promptTokens);
  console.log('- Completion tokens:', result.usage.completionTokens);
  console.log('- Total tokens:', result.usage.totalTokens);

  // Example: Error handling
  console.log('\n=== Error Handling ===\n');

  try {
    const result2 = await generateText({
      model: openai('gpt-4-turbo'),
      prompt: 'Hello',
    });
    console.log('Success:', result2.text);
  } catch (error: any) {
    if (error.statusCode === 401) {
      console.error('Error: Invalid API key');
    } else if (error.statusCode === 429) {
      console.error('Error: Rate limit exceeded');
    } else if (error.statusCode >= 500) {
      console.error('Error: OpenAI server issue');
    } else {
      console.error('Error:', error.message);
    }
  }

  // Model selection guide
  console.log('\n=== Model Selection Guide ===');
  console.log('- gpt-5.1: Latest flagship model (November 2025)');
  console.log('- gpt-5-pro: Advanced reasoning and complex tasks');
  console.log('- o3: Specialized reasoning model');
  console.log('- gpt-4.1: Latest GPT-4 series, excellent quality');
  console.log('- gpt-4-turbo: Previous generation, still very capable');
  console.log('- gpt-3.5-turbo: Fast and cost-effective for simple tasks');
}

main().catch(console.error);
```

### templates/package.json

```json
{
  "name": "ai-sdk-core-example",
  "version": "1.0.0",
  "type": "module",
  "description": "AI SDK Core examples - Backend AI with generateText, streamText, generateObject, and tools",
  "scripts": {
    "dev": "tsx watch src/index.ts",
    "build": "tsc",
    "start": "node dist/index.js",
    "type-check": "tsc --noEmit"
  },
  "dependencies": {
    "ai": "^5.0.95",
    "@ai-sdk/openai": "^2.0.68",
    "@ai-sdk/anthropic": "^2.0.45",
    "@ai-sdk/google": "^2.0.38",
    "workers-ai-provider": "^2.0.0",
    "zod": "^3.23.8"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "tsx": "^4.7.0",
    "typescript": "^5.3.3"
  },
  "keywords": [
    "ai",
    "ai-sdk",
    "vercel",
    "openai",
    "anthropic",
    "google",
    "gemini",
    "claude",
    "gpt-4",
    "llm",
    "text-generation",
    "structured-output",
    "zod"
  ],
  "author": "",
  "license": "MIT"
}
```

### templates/stream-object-zod.ts

```typescript
// Streaming structured output with partial updates
// AI SDK Core - streamObject() with Zod

import { streamObject } from 'ai';
import { google } from '@ai-sdk/google';
import { z } from 'zod';

// Define schema for RPG characters
const CharacterSchema = z.object({
  characters: z.array(
    z.object({
      name: z.string(),
      class: z.enum(['warrior', 'mage', 'rogue', 'cleric']),
      level: z.number(),
      stats: z.object({
        hp: z.number(),
        mana: z.number(),
        strength: z.number(),
        intelligence: z.number(),
      }),
      inventory: z.array(z.string()),
    })
  ),
});

async function main() {
  const stream = streamObject({
    model: google('gemini-2.5-pro'),
    schema: CharacterSchema,
    prompt: 'Generate 3 diverse RPG characters with complete stats and starting inventory.',
  });

  console.log('Streaming structured object (partial updates):');
  console.log('---\n');

  // Stream partial object updates
  for await (const partialObject of stream.partialObjectStream) {
    console.clear(); // Clear console for visual effect
    console.log('Current partial object:');
    console.log(JSON.stringify(partialObject, null, 2));
  }

  // Get final complete object
  const result = await stream.result;

  console.log('\n---');
  console.log('Final complete object:');
  console.log(JSON.stringify(result.object, null, 2));
  console.log('\nCharacter count:', result.object.characters.length);
}

main().catch(console.error);
```

### templates/stream-text-chat.ts

```typescript
// Streaming chat with messages
// AI SDK Core - streamText() with chat messages

import { streamText } from 'ai';
import { anthropic } from '@ai-sdk/anthropic';

async function main() {
  const stream = streamText({
    model: anthropic('claude-sonnet-4-5'),
    messages: [
      {
        role: 'system',
        content: 'You are a helpful assistant that writes concise responses.',
      },
      {
        role: 'user',
        content: 'Tell me a short story about AI and humanity working together.',
      },
    ],
    maxOutputTokens: 500,
  });

  console.log('Streaming response:');
  console.log('---');

  // Stream text chunks to console
  for await (const chunk of stream.textStream) {
    process.stdout.write(chunk);
  }

  console.log('\n---');

  // Get final result with metadata
  const result = await stream.result;
  console.log('\nTokens used:', result.usage.totalTokens);
  console.log('Finish reason:', result.finishReason);
}

main().catch(console.error);
```

### templates/tools-basic.ts

```typescript
// Basic tool calling example
// AI SDK Core - Tool calling with generateText()

import { generateText, tool } from 'ai';
import { openai } from '@ai-sdk/openai';
import { z } from 'zod';

async function main() {
  const result = await generateText({
    model: openai('gpt-4'),
    tools: {
      weather: tool({
        description: 'Get the current weather for a location',
        inputSchema: z.object({
          location: z.string().describe('City name, e.g. "San Francisco"'),
          unit: z.enum(['celsius', 'fahrenheit']).optional().describe('Temperature unit'),
        }),
        execute: async ({ location, unit = 'fahrenheit' }) => {
          // Simulate API call to weather service
          console.log(`[Tool] Fetching weather for ${location}...`);

          // In production, call real weather API here
          const mockWeather = {
            location,
            temperature: unit === 'celsius' ? 22 : 72,
            condition: 'sunny',
            humidity: 65,
            unit,
          };

          return mockWeather;
        },
      }),
      convertTemperature: tool({
        description: 'Convert temperature between Celsius and Fahrenheit',
        inputSchema: z.object({
          value: z.number(),
          from: z.enum(['celsius', 'fahrenheit']),
          to: z.enum(['celsius', 'fahrenheit']),
        }),
        execute: async ({ value, from, to }) => {
          console.log(`[Tool] Converting ${value}°${from} to ${to}...`);

          if (from === to) return { value, unit: to };

          let result: number;
          if (from === 'celsius' && to === 'fahrenheit') {
            result = (value * 9 / 5) + 32;
          } else {
            result = (value - 32) * 5 / 9;
          }

          return { value: Math.round(result * 10) / 10, unit: to };
        },
      }),
    },
    prompt: 'What is the weather in Tokyo? Please tell me in Celsius.',
    maxOutputTokens: 200,
  });

  console.log('\n--- AI Response ---');
  console.log(result.text);

  console.log('\n--- Tool Calls ---');
  console.log('Number of tool calls:', result.toolCalls?.length || 0);
  if (result.toolCalls) {
    result.toolCalls.forEach((call, i) => {
      console.log(`\n${i + 1}. ${call.toolName}`);
      console.log('   Input:', JSON.stringify(call.input));
      console.log('   Output:', JSON.stringify(call.output));
    });
  }
}

main().catch(console.error);
```

