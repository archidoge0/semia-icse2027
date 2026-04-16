---
name: swift-mlx-lm
description: MLX Swift LM - Run LLMs and VLMs on Apple Silicon using MLX. Covers local inference, streaming, tool calling, LoRA fine-tuning, and embeddings.
triggers:
  - mlx
  - mlx-swift
  - mlx-lm
  - apple silicon llm
  - local llm swift
  - vision language model swift
  - lora training swift
---

# mlx-swift-lm Skill

## 1. Overview & Triggers

mlx-swift-lm is a Swift package for running Large Language Models (LLMs) and Vision-Language Models (VLMs) on Apple Silicon using MLX. It supports local inference, fine-tuning via LoRA/DoRA, and embeddings generation.

### When to Use This Skill
- Running LLM/VLM inference on macOS/iOS with Apple Silicon
- Streaming text generation from local models
- Vision tasks with images/video (VLMs)
- Tool calling / function calling with models
- LoRA adapter training and fine-tuning
- Text embeddings for RAG/semantic search

### Architecture Overview
```
MLXLMCommon     - Core infrastructure (ModelContainer, ChatSession, KVCache, etc.)
MLXLLM          - Text-only LLM support (Llama, Qwen, Gemma, Phi, DeepSeek, etc. - examples, not exhaustive)
MLXVLM          - Vision-Language Models (Qwen2-VL, PaliGemma, Gemma3, etc. - examples, not exhaustive)
Embedders       - Embedding models (BGE, Nomic, MiniLM)
```

## 2. Key File Reference

| Purpose | File Path |
|---------|-----------|
| Thread-safe model wrapper | `Libraries/MLXLMCommon/ModelContainer.swift` |
| Simplified chat API | `Libraries/MLXLMCommon/ChatSession.swift` |
| Generation & streaming | `Libraries/MLXLMCommon/Evaluate.swift` |
| KV cache types | `Libraries/MLXLMCommon/KVCache.swift` |
| Model configuration | `Libraries/MLXLMCommon/ModelConfiguration.swift` |
| Chat message types | `Libraries/MLXLMCommon/Chat.swift` |
| Tool call processing | `Libraries/MLXLMCommon/Tool/ToolCallFormat.swift` |
| Concurrency utilities | `Libraries/MLXLMCommon/Utilities/SerialAccessContainer.swift` |
| LLM factory & registry | `Libraries/MLXLLM/LLMModelFactory.swift` |
| VLM factory & registry | `Libraries/MLXVLM/VLMModelFactory.swift` |
| LoRA configuration | `Libraries/MLXLMCommon/Adapters/LoRA/LoRAContainer.swift` |
| LoRA training | `Libraries/MLXLLM/LoraTrain.swift` |

## 3. Quick Start

### LLM Chat (Simplest API)

```swift
import MLXLLM
import MLXLMCommon

// Load model (downloads from HuggingFace automatically)
let modelContainer = try await LLMModelFactory.shared.loadContainer(
    configuration: .init(id: "mlx-community/Qwen3-4B-4bit")
)

// Create chat session
let session = ChatSession(modelContainer)

// Single response
let response = try await session.respond(to: "What is Swift?")
print(response)

// Streaming response
for try await chunk in session.streamResponse(to: "Explain concurrency") {
    print(chunk, terminator: "")
}
```

### VLM with Image

```swift
import MLXVLM
import MLXLMCommon

let modelContainer = try await VLMModelFactory.shared.loadContainer(
    configuration: .init(id: "mlx-community/Qwen2-VL-2B-Instruct-4bit")
)

let session = ChatSession(modelContainer)

// With image (video is also an optional parameter)
let image = UserInput.Image.url(imageURL)
let response = try await session.respond(
    to: "Describe this image",
    image: image,
    video: nil  // Optional video parameter
)
```

### Embeddings

```swift
import Embedders

// Note: Embedders uses loadModelContainer() helper (not a factory pattern)
let container = try await loadModelContainer(
    configuration: ModelConfiguration(id: "mlx-community/bge-small-en-v1.5-mlx")
)

let embeddings = await container.perform { model, tokenizer, pooler in
    let tokens = tokenizer.encode(text: "Hello world")
    let input = MLXArray(tokens).expandedDimensions(axis: 0)
    let output = model(input)
    let pooled = pooler(output, normalize: true)
    eval(pooled)
    return pooled
}
```

## 4. Primary Workflow: LLM Inference

### ChatSession API (Recommended)

`ChatSession` manages conversation history and KV cache automatically:

```swift
let session = ChatSession(
    modelContainer,
    instructions: "You are a helpful assistant",  // System prompt
    generateParameters: GenerateParameters(
        maxTokens: 500,
        temperature: 0.7
    )
)

// Multi-turn conversation (history preserved automatically)
let r1 = try await session.respond(to: "What is 2+2?")
let r2 = try await session.respond(to: "And if you multiply that by 3?")

// Clear session to start fresh
await session.clear()
```

### Streaming with generate()

For lower-level control, use `generate()` directly:

```swift
let input = try await modelContainer.prepare(input: UserInput(prompt: .text("Hello")))
let stream = try await modelContainer.generate(input: input, parameters: GenerateParameters())

for await generation in stream {
    switch generation {
    case .chunk(let text):
        print(text, terminator: "")
    case .info(let info):
        print("\n\(info.tokensPerSecond) tok/s")
    case .toolCall(let call):
        // Handle tool call
        break
    }
}
```

### Tool Calling

```swift
// 1. Define tool
struct WeatherInput: Codable { let location: String }
struct WeatherOutput: Codable { let temperature: Double; let conditions: String }

let weatherTool = Tool<WeatherInput, WeatherOutput>(
    name: "get_weather",
    description: "Get current weather",
    parameters: [.required("location", type: .string, description: "City name")]
) { input in
    WeatherOutput(temperature: 22.0, conditions: "Sunny")
}

// 2. Include tool schema in request
let input = UserInput(
    prompt: .text("What's the weather in Tokyo?"),
    tools: [weatherTool.schema]
)

// 3. Handle tool calls in generation stream
for await generation in try await modelContainer.generate(input: input, parameters: params) {
    switch generation {
    case .chunk(let text): print(text)
    case .toolCall(let call):
        let result = try await call.execute(with: weatherTool)
        print("Weather: \(result.conditions)")
    case .info: break
    }
}
```

See [references/tool-calling.md](references/tool-calling.md) for multi-turn and feeding results back.

### GenerateParameters

```swift
let params = GenerateParameters(
    maxTokens: 1000,           // nil = unlimited
    maxKVSize: 4096,           // Sliding window (uses RotatingKVCache)
    kvBits: 4,                 // Quantized cache (4 or 8 bit)
    temperature: 0.7,          // 0 = greedy/argmax
    topP: 0.9,                 // Nucleus sampling
    repetitionPenalty: 1.1,    // Penalize repeats
    repetitionContextSize: 20  // Window for penalty
)
```

### Prompt Caching / History Re-hydration

Restore chat from persisted history:

```swift
let history: [Chat.Message] = [
    .system("You are helpful"),
    .user("Hello"),
    .assistant("Hi there!")
]

let session = ChatSession(
    modelContainer,
    history: history
)
// Continues from this point
```

## 5. Secondary Workflow: VLM Inference

### Image Input Types

```swift
// From URL (file or remote)
let image = UserInput.Image.url(fileURL)

// From CIImage
let image = UserInput.Image.ciImage(ciImage)

// From MLXArray directly
let image = UserInput.Image.array(mlxArray)
```

### Video Input

```swift
// From URL (file or remote)
let video = UserInput.Video.url(videoURL)

// From AVFoundation asset
let video = UserInput.Video.avAsset(avAsset)

// From pre-extracted frames
let video = UserInput.Video.frames(videoFrames)

let response = try await session.respond(
    to: "What happens in this video?",
    video: video
)
```

### Multiple Images

```swift
let images: [UserInput.Image] = [
    .url(url1),
    .url(url2)
]

let response = try await session.respond(
    to: "Compare these two images",
    images: images,
    videos: []
)
```

### VLM-Specific Processing

```swift
let session = ChatSession(
    modelContainer,
    processing: UserInput.Processing(
        resize: CGSize(width: 512, height: 512)  // Resize images
    )
)
```

## 6. Best Practices

### DO

```swift
// DO: Use ChatSession for multi-turn conversations
let session = ChatSession(modelContainer)

// DO: Use AsyncStream APIs (modern, Swift concurrency)
for try await chunk in session.streamResponse(to: prompt) { ... }

// DO: Check Task.isCancelled in long-running loops
for try await generation in stream {
    if Task.isCancelled { break }
    // process generation
}

// DO: Use ModelContainer.perform() for thread-safe access
await modelContainer.perform { context in
    // Access model, tokenizer safely
    let tokens = try context.tokenizer.applyChatTemplate(messages: messages)
    return tokens
}

// DO: When breaking early from generation, use generateTask() to get a task handle
// This is the lower-level API used internally by ChatSession
let (stream, task) = generateTask(...)  // Returns (AsyncStream, Task)

for await item in stream {
    if shouldStop { break }
}
await task.value  // Ensures KV cache cleanup before next generation
```

> `generateTask()` is defined in `Evaluate.swift`. Most users should use `ChatSession` which handles this internally.

### DON'T

```swift
// DON'T: Share MLXArray across tasks (not Sendable)
let array = MLXArray(...)
Task { array.sum() }  // Wrong!

// DON'T: Use deprecated callback-based generation
// Old:
generate(input: input, parameters: params) { tokens in ... }  // Deprecated
// New:
for await generation in try generate(input: input, parameters: params, context: context) { ... }

// DON'T: Use old perform(model, tokenizer) signature
// Old:
modelContainer.perform { model, tokenizer in ... }  // Deprecated
// New:
modelContainer.perform { context in ... }

// DON'T: Forget to eval() MLXArrays before returning from perform()
await modelContainer.perform { context in
    let result = context.model(input)
    eval(result)  // Required before returning
    return result.item(Float.self)
}
```

### Thread Safety

- `ModelContainer` is `Sendable` and thread-safe
- `ChatSession` is NOT thread-safe (use from single task)
- `MLXArray` is NOT `Sendable` - don't pass across isolation boundaries
- Use `SendableBox` for transferring non-Sendable data in consuming contexts

### Memory Management

```swift
// For long contexts, use sliding window cache
let params = GenerateParameters(maxKVSize: 4096)

// For memory efficiency, use quantized cache
let params = GenerateParameters(kvBits: 4)  // or 8

// Clear session cache when done
await session.clear()
```

## 7. Reference Links

For detailed documentation on specific topics, see:

| Reference | When to Use |
|-----------|-------------|
| [references/model-container.md](references/model-container.md) | Loading models, ModelContainer API, ModelConfiguration |
| [references/kv-cache.md](references/kv-cache.md) | Cache types, memory optimization, cache serialization |
| [references/concurrency.md](references/concurrency.md) | Thread safety, SerialAccessContainer, async patterns |
| [references/tool-calling.md](references/tool-calling.md) | Function calling, tool formats, ToolCallProcessor |
| [references/tokenizer-chat.md](references/tokenizer-chat.md) | Tokenizer, Chat.Message, EOS tokens |
| [references/supported-models.md](references/supported-models.md) | Model families, registries, model-specific config |
| [references/lora-adapters.md](references/lora-adapters.md) | LoRA/DoRA/QLoRA, loading adapters |
| [references/training.md](references/training.md) | LoRATrain API, fine-tuning |
| [references/embeddings.md](references/embeddings.md) | EmbeddingModel, pooling, use cases |

## 8. Deprecated Patterns Summary

Most common migrations (see individual reference files for topic-specific deprecations):

| If you see... | Use instead... |
|---------------|----------------|
| `generate(... didGenerate:)` callback | `generate(...) -> AsyncStream` |
| `perform { model, tokenizer in }` | `perform { context in }` |
| `TokenIterator(prompt: MLXArray)` | `TokenIterator(input: LMInput)` |
| `ModelRegistry` typealias | `LLMRegistry` or `VLMRegistry` |
| `createAttentionMask(h:cache:[KVCache]?)` | `createAttentionMask(h:cache:KVCache?)` |

Each reference file contains a "Deprecated Patterns" section with topic-specific migrations.

## 9. Automatic vs Manual Configuration

### Automatic Behaviors (NO developer action needed)

The framework handles these automatically:

| Feature | Details |
|---------|---------|
| **EOS token loading** | Loaded from `config.json` |
| **EOS token override** | Priority: `generation_config.json` > `config.json` > defaults |
| **EOS token merging** | All sources merged at generation time |
| **EOS token detection** | Stops generation automatically when EOS encountered |
| **Chat template application** | Applied automatically via `applyChatTemplate()` |
| **Tool call format detection** | Inferred from `model_type` in `config.json` |
| **Cache type selection** | Based on GenerateParameters (`maxKVSize`, `kvBits`) |
| **Tokenizer loading** | Loaded from `tokenizer.json` automatically |
| **Model weights loading** | Downloaded and loaded from HuggingFace |

### Optional Configuration (Developer MAY configure)

| Feature | When to Configure |
|---------|-------------------|
| `extraEOSTokens` | Only if model has unlisted stop tokens |
| `toolCallFormat` | Only to override auto-detection |
| `maxKVSize` | To enable sliding window cache |
| `kvBits` | To enable quantized cache (4 or 8 bit) |
| `maxTokens` | To limit output length |

## [Additional Markdown]

### references/concurrency.md

# Concurrency Patterns

## Overview

mlx-swift-lm uses Swift concurrency with specialized utilities to handle the unique constraints of ML workloads: non-Sendable `MLXArray` types, long-running computations, and thread-safe model access.

**File:** `Libraries/MLXLMCommon/Utilities/SerialAccessContainer.swift`

## Quick Reference

| Type | Purpose |
|------|---------|
| `SerialAccessContainer<T>` | Exclusive async access to wrapped state |
| `AsyncMutex` | Lock that works with async blocks |
| `SendableBox<T>` | Transfer non-Sendable values across isolation |
| `ModelContainer` | Thread-safe model wrapper (uses SerialAccessContainer) |
| `ChatSession` | NOT thread-safe (single task only) |

## SerialAccessContainer

Provides exclusive access to state across `async` calls:

```swift
// Unlike actors, this guarantees exclusive access for entire async operation
final class SerialAccessContainer<T>: @unchecked Sendable {
    func read<R>(_ body: (T) async throws -> R) async rethrows -> R
    func update<R>(_ body: (inout T) async throws -> R) async rethrows -> R
}
```

### Why Not Actor?

Actors release isolation at `await` points. `SerialAccessContainer` maintains the lock:

```swift
// Actor example - isolation released at await
actor MyActor {
    var state: Int = 0
    func process() async {
        state = 1
        await someAsyncWork()  // Another caller can modify state here!
        state = 2
    }
}

// SerialAccessContainer - exclusive for entire async operation
let container = SerialAccessContainer(0)
await container.update { state in
    state = 1
    await someAsyncWork()  // Exclusive access maintained
    state = 2
}
```

### Usage Pattern

```swift
let container = SerialAccessContainer(MyState())

// Read access
let value = await container.read { state in
    return state.someProperty
}

// Update access
await container.update { state in
    state.modify()
    await asyncOperation()  // Lock held through await
}
```

## SendableBox

Transfer non-Sendable values across isolation boundaries:

```swift
// Problem: LMInput is not Sendable
let input: LMInput = ...
Task {
    use(input)  // Compiler error!
}

// Solution: Use SendableBox
let box = SendableBox(input)
Task {
    let input = box.consume()  // Transfer ownership
    use(input)
}
```

### Pattern: Consuming Parameters

```swift
func processAsync(input: consuming LMInput) async throws -> Result {
    let boxed = SendableBox(input)

    return try await container.read { context in
        let input = boxed.consume()  // Consume inside closure
        return try process(input, context: context)
    }
}
```

### Important: Single Consume

```swift
let box = SendableBox(value)
let v1 = box.consume()  // OK
let v2 = box.consume()  // fatalError: "value already consumed"
```

## ModelContainer Thread Safety

`ModelContainer` uses `SerialAccessContainer` internally:

```swift
public final class ModelContainer: Sendable {
    private let context: SerialAccessContainer<ModelContext>

    // Thread-safe access
    public func perform<R: Sendable>(
        _ action: @Sendable (ModelContext) async throws -> R
    ) async rethrows -> R
}
```

### Safe Usage

```swift
// Multiple tasks can call perform() safely
let container = try await loadModelContainer()

Task {
    await container.perform { context in
        // Exclusive access to model
    }
}

Task {
    await container.perform { context in
        // Waits for first task to complete
    }
}
```

## ChatSession Thread Safety

`ChatSession` is NOT thread-safe. Use from a single task:

```swift
// WRONG: Multiple tasks using same session
let session = ChatSession(container)
Task { await session.respond(to: "A") }  // Race condition!
Task { await session.respond(to: "B") }

// CORRECT: Single task per session
let session = ChatSession(container)
let r1 = await session.respond(to: "A")
let r2 = await session.respond(to: "B")

// Or: Separate sessions per task
Task {
    let session = ChatSession(container)  // Own session
    await session.respond(to: "...")
}
```

## AsyncStream Patterns

### Creating Generation Streams

```swift
// Generate returns an AsyncStream
let stream = try generate(
    input: input,
    parameters: params,
    context: context
)

for await generation in stream {
    switch generation {
    case .chunk(let text): print(text)
    case .info(let info): print(info.tokensPerSecond)
    case .toolCall(let call): handleTool(call)
    }
}
```

### Early Termination

```swift
// Breaking early still allows generation to continue briefly
// Use generateTask() for clean shutdown
let (stream, task) = generateTask(
    promptTokenCount: count,
    modelConfiguration: config,
    tokenizer: tokenizer,
    iterator: iterator
)

for await item in stream {
    if shouldStop {
        break
    }
}

// Wait for generation to fully stop
await task.value
```

### Cancellation Handling

```swift
// Inside generation loops, check cancellation
for token in iterator {
    if Task.isCancelled {
        break
    }
    // process token
}

// Stream cancellation propagates
let task = Task {
    for await chunk in stream { ... }
}
task.cancel()  // Stream terminates
```

## MLXArray and Sendable

`MLXArray` is NOT `Sendable`. Strategies:

### 1. Eval Before Returning

```swift
await container.perform { context in
    let result = context.model(input)
    eval(result)  // Evaluate before crossing boundary
    return result.item(Float.self)  // Return primitive
}
```

### 2. Use SendableBox for Transfer

```swift
let box = SendableBox(array)
Task {
    let array = box.consume()
    // Use array in this task only
}
```

### 3. Keep Arrays Within Isolation

```swift
// All array operations in same perform block
await container.perform { context in
    let a = model(input1)
    let b = model(input2)
    let combined = a + b
    eval(combined)
    return combined.item()
}
```

## Async Evaluation

MLX uses lazy evaluation. Force evaluation at boundaries:

```swift
// asyncEval() for pipelining
asyncEval(nextToken)  // Starts computation, doesn't wait

// eval() for immediate evaluation
eval(result)  // Waits for completion

// Stream synchronize
Stream().synchronize()  // Wait for all pending operations
```

## Task Cancellation Best Practices

```swift
// In generation loops
for try await generation in stream {
    // Check at each iteration
    if Task.isCancelled { break }

    // Process generation
}

// In custom iterators
mutating func next() -> Int? {
    // Guard against runaway generation
    if let maxTokens, tokenCount >= maxTokens {
        return nil
    }
    // ...
}
```

## Deprecated Patterns

### Callback-based generate()

```swift
// DEPRECATED: Callback-based generation
generate(
    input: input,
    parameters: params,
    context: context,
    didGenerate: { token in
        // handle token
        return .more  // or .stop
    }
)

// USE INSTEAD: AsyncStream-based
for await generation in generate(input: input, parameters: params, context: context) {
    // handle generation
}
```

The callback API:
- Blocks the calling thread
- Harder to cancel cleanly
- Less idiomatic Swift concurrency

### Old generate() without task handle

```swift
// DEPRECATED: No way to wait for cleanup
let stream = generate(input: input, context: context, iterator: iterator)

// USE INSTEAD: generateTask() returns both stream and task
let (stream, task) = generateTask(
    promptTokenCount: count,
    modelConfiguration: config,
    tokenizer: tokenizer,
    iterator: iterator
)

// Can await task completion
await task.value
```

### references/embeddings.md

# Embedding Models

## Overview

The Embedders library provides text embedding models for semantic search, RAG, clustering, and similarity tasks. It supports BERT-family models with various pooling strategies.

**Files:**
- `Libraries/Embedders/EmbeddingModel.swift`
- `Libraries/Embedders/Pooling.swift`
- `Libraries/Embedders/Models.swift`
- `Libraries/Embedders/Load.swift`
- `Libraries/Embedders/Bert.swift`
- `Libraries/Embedders/NomicBert.swift`

## Quick Reference

| Type | Purpose |
|------|---------|
| `EmbeddingModel` | Protocol for embedding models |
| `ModelContainer` | Thread-safe embedding model wrapper |
| `ModelConfiguration` | Model ID and settings |
| `Pooling` | Pooling strategies for embeddings |
| `Pooling.Strategy` | mean, cls, first, last, max, none |
| `EmbeddingModelOutput` | Hidden states and pooled output |

## Pre-registered Models

| Model | ID | Size |
|-------|-----|------|
| BGE Micro v2 | `TaylorAI/bge-micro-v2` | ~17M |
| GTE Tiny | `TaylorAI/gte-tiny` | ~20M |
| MiniLM L6 | `sentence-transformers/all-MiniLM-L6-v2` | ~22M |
| MiniLM L12 | `sentence-transformers/all-MiniLM-L12-v2` | ~33M |
| BGE Small | `BAAI/bge-small-en-v1.5` | ~33M |
| BGE Base | `BAAI/bge-base-en-v1.5` | ~110M |
| BGE Large | `BAAI/bge-large-en-v1.5` | ~335M |
| Nomic v1 | `nomic-ai/nomic-embed-text-v1` | ~137M |
| Nomic v1.5 | `nomic-ai/nomic-embed-text-v1.5` | ~137M |
| Multilingual E5 | `intfloat/multilingual-e5-small` | ~118M |
| Snowflake XS | `Snowflake/snowflake-arctic-embed-xs` | ~22M |
| Snowflake L | `Snowflake/snowflake-arctic-embed-l` | ~335M |
| BGE M3 | `BAAI/bge-m3` | ~568M |
| Mixedbread Large | `mixedbread-ai/mxbai-embed-large-v1` | ~335M |
| Qwen3 Embedding | `mlx-community/Qwen3-Embedding-0.6B-4bit-DWQ` | ~600M |

## Loading Models

### Using Pre-registered Configuration

```swift
import Embedders

let config = ModelConfiguration.bge_small
let container = try await loadModelContainer(configuration: config)
```

### Using Custom Model ID

```swift
let config = ModelConfiguration(id: "BAAI/bge-small-en-v1.5")
let container = try await loadModelContainer(configuration: config)
```

### From Local Directory

```swift
let config = ModelConfiguration(directory: localModelURL)
let container = try await loadModelContainer(configuration: config)
```

### With Progress Tracking

```swift
let container = try await loadModelContainer(
    configuration: config
) { progress in
    print("Download progress: \(progress.fractionCompleted)")
}
```

## Generating Embeddings

### Basic Usage

```swift
let container: ModelContainer = ...

let embedding = await container.perform { model, tokenizer, pooler in
    // Encode text
    let tokens = tokenizer.encode(text: "Hello world")
    let input = MLXArray(tokens).expandedDimensions(axis: 0)

    // Get model output
    let output = model(input)

    // Pool to single vector
    let pooled = pooler(output, normalize: true)

    eval(pooled)
    return pooled
}
```

### Batch Embeddings

```swift
let texts = ["First text", "Second text", "Third text"]

let embeddings = await container.perform { model, tokenizer, pooler in
    // Encode all texts
    let tokensList = texts.map { tokenizer.encode(text: $0) }
    let maxLen = tokensList.map { $0.count }.max() ?? 0

    // Pad to same length
    var padded = [[Int]]()
    var mask = [[Float]]()
    for tokens in tokensList {
        let padding = Array(repeating: 0, count: maxLen - tokens.count)
        padded.append(tokens + padding)
        mask.append(Array(repeating: 1.0, count: tokens.count) +
                   Array(repeating: 0.0, count: padding.count))
    }

    let input = MLXArray(padded)
    let attentionMask = MLXArray(mask)

    // Forward pass
    let output = model(input, attentionMask: attentionMask)

    // Pool
    let pooled = pooler(output, mask: attentionMask, normalize: true)

    eval(pooled)
    return pooled
}
```

## Pooling Strategies

### Available Strategies

```swift
public enum Strategy {
    case mean   // Average all token embeddings (default for most models)
    case cls    // Use CLS token (first token)
    case first  // Use first token
    case last   // Use last token
    case max    // Max over sequence dimension
    case none   // Return raw hidden states
}
```

### Custom Pooling

```swift
// Create custom pooler
let pooler = Pooling(strategy: .mean, dimension: 384)

// Or from configuration file
let pooler = loadPooling(modelDirectory: modelDir)
// Reads from 1_Pooling/config.json
```

### Pooling Options

```swift
let pooled = pooler(
    output,
    mask: attentionMask,      // Attention mask for variable length
    normalize: true,           // L2 normalize output
    applyLayerNorm: false     // Apply layer norm before pooling
)
```

## EmbeddingModel Protocol

```swift
public protocol EmbeddingModel: Module {
    var vocabularySize: Int { get }

    func callAsFunction(
        _ inputs: MLXArray,
        positionIds: MLXArray?,
        tokenTypeIds: MLXArray?,
        attentionMask: MLXArray?
    ) -> EmbeddingModelOutput

    func sanitize(weights: [String: MLXArray]) -> [String: MLXArray]
}

public struct EmbeddingModelOutput {
    let hiddenStates: MLXArray?  // [batch, seq_len, hidden]
    let pooledOutput: MLXArray?  // [batch, hidden] (CLS pooling)
}
```

## Use Cases

### Semantic Search

```swift
// Encode query and documents
let queryEmb = await embed(container, "What is machine learning?")
let docEmbs = await embedBatch(container, documents)

// Compute similarities
let similarities = matmul(queryEmb, docEmbs.T)
let topK = argSort(similarities, axis: -1)[0..., (-k)...]
```

### RAG (Retrieval-Augmented Generation)

```swift
// 1. Index documents
let docEmbeddings = await embedBatch(container, documents)
// Store in vector database...

// 2. Retrieve relevant docs
let queryEmb = await embed(container, userQuery)
let relevantDocs = vectorDB.search(queryEmb, topK: 5)

// 3. Generate with context
let context = relevantDocs.map { $0.text }.joined(separator: "\n")
let prompt = "Context: \(context)\n\nQuestion: \(userQuery)"
let response = try await llmSession.respond(to: prompt)
```

### Clustering

```swift
let embeddings = await embedBatch(container, texts)
// Use with clustering algorithms (k-means, DBSCAN, etc.)
```

### Similarity Scoring

```swift
let emb1 = await embed(container, "The cat sat on the mat")
let emb2 = await embed(container, "A cat was sitting on a rug")

// Cosine similarity (embeddings already normalized)
let similarity = sum(emb1 * emb2).item(Float.self)
print("Similarity: \(similarity)")  // ~0.85
```

## Model Configuration

```swift
public struct ModelConfiguration: Sendable {
    public enum Identifier: Sendable {
        case id(String)          // HuggingFace ID
        case directory(URL)      // Local path
    }

    public var id: Identifier
    public var name: String
    public let tokenizerId: String?       // Alternate tokenizer
    public let overrideTokenizer: String? // Override tokenizer class
}
```

### Registry

```swift
// Get registered model
let config = await ModelConfiguration.configuration(id: "bge-small")

// List all models
let models = await ModelConfiguration.models

// Register custom model
await ModelConfiguration.register(configurations: [myConfig])
```

## Supported Architectures

| Architecture | model_type |
|-------------|------------|
| BERT | `bert` |
| Nomic BERT | `nomic_bert` |
| Qwen3 | `qwen3` |

## Memory Considerations

| Model Size | Approximate Memory |
|------------|-------------------|
| Micro (~17M) | ~70MB |
| Small (~33M) | ~130MB |
| Base (~110M) | ~440MB |
| Large (~335M) | ~1.3GB |

## Deprecated Patterns

### quantization property

```swift
// DEPRECATED
baseConfig.quantization

// USE INSTEAD
baseConfig.perLayerQuantization
```

No major deprecations specific to embedding functionality. The embedding API is stable.

### references/kv-cache.md

# KV Cache System

## Overview

The KV (Key-Value) cache stores attention key and value tensors from previous tokens, enabling efficient autoregressive generation. Different cache types trade off between memory usage, context length, and performance.

## Quick Reference

| Type | Use Case | Memory | Max Context |
|------|----------|--------|-------------|
| `KVCacheSimple` | Default, unbounded | Grows with context | Unlimited |
| `RotatingKVCache` | Long contexts | Fixed | `maxKVSize` |
| `QuantizedKVCache` | Memory-constrained | 4-8x less | Unlimited |
| `ChunkedKVCache` | Large prompt processing | Controlled | Chunked |
| `MambaCache` | Mamba/SSM models | Fixed state | N/A |

**File:** `Libraries/MLXLMCommon/KVCache.swift`

## Cache Types

### KVCacheSimple (Default)

Unbounded cache that grows with context length:

```swift
// Created automatically when no maxKVSize specified
let params = GenerateParameters()  // Uses KVCacheSimple
let cache = KVCacheSimple()

// Properties
cache.offset      // Current position in cache
cache.state       // [keys, values] for serialization
cache.isTrimmable // true
```

### RotatingKVCache (Sliding Window)

Fixed-size cache with sliding window attention:

```swift
// Enable via GenerateParameters
let params = GenerateParameters(maxKVSize: 4096)

// Or create directly
let cache = RotatingKVCache(
    maxSize: 4096,  // Window size
    keep: 4,        // Tokens to always keep at start
    step: 256       // Allocation step size
)

// Behavior:
// - First 4 tokens always kept
// - After hitting maxSize, oldest tokens (except kept) are overwritten
// - Offset continues growing, but actual cache size is capped
```

### QuantizedKVCache

Memory-efficient cache using 4-bit or 8-bit quantization:

```swift
// Enable via GenerateParameters
let params = GenerateParameters(
    kvBits: 4,           // 4 or 8 bits
    kvGroupSize: 64,     // Quantization group size
    quantizedKVStart: 0  // Start quantizing after N tokens
)

// Or create directly
let cache = QuantizedKVCache(
    groupSize: 64,
    bits: 4,
    mode: .affine
)

// Use updateQuantized() instead of update()
let (qKeys, qValues) = cache.updateQuantized(keys: keys, values: values)
// qKeys = (weight, scales, biases?)
// qValues = (weight, scales, biases?)
```

### Dynamic Cache Quantization

Caches can be converted during generation:

```swift
// Simple cache converts to quantized after threshold
var cache: [KVCache] = model.newCache(parameters: nil)

// This happens automatically inside TokenIterator when:
// - kvBits is set
// - cache offset > quantizedKVStart
maybeQuantizeKVCache(
    cache: &cache,
    kvBits: 4,
    kvGroupSize: 64,
    quantizedKVStart: 0
)

// Manual conversion (KVCacheSimple only)
let simpleCache = KVCacheSimple()
// ... use cache ...
let quantizedCache = simpleCache.toQuantized(groupSize: 64, bits: 4)

// Convert back
let simpleAgain = quantizedCache.toUnquantized()
```

**Important:** `RotatingKVCache.toQuantized()` is **not implemented** and will `fatalError()`. The temporal ordering of a rotating cache makes quantization complex. If you need both sliding window and quantization, use `KVCacheSimple` with quantization and manage context length manually.

## Creating Caches

### Via Model

```swift
// Models create appropriate cache for their architecture
let cache = model.newCache(parameters: generateParameters)
```

### Via Utility Functions

```swift
// From model (recommended)
let cache = makePromptCache(model: model, parameters: params)

// With known layer count
let cache = makePromptCacheWithLayerCount(
    numLayers: 32,
    maxKVSize: 4096  // nil for unbounded
)
```

## Cache Operations

### Trimming

Remove tokens from the end of cache:

```swift
// Check if trimmable
if canTrimPromptCache(cache) {
    // Trim last 10 tokens
    let trimmed = trimPromptCache(cache, numTokens: 10)
}

// Direct trim
cache.first?.trim(10)
```

### Serialization

Save and load prompt cache for reuse:

```swift
// Save
try savePromptCache(
    url: fileURL,
    cache: cache,
    metadata: ["prompt": "My cached prompt"]
)

// Load
let (loadedCache, metadata) = try loadPromptCache(url: fileURL)
```

Cache files are `.safetensors` format with metadata.

## Attention Masks

Caches create appropriate attention masks:

```swift
// Modern API - cache creates its own mask
let mask = cache.makeMask(
    n: sequenceLength,
    windowSize: nil,  // Or specific window
    returnArray: false  // .causal vs .array
)

// Helper function
let mask = makeAttentionMask(
    n: n,
    cache: cache,
    windowSize: nil,
    returnArray: false
)

// Returns MLXFast.ScaledDotProductAttentionMaskMode:
// .none - no mask needed (single token)
// .causal - symbolic causal mask
// .array(MLXArray) - explicit mask array
```

## Memory Considerations

### Memory Usage by Cache Type

| Cache Type | Memory per Token | Example (8K context, 32 layers) |
|------------|------------------|--------------------------------|
| KVCacheSimple (fp16) | Full | ~512MB |
| RotatingKVCache | Fixed at maxKVSize | Capped at maxKVSize |
| QuantizedKVCache (4-bit) | ~1/4 of fp16 | ~128MB |

### Best Practices

```swift
// For chat applications with long history
let params = GenerateParameters(
    maxKVSize: 4096,  // Sliding window
    kvBits: 4         // Quantized
)

// For short interactions (no memory pressure)
let params = GenerateParameters()  // Simple unbounded cache

// Clear cache when conversation resets
await session.clear()
```

## Quantized Attention

Use with QuantizedKVCache for efficient attention:

```swift
if let qCache = cache as? QuantizedKVCacheProtocol {
    let (qKeys, qValues) = qCache.updateQuantized(keys: keys, values: values)

    let output = quantizedScaledDotProductAttention(
        queries: queries,
        quantizedKeys: qKeys,
        quantizedValues: qValues,
        scale: scale,
        mask: .none,
        groupSize: qCache.groupSize,
        bits: qCache.bits
    )
}
```

## State Space Model Caches

### MambaCache

For Mamba/SSM architecture models:

```swift
let cache = MambaCache(leftPadding: nil)

// Access via subscript
cache[0] = convState
cache[1] = ssmState

// Create mask
let mask = cache.makeMask(N: sequenceLength)
```

### CacheList

Composite cache for hybrid architectures:

```swift
let cache = CacheList(kvCache, mambaCache)
let kv = cache[0] as! KVCacheSimple
let mamba = cache[1] as! MambaCache
```

## Deprecated Patterns

### Old createAttentionMask signature

```swift
// DEPRECATED: Array of caches
func createAttentionMask(h: MLXArray, cache: [KVCache]?, returnArray: Bool)

// USE INSTEAD: Single cache with windowSize
func createAttentionMask(
    h: MLXArray,
    cache: KVCache?,       // Single cache
    windowSize: Int?,      // Explicit window
    returnArray: Bool
) -> MLXFast.ScaledDotProductAttentionMaskMode

// Or use cache's method directly
cache.makeMask(n: n, windowSize: windowSize, returnArray: false)
```

### Direct cache.update() on QuantizedKVCache

```swift
// WRONG: QuantizedKVCache.update() will fatalError
let (k, v) = quantizedCache.update(keys: keys, values: values)  // Crashes!

// CORRECT: Use updateQuantized()
let (qKeys, qValues) = quantizedCache.updateQuantized(keys: keys, values: values)
```

### references/lora-adapters.md

# LoRA Adapters

## Overview

mlx-swift-lm supports LoRA (Low-Rank Adaptation) and DoRA (Weight-Decomposed Low-Rank Adaptation) for parameter-efficient fine-tuning. Adapters can be loaded, applied, fused, or removed from models at runtime.

**Files:**
- `Libraries/MLXLMCommon/Adapters/LoRA/LoRAContainer.swift`
- `Libraries/MLXLMCommon/Adapters/LoRA/LoRAModel.swift`
- `Libraries/MLXLMCommon/Adapters/LoRA/LoRA+Layers.swift`
- `Libraries/MLXLMCommon/Adapters/LoRA/DoRA+Layers.swift`

## Quick Reference

| Type | Purpose |
|------|---------|
| `LoRAConfiguration` | Configuration for LoRA/DoRA adapters |
| `LoRAContainer` | Load, apply, fuse adapters |
| `LoRAModel` | Protocol for LoRA-compatible models |
| `LoRALayer` | Protocol for adapted layers |
| `LoRALinear` | LoRA adapter for Linear layers |
| `QLoRALinear` | LoRA adapter for QuantizedLinear |
| `DoRALinear` | DoRA adapter for Linear layers |
| `QDoRALinear` | DoRA adapter for QuantizedLinear |

## LoRAConfiguration

```swift
public struct LoRAConfiguration: Sendable, Codable {
    public let numLayers: Int           // Number of layers to adapt
    public let fineTuneType: FineTuneType  // .lora or .dora
    public let loraParameters: LoRAParameters

    public struct LoRAParameters: Sendable, Codable {
        public let rank: Int         // Low-rank dimension (default: 8)
        public let scale: Float      // Scaling factor (default: 10.0)
        public let keys: [String]?   // Layer keys to adapt (nil = all Linear)
    }

    public enum FineTuneType: String, Codable {
        case lora
        case dora
    }
}
```

### Creating Configuration

```swift
// Basic LoRA
let config = LoRAConfiguration(
    numLayers: 16,
    fineTuneType: .lora,
    loraParameters: .init(rank: 8, scale: 10.0)
)

// DoRA with custom keys
let config = LoRAConfiguration(
    numLayers: 28,
    fineTuneType: .dora,
    loraParameters: .init(
        rank: 16,
        scale: 20.0,
        keys: ["self_attn.q_proj", "self_attn.v_proj"]
    )
)
```

### adapter_config.json Format

```json
{
  "fine_tune_type": "lora",
  "num_layers": 28,
  "lora_parameters": {
    "rank": 16,
    "scale": 20.0,
    "keys": ["self_attn.q_proj", "self_attn.k_proj", "self_attn.v_proj"]
  }
}
```

## Loading Adapters

### From Directory

```swift
// Directory contains:
// - adapter_config.json
// - adapters.safetensors

let adapter = try LoRAContainer.from(directory: adapterURL)

// Apply to model
try adapter.load(into: model)
```

### From Model (Create New Adapter)

```swift
// Create adapter configuration from a model
let adapter = try LoRAContainer.from(
    model: model,
    configuration: LoRAConfiguration(
        numLayers: 16,
        loraParameters: .init(rank: 8)
    )
)

// Model is now ready for training
// adapter.parameters contains trainable weights
```

## Applying Adapters

### Load Adapter Weights

```swift
let adapter = try LoRAContainer.from(directory: adapterDir)

// Load into model (replaces Linear with LoRALinear)
try adapter.load(into: model)

// Model now uses adapter for inference
```

### Fuse Adapter (Permanent)

```swift
// Permanently merge adapter weights into model
try adapter.fuse(with: model)

// Model is back to standard Linear layers
// with adapter weights baked in
```

### Unload Adapter

```swift
// Remove adapter, restore original layers
adapter.unload(from: model)
```

## LoRA Layer Types

### LoRALinear

For regular `Linear` layers:

```swift
public class LoRALinear: Linear, LoRALayer {
    let scale: Float
    @ParameterInfo(key: "lora_a") var loraA: MLXArray
    @ParameterInfo(key: "lora_b") var loraB: MLXArray

    // Forward: y = Wx + scale * (x @ A @ B)
}
```

### QLoRALinear

For `QuantizedLinear` layers (quantized base model):

```swift
public class QLoRALinear: QuantizedLinear, LoRALayer {
    // Same interface as LoRALinear
    // Works with quantized weights
}
```

### DoRALinear

DoRA adds magnitude tracking:

```swift
public class DoRALinear: Linear, LoRALayer {
    let scale: Float
    @ParameterInfo(key: "lora_a") var loraA: MLXArray
    @ParameterInfo(key: "lora_b") var loraB: MLXArray
    @ParameterInfo(key: "m") var magnitude: MLXArray

    // Forward includes weight normalization
}
```

## LoRAModel Protocol

Models must conform to `LoRAModel` for adapter support:

```swift
public protocol LoRAModel {
    /// Layers to apply adapters to
    var loraLayers: [Module] { get }

    /// Default keys (nil = all Linear layers)
    var loraDefaultKeys: [String] { get }
}
```

### Default Implementation

```swift
extension LoRAModel {
    // By default, adapt all Linear layers in loraLayers
    public var loraDefaultKeys: [String] {
        loraLayers.flatMap { $0.namedModules() }
            .compactMap { key, module in
                module is Linear ? key : nil
            }
    }
}
```

## LoRALayer Protocol

```swift
public protocol LoRALayer: Module {
    /// Merge adapter weights into base layer
    func fused() -> Module

    /// Remove adapter, return original layer
    func reverted() -> Module
}
```

## Usage Examples

### Inference with Adapter

```swift
// Load base model
let container = try await LLMModelFactory.shared.loadContainer(
    configuration: .init(id: "mlx-community/Llama-3.2-3B-Instruct-4bit")
)

// Load and apply adapter
// Note: adapter.load() throws, but container.update() closure is non-throwing
let adapter = try LoRAContainer.from(directory: adapterDir)
await container.update { context in
    do {
        try adapter.load(into: context.model)
    } catch {
        // Handle adapter loading error
        print("Failed to load adapter: \(error)")
    }
}

// Generate with adapted model
let session = ChatSession(container)
let response = try await session.respond(to: "Hello")
```

### Fuse for Deployment

```swift
// Fuse adapter for faster inference
// Note: adapter.fuse() throws, handle errors in closure
await container.update { context in
    do {
        try adapter.fuse(with: context.model)
    } catch {
        print("Failed to fuse adapter: \(error)")
    }
}

// Save fused model weights if desired
// Model no longer has LoRA overhead
```

### Hot-swap Adapters

```swift
// Remove current adapter (unload is non-throwing)
await container.update { context in
    adapter1.unload(from: context.model)
}

// Apply different adapter
let adapter2 = try LoRAContainer.from(directory: adapter2Dir)
await container.update { context in
    do {
        try adapter2.load(into: context.model)
    } catch {
        print("Failed to load adapter: \(error)")
    }
}
```

## Memory Considerations

| Approach | Memory Impact |
|----------|---------------|
| LoRALinear | +2 small matrices per layer |
| QLoRALinear | Same, works with quantized base |
| Fused | No overhead (merged into weights) |

### Typical LoRA Memory

For rank=8 on a 7B model:
- ~10-20MB additional memory
- Much smaller than full fine-tuning

## Saving Adapter Weights

After training, save adapter weights:

```swift
// Get trainable parameters
let params = model.trainableParameters()

// Save to safetensors
try save(arrays: params.flattened(), url: weightsURL)

// Save configuration
let encoder = JSONEncoder()
encoder.outputFormatting = .prettyPrinted
let configData = try encoder.encode(config)
try configData.write(to: configURL)
```

## Deprecated Patterns

No major deprecations in LoRA system. However, note:

### Old LoRATrain.convert() pattern

The newer `LoRAContainer.from(model:configuration:)` is preferred over the older training flow that directly converted layers. The container approach:
- Provides cleaner state management
- Handles loading/unloading consistently
- Works with both LoRA and DoRA

### references/model-container.md

# ModelContainer & Model Loading

## Overview

`ModelContainer` is the thread-safe wrapper for language models, providing exclusive access to model resources during inference. `ModelConfiguration` describes model identity and settings. Factory classes handle model instantiation from HuggingFace or local directories.

## Quick Reference

| Type | Purpose | File |
|------|---------|------|
| `ModelContainer` | Thread-safe model wrapper | `MLXLMCommon/ModelContainer.swift` |
| `ModelContext` | Model + tokenizer + processor bundle | `MLXLMCommon/ModelFactory.swift` |
| `ModelConfiguration` | Model ID, EOS tokens, settings | `MLXLMCommon/ModelConfiguration.swift` |
| `LLMModelFactory` | Load text-only LLMs | `MLXLLM/LLMModelFactory.swift` |
| `VLMModelFactory` | Load vision-language models | `MLXVLM/VLMModelFactory.swift` |
| `LLMRegistry` | Pre-configured LLM models | `MLXLLM/LLMModelFactory.swift` |
| `VLMRegistry` | Pre-configured VLM models | `MLXVLM/VLMModelFactory.swift` |
| `LLMTypeRegistry` | Model type -> init mapping | `MLXLLM/LLMModelFactory.swift` |
| `VLMTypeRegistry` | VLM type -> init mapping | `MLXVLM/VLMModelFactory.swift` |

## ModelContainer

### Creating a ModelContainer

```swift
// Via factory (recommended)
let container = try await LLMModelFactory.shared.loadContainer(
    configuration: .init(id: "mlx-community/Qwen3-4B-4bit")
)

// With custom hub
let hub = HubApi(hfToken: "your_token")
let container = try await LLMModelFactory.shared.loadContainer(
    hub: hub,
    configuration: .init(id: "private/model")
)

// With progress tracking
let container = try await LLMModelFactory.shared.loadContainer(
    configuration: config
) { progress in
    print("Downloaded: \(progress.fractionCompleted)")
}
```

### Using ModelContainer

```swift
// Access configuration (async property)
let config = await container.configuration

// Access tokenizer
let tokenizer = await container.tokenizer

// Access processor
let processor = await container.processor

// Thread-safe model access via perform()
let result = try await container.perform { context in
    // context.model - the LanguageModel
    // context.tokenizer - the Tokenizer
    // context.processor - the UserInputProcessor
    // context.configuration - ModelConfiguration

    let tokens = try context.tokenizer.applyChatTemplate(messages: messages)
    return tokens
}
```

### Convenience Methods

```swift
// Prepare input for generation
let lmInput = try await container.prepare(input: userInput)

// Generate with streaming
let stream = try await container.generate(input: lmInput, parameters: params)

// Encode/decode
let tokens = await container.encode("Hello world")
let text = await container.decode(tokens: [1, 2, 3])

// Apply chat template
let tokens = try await container.applyChatTemplate(messages: [
    ["role": "user", "content": "Hello"]
])
```

## ModelConfiguration

### Creating Configurations

```swift
// From HuggingFace model ID
let config = ModelConfiguration(
    id: "mlx-community/Llama-3.2-3B-Instruct-4bit",
    defaultPrompt: "Hello",
    extraEOSTokens: ["<|eot_id|>"]
)

// With specific revision
let config = ModelConfiguration(
    id: "mlx-community/model",
    revision: "v1.0"
)

// From local directory
let config = ModelConfiguration(
    directory: URL(filePath: "/path/to/model"),
    extraEOSTokens: ["</s>"]
)

// With tool call format
let config = ModelConfiguration(
    id: "mlx-community/GLM-4-9B-0414-4bit",
    toolCallFormat: .glm4
)
```

### Configuration Properties

| Property | Type | Description |
|----------|------|-------------|
| `id` | `Identifier` | `.id(String)` or `.directory(URL)` |
| `name` | `String` | Human-readable name |
| `tokenizerId` | `String?` | Pull tokenizer from different repo |
| `overrideTokenizer` | `String?` | Force tokenizer class |
| `defaultPrompt` | `String` | Default prompt for testing |
| `extraEOSTokens` | `Set<String>` | Additional stop tokens (as strings) |
| `eosTokenIds` | `Set<Int>` | EOS token IDs (loaded from config) |
| `toolCallFormat` | `ToolCallFormat?` | Tool calling format |

## Model Factories

### LLMModelFactory

```swift
// Shared instance
let factory = LLMModelFactory.shared

// Load container
let container = try await factory.loadContainer(
    configuration: LLMRegistry.llama3_2_3B_4bit
)

// Custom factory with registries
let customFactory = LLMModelFactory(
    typeRegistry: LLMTypeRegistry.shared,
    modelRegistry: LLMRegistry.shared
)
```

### VLMModelFactory

```swift
let factory = VLMModelFactory.shared

let container = try await factory.loadContainer(
    configuration: VLMRegistry.qwen2VL2BInstruct4Bit
)
```

### Model Registries

Pre-configured models for quick loading:

```swift
// LLM examples
LLMRegistry.llama3_2_3B_4bit
LLMRegistry.qwen3_4b_4bit
LLMRegistry.gemma3_1B_qat_4bit
LLMRegistry.phi3_5_4bit
LLMRegistry.mistral7B4bit

// VLM examples
VLMRegistry.qwen2VL2BInstruct4Bit
VLMRegistry.gemma3_4B_qat_4bit
VLMRegistry.paligemma3bMix448_8bit
```

## Type Registries

Map `model_type` from config.json to model initializers:

```swift
// LLMTypeRegistry supports (partial list):
// "llama", "mistral", "qwen2", "qwen3", "gemma", "gemma2", "gemma3",
// "phi", "phi3", "deepseek_v3", "glm4", "lfm2", ...

// VLMTypeRegistry supports:
// "qwen2_vl", "qwen2_5_vl", "qwen3_vl", "paligemma", "gemma3",
// "idefics3", "smolvlm", "pixtral", "mistral3", ...
```

## Loading Flow

1. **Download**: Model weights fetched from HuggingFace (cached locally)
2. **Parse config.json**: Determine `model_type` and configuration
3. **Create model**: TypeRegistry maps type to initializer
4. **Load weights**: `.safetensors` files loaded into model
5. **Load tokenizer**: From `tokenizer.json` / `tokenizer_config.json`
6. **Load EOS tokens**: From `generation_config.json` (overrides config.json)
7. **Create processor**: For input preparation

```swift
// Download location
let modelDir = configuration.modelDirectory(hub: HubApi())
// ~/.cache/huggingface/hub/models--mlx-community--Model-Name/...
```

## Memory Management

```swift
// Models are loaded fully into memory
// Quantized models (4-bit) use ~4x less memory than fp16

// Memory estimate: ~0.5GB per 1B parameters for 4-bit quantized
// Example: 7B 4-bit model ~ 3.5GB

// To unload, release all references to ModelContainer
container = nil  // Model memory freed
```

## Updating Model Parameters

```swift
// Load adapters into model
await container.update { context in
    try context.model.update(
        parameters: adapterParams,
        verify: .noUnusedKeys
    )
}
```

## Deprecated Patterns

### Old perform() signatures

```swift
// DEPRECATED: perform with (model, tokenizer)
await container.perform { model, tokenizer in
    // ...
}

// DEPRECATED: perform with (model, tokenizer, values)
await container.perform(values: myData) { model, tokenizer, data in
    // ...
}

// USE INSTEAD: perform with ModelContext
await container.perform { context in
    // context.model, context.tokenizer, context.processor, context.configuration
}
```

### ModelRegistry typealias

```swift
// DEPRECATED
import MLXLLM
let config = ModelRegistry.llama3_2_3B_4bit  // ambiguous

// USE INSTEAD
import MLXLLM
let config = LLMRegistry.llama3_2_3B_4bit

// or for VLM
import MLXVLM
let config = VLMRegistry.qwen2VL2BInstruct4Bit
```

The `ModelRegistry` typealias still exists for backwards compatibility but is deprecated. Use `LLMRegistry` or `VLMRegistry` explicitly.

### references/supported-models.md

# Supported Models

## Overview

mlx-swift-lm supports a wide range of LLM and VLM architectures through type registries that map `model_type` values from config.json to Swift implementations.

**Note:** Model support changes frequently. Check `LLMTypeRegistry` and `VLMTypeRegistry` in source for the latest list.

## Quick Reference

| Registry | Purpose | File |
|----------|---------|------|
| `LLMTypeRegistry` | LLM model type -> initializer | `MLXLLM/LLMModelFactory.swift` |
| `VLMTypeRegistry` | VLM model type -> initializer | `MLXVLM/VLMModelFactory.swift` |
| `LLMRegistry` | Pre-configured LLM models | `MLXLLM/LLMModelFactory.swift` |
| `VLMRegistry` | Pre-configured VLM models | `MLXVLM/VLMModelFactory.swift` |

## LLM Families

### Llama / Mistral

```swift
// model_type: "llama", "mistral"
LLMRegistry.llama3_2_3B_4bit      // mlx-community/Llama-3.2-3B-Instruct-4bit
LLMRegistry.llama3_2_1B_4bit      // mlx-community/Llama-3.2-1B-Instruct-4bit
LLMRegistry.llama3_8B_4bit        // mlx-community/Meta-Llama-3-8B-Instruct-4bit
LLMRegistry.llama3_1_8B_4bit      // mlx-community/Meta-Llama-3.1-8B-Instruct-4bit
LLMRegistry.mistral7B4bit         // mlx-community/Mistral-7B-Instruct-v0.3-4bit
LLMRegistry.mistralNeMo4bit       // mlx-community/Mistral-Nemo-Instruct-2407-4bit
```

### Qwen

```swift
// model_type: "qwen2", "qwen3", "qwen3_moe"
LLMRegistry.qwen2_5_7b            // mlx-community/Qwen2.5-7B-Instruct-4bit
LLMRegistry.qwen2_5_1_5b          // mlx-community/Qwen2.5-1.5B-Instruct-4bit
LLMRegistry.qwen3_4b_4bit         // mlx-community/Qwen3-4B-4bit
LLMRegistry.qwen3_8b_4bit         // mlx-community/Qwen3-8B-4bit
LLMRegistry.qwen3MoE_30b_a3b_4bit // mlx-community/Qwen3-30B-A3B-4bit
```

### Gemma

```swift
// model_type: "gemma", "gemma2", "gemma3", "gemma3_text", "gemma3n"
LLMRegistry.gemma2bQuantized      // mlx-community/quantized-gemma-2b-it
LLMRegistry.gemma_2_2b_it_4bit    // mlx-community/gemma-2-2b-it-4bit
LLMRegistry.gemma_2_9b_it_4bit    // mlx-community/gemma-2-9b-it-4bit
LLMRegistry.gemma3_1B_qat_4bit    // mlx-community/gemma-3-1b-it-qat-4bit
LLMRegistry.gemma3n_E4B_it_lm_4bit // mlx-community/gemma-3n-E4B-it-lm-4bit
```

### Phi

```swift
// model_type: "phi", "phi3", "phimoe"
LLMRegistry.phi4bit               // mlx-community/phi-2-hf-4bit-mlx
LLMRegistry.phi3_5_4bit           // mlx-community/Phi-3.5-mini-instruct-4bit
LLMRegistry.phi3_5MoE             // mlx-community/Phi-3.5-MoE-instruct-4bit
```

### DeepSeek

```swift
// model_type: "deepseek_v3"
LLMRegistry.deepSeekR1_7B_4bit    // mlx-community/DeepSeek-R1-Distill-Qwen-7B-4bit
LLMRegistry.deepseek_r1_4bit      // mlx-community/DeepSeek-R1-4bit
```

### GLM

```swift
// model_type: "glm4", "glm4_moe", "glm4_moe_lite"
LLMRegistry.glm4_9b_4bit          // mlx-community/GLM-4-9B-0414-4bit
// Note: GLM4 uses special tool call format
```

### Other Supported LLM Types

| model_type | Description |
|------------|-------------|
| `starcoder2` | StarCoder 2 |
| `cohere` | Cohere models |
| `openelm` | OpenELM |
| `internlm2` | InternLM 2 |
| `granite` | IBM Granite |
| `granitemoehybrid` | Granite MoE |
| `mimo`, `mimo_v2_flash` | MiMo |
| `minimax` | MiniMax |
| `bitnet` | BitNet |
| `smollm3` | SmolLM 3 |
| `ernie4_5` | ERNIE 4.5 |
| `lfm2`, `lfm2_moe` | LFM 2 |
| `exaone4` | EXAONE 4 |
| `olmo2`, `olmo3`, `olmoe` | OLMo |
| `falcon_h1` | Falcon H1 |
| `jamba_3b` | Jamba |
| `apertus` | Apertus |
| `nanochat` | NanoChat |
| `nemotron_h` | Nemotron H |
| `afmoe` | AfMoE |
| `bailing_moe` | Bailing MoE |
| `gpt_oss` | GPT OSS |
| `minicpm` | MiniCPM |

## VLM Families

### Qwen VL

```swift
// model_type: "qwen2_vl", "qwen2_5_vl", "qwen3_vl"
VLMRegistry.qwen2VL2BInstruct4Bit   // mlx-community/Qwen2-VL-2B-Instruct-4bit
VLMRegistry.qwen2_5VL3BInstruct4Bit // mlx-community/Qwen2.5-VL-3B-Instruct-4bit
VLMRegistry.qwen3VL4BInstruct4Bit   // lmstudio-community/Qwen3-VL-4B-Instruct-MLX-4bit
```

### Gemma Vision

```swift
// model_type: "gemma3" (VLM context)
VLMRegistry.gemma3_4B_qat_4bit    // mlx-community/gemma-3-4b-it-qat-4bit
VLMRegistry.gemma3_12B_qat_4bit   // mlx-community/gemma-3-12b-it-qat-4bit
VLMRegistry.gemma3_27B_qat_4bit   // mlx-community/gemma-3-27b-it-qat-4bit
```

### PaliGemma

```swift
// model_type: "paligemma"
VLMRegistry.paligemma3bMix448_8bit // mlx-community/paligemma-3b-mix-448-8bit
```

### Other VLM Types

| model_type | Description |
|------------|-------------|
| `idefics3` | IDEFICS 3 |
| `smolvlm` | SmolVLM |
| `fastvlm`, `llava_qwen2` | FastVLM |
| `pixtral` | Pixtral |
| `mistral3` | Mistral 3 VLM |
| `lfm2_vl`, `lfm2-vl` | LFM2 VL |

## Loading Any Model

Models not in registries can be loaded by ID:

```swift
// Any mlx-community model
let config = ModelConfiguration(id: "mlx-community/SomeModel-4bit")
let container = try await LLMModelFactory.shared.loadContainer(
    configuration: config
)

// Specific revision
let config = ModelConfiguration(
    id: "mlx-community/Model",
    revision: "v1.0"
)

// Local model
let config = ModelConfiguration(
    directory: URL(filePath: "/path/to/model")
)
```

## Model-Specific Configurations

### Extra EOS Tokens

Some models need additional stop tokens:

```swift
// Gemma 3
let config = ModelConfiguration(
    id: "...",
    extraEOSTokens: ["<end_of_turn>"]
)

// Phi 3.5
let config = ModelConfiguration(
    id: "...",
    extraEOSTokens: ["<|end|>"]
)

// Llama 3 (handled automatically via generation_config.json)
```

### Tool Call Formats

```swift
// GLM4 requires special format
let config = ModelConfiguration(
    id: "mlx-community/GLM-4-9B-0414-4bit",
    toolCallFormat: .glm4
)

// LFM2
let config = ModelConfiguration(
    id: "mlx-community/LFM2-1.2B-4bit",
    toolCallFormat: .lfm2
)

// Most models use default .json format (auto-detected)
```

### Tokenizer Overrides

```swift
// Override tokenizer class
let config = ModelConfiguration(
    id: "...",
    overrideTokenizer: "PreTrainedTokenizer"
)

// Use tokenizer from different model
let config = ModelConfiguration(
    id: "model-without-tokenizer",
    tokenizerId: "different-model-with-tokenizer"
)
```

## Adding New Model Types

Extend the type registry for new architectures:

```swift
// Custom model type
LLMTypeRegistry.shared.register(
    modelType: "custom_model",
    creator: { configData in
        let config = try JSONDecoder().decode(CustomConfig.self, from: configData)
        return CustomModel(config)
    }
)
```

## Checking Supported Types

```swift
// List registered types (via source inspection)
// LLMTypeRegistry.shared supports:
// "llama", "mistral", "qwen2", "qwen3", "gemma", "phi", ...

// VLMTypeRegistry.shared supports:
// "qwen2_vl", "paligemma", "gemma3", "smolvlm", ...
```

## Memory Requirements

Approximate VRAM/RAM usage for quantized models:

| Model Size | 4-bit | 8-bit |
|------------|-------|-------|
| 1B params | ~0.5GB | ~1GB |
| 3B params | ~1.5GB | ~3GB |
| 7B params | ~3.5GB | ~7GB |
| 13B params | ~6.5GB | ~13GB |
| 70B params | ~35GB | ~70GB |

## Notes

- Model support depends on config.json `model_type` matching a registry entry
- Check source files for latest supported types
- MLX community models are pre-quantized and optimized
- Local models must have proper config.json and weights

### references/tokenizer-chat.md

# Tokenizer & Chat Messages

## Overview

Tokenizers convert text to/from token IDs and apply chat templates for multi-turn conversations. The `Chat.Message` type provides a structured way to represent conversation history.

**Files:**
- `Libraries/MLXLMCommon/Tokenizer.swift`
- `Libraries/MLXLMCommon/Chat.swift`

## Quick Reference

| Type | Purpose |
|------|---------|
| `Tokenizer` | Protocol from swift-transformers |
| `PreTrainedTokenizer` | Standard tokenizer implementation |
| `Chat.Message` | Structured chat message |
| `Chat.Message.Role` | user, assistant, system, tool |
| `MessageGenerator` | Convert Chat.Message to raw dicts |
| `StreamingDetokenizer` | Incremental token-to-text |
| `NaiveStreamingDetokenizer` | Default streaming implementation |

## Tokenizer Loading

### Automatic Loading

Tokenizers are loaded automatically by model factories:

```swift
let container = try await LLMModelFactory.shared.loadContainer(
    configuration: config
)
let tokenizer = await container.tokenizer
```

### Manual Loading

```swift
let tokenizer = try await loadTokenizer(
    configuration: config,
    hub: HubApi()
)
```

### Loading Components

```swift
// Load tokenizer config and data separately
let (tokenizerConfig, tokenizerData) = try await loadTokenizerConfig(
    configuration: config,
    hub: hub
)

let tokenizer = try PreTrainedTokenizer(
    tokenizerConfig: tokenizerConfig,
    tokenizerData: tokenizerData
)
```

## Tokenizer Usage

### Basic Encoding/Decoding

```swift
// Encode text to tokens
let tokens: [Int] = tokenizer.encode(text: "Hello, world!")

// Decode tokens to text
let text: String = tokenizer.decode(tokens: tokens)
```

### Chat Template

Apply model-specific chat formatting:

```swift
let messages: [[String: String]] = [
    ["role": "system", "content": "You are helpful"],
    ["role": "user", "content": "Hello"]
]

let tokens = try tokenizer.applyChatTemplate(messages: messages)
```

### With Tools

```swift
let tokens = try tokenizer.applyChatTemplate(
    messages: messages,
    tools: [weatherTool.schema],
    additionalContext: ["special_key": "value"]
)
```

### Special Tokens

```swift
// EOS token
tokenizer.eosToken        // String, e.g., "</s>"
tokenizer.eosTokenId      // Int?, e.g., 2

// Unknown token
tokenizer.unknownToken    // String
tokenizer.unknownTokenId  // Int?

// Convert between tokens and IDs
let id = tokenizer.convertTokenToId("</s>")  // Int?
let token = tokenizer.convertIdToToken(2)    // String?
```

## EOS Token Handling

EOS tokens come from multiple sources, merged at load time:

1. **generation_config.json** - `eos_token_id` (primary, overrides others)
2. **config.json** - `eos_token_id`
3. **ModelConfiguration** - `extraEOSTokens` (additional tokens)
4. **Tokenizer** - `eosTokenId`

```swift
// Extra EOS tokens in configuration (as strings)
let config = ModelConfiguration(
    id: "model-id",
    extraEOSTokens: ["<|end_of_turn|>", "<|eot_id|>"]
)

// EOS token IDs loaded from JSON (as Int set)
config.eosTokenIds  // Set<Int>, loaded from generation_config.json
```

### Checking for EOS

```swift
// In generation loop
var eosTokenIds = context.configuration.eosTokenIds
if let tokenizerEos = tokenizer.eosTokenId {
    eosTokenIds.insert(tokenizerEos)
}
for token in context.configuration.extraEOSTokens {
    if let id = tokenizer.convertTokenToId(token) {
        eosTokenIds.insert(id)
    }
}

// Check if token is EOS
if eosTokenIds.contains(token) {
    // Stop generation
}
```

## Chat.Message

Structured representation of chat messages:

```swift
public struct Message {
    public var role: Role
    public var content: String
    public var images: [UserInput.Image]
    public var videos: [UserInput.Video]

    public enum Role: String {
        case user
        case assistant
        case system
        case tool
    }
}
```

### Creating Messages

```swift
// Static constructors
let system = Chat.Message.system("You are helpful")
let user = Chat.Message.user("Hello")
let assistant = Chat.Message.assistant("Hi there!")
let tool = Chat.Message.tool("""{"result": 42}""")

// With media (VLM)
let userWithImage = Chat.Message.user(
    "What's in this image?",
    images: [.url(imageURL)]
)

// Direct initialization
let message = Chat.Message(
    role: .user,
    content: "Hello",
    images: [],
    videos: []
)
```

### Using with ChatSession

```swift
// ChatSession handles messages internally
let session = ChatSession(container, instructions: "You are helpful")
let response = try await session.respond(to: "Hello")

// Or restore from history
let history: [Chat.Message] = [
    .system("You are helpful"),
    .user("Previous question"),
    .assistant("Previous answer")
]
let session = ChatSession(container, history: history)
```

## MessageGenerator

Converts `Chat.Message` to raw dictionaries for tokenizer:

```swift
public protocol MessageGenerator {
    func generate(from input: UserInput) -> [Message]
    func generate(messages: [Chat.Message]) -> [Message]
    func generate(message: Chat.Message) -> Message
}

// Message is [String: any Sendable]
```

### Default Generator

```swift
let generator = DefaultMessageGenerator()
let raw = generator.generate(message: .user("Hello"))
// ["role": "user", "content": "Hello"]
```

### No System Generator

For models that don't support system messages:

```swift
let generator = NoSystemMessageGenerator()
let messages = generator.generate(messages: [
    .system("Ignored"),
    .user("Hello")
])
// Only returns user message
```

### Model-Specific Generators

VLMs often have custom generators for image formatting:

```swift
// Qwen2VL uses specific format for images
let generator = Qwen2VLMessageGenerator()
```

## StreamingDetokenizer

Convert tokens to text incrementally during generation:

```swift
public protocol StreamingDetokenizer: IteratorProtocol<String> {
    mutating func append(token: Int)
}
```

### Usage

```swift
var detokenizer = NaiveStreamingDetokenizer(tokenizer: tokenizer)

for token in tokenIterator {
    detokenizer.append(token: token)
    if let chunk = detokenizer.next() {
        print(chunk, terminator: "")
    }
}
```

### Handling Incomplete Unicode

The detokenizer handles tokens that produce incomplete unicode:

```swift
// Returns nil if token produces incomplete character (U+FFFD)
if let chunk = detokenizer.next() {
    // Complete character(s) ready
}
// nil means waiting for more tokens
```

## Tokenizer Replacement Registry

Override tokenizer classes for compatibility:

```swift
// Built-in replacements
// "Qwen2Tokenizer" -> "PreTrainedTokenizer"
// "InternLM2Tokenizer" -> "PreTrainedTokenizer"
// etc.

// Add custom replacement
replacementTokenizers["CustomTokenizer"] = "PreTrainedTokenizer"
```

## Deprecated Patterns

### TokenIterator with prompt MLXArray

```swift
// DEPRECATED: TokenIterator with raw prompt tokens
let iterator = try TokenIterator(
    prompt: MLXArray(tokens),  // Old signature
    model: model,
    parameters: params
)

// USE INSTEAD: TokenIterator with LMInput
let input = LMInput(tokens: MLXArray(tokens))
let iterator = try TokenIterator(
    input: input,
    model: model,
    parameters: params
)

// Or better, use prepared input
let input = try await processor.prepare(input: userInput)
let iterator = try TokenIterator(
    input: input,
    model: model,
    parameters: params
)
```

The old signature is marked deprecated and will be removed. The new signature with `LMInput` properly handles multi-modal inputs and is the standard pattern.

### references/tool-calling.md

# Tool Calling

## Overview

mlx-swift-lm supports function calling / tool use with multiple model-specific formats. Models can generate structured tool calls that applications parse and execute, returning results back to the model.

**Files:**
- `Libraries/MLXLMCommon/Tool/Tool.swift`
- `Libraries/MLXLMCommon/Tool/ToolCall.swift`
- `Libraries/MLXLMCommon/Tool/ToolCallFormat.swift`
- `Libraries/MLXLMCommon/Tool/ToolCallProcessor.swift`
- `Libraries/MLXLMCommon/Tool/ToolParameter.swift`

## Quick Reference

| Type | Purpose |
|------|---------|
| `Tool<Input, Output>` | Define a callable tool with typed `handler` |
| `ToolCall` | Parsed tool call from model output; has `execute(with:)` method |
| `ToolCallFormat` | Enum of supported formats |
| `ToolCallProcessor` | Streaming tool call detection |
| `ToolParameter` | Parameter definition for schema |
| `ToolSpec` | JSON schema dictionary type |

> **Note:** The `execute(with:)` method belongs to `ToolCall`, not `Tool`. You pass the `Tool` instance to `toolCall.execute(with: tool)` for type-safe execution.

## Supported Formats

| Format | Models | Example Output |
|--------|--------|----------------|
| `.json` | Llama, Qwen, most models | `<tool_call>{"name":"f","arguments":{...}}</tool_call>` |
| `.lfm2` | LFM2 | `<\|tool_call_start\|>{"name":"f",...}<\|tool_call_end\|>` |
| `.xmlFunction` | Qwen3 Coder | `<function=name><parameter=k>v</parameter></function>` |
| `.glm4` | GLM4 | `func<arg_key>k</arg_key><arg_value>v</arg_value>` |
| `.gemma` | Gemma | `call:name{key:value}` |
| `.kimiK2` | Kimi K2 | `functions.name:0<\|tool_call_argument_begin\|>{...}` |
| `.minimaxM2` | MiniMax M2 | `<invoke name="f"><parameter name="k">v</parameter></invoke>` |

## Defining Tools

### Basic Tool Definition

```swift
struct WeatherInput: Codable {
    let location: String
    let unit: String?
}

struct WeatherOutput: Codable {
    let temperature: Double
    let condition: String
}

let weatherTool = Tool<WeatherInput, WeatherOutput>(
    name: "get_weather",
    description: "Get current weather for a location",
    parameters: [
        .required("location", type: .string, description: "City name"),
        .optional("unit", type: .string, description: "celsius or fahrenheit")
    ]
) { input in
    // Fetch weather...
    return WeatherOutput(temperature: 72, condition: "sunny")
}
```

### ToolParameter Types

```swift
// Required parameters
ToolParameter.required("count", type: .int, description: "Number of items")
ToolParameter.required("price", type: .double, description: "Price in USD")
ToolParameter.required("enabled", type: .bool, description: "Enable feature")
ToolParameter.required("name", type: .string, description: "User name")

// Optional parameters
ToolParameter.optional("tags", type: .array(elementType: .string), description: "List of tags")
ToolParameter.optional("config", type: .object(properties: [...]), description: "Config object")
```

### Custom Schema

```swift
let tool = Tool<Input, Output>(
    schema: [
        "type": "function",
        "function": [
            "name": "search",
            "description": "Search the database",
            "parameters": [
                "type": "object",
                "properties": [
                    "query": ["type": "string", "description": "Search query"]
                ],
                "required": ["query"]
            ]
        ]
    ],
    handler: { input in
        // ...
    }
)
```

## Passing Tools to Model

```swift
// Include tools in UserInput
let userInput = UserInput(
    prompt: .text("What's the weather in Paris?"),
    tools: [weatherTool.schema, searchTool.schema]
)

// Prepare and generate
let lmInput = try await modelContainer.prepare(input: userInput)
let stream = try await modelContainer.generate(input: lmInput, parameters: params)
```

## Processing Tool Calls

### From Generation Stream

```swift
for await generation in stream {
    switch generation {
    case .chunk(let text):
        print(text, terminator: "")

    case .toolCall(let toolCall):
        // Model wants to call a tool
        print("Tool call: \(toolCall.function.name)")
        print("Arguments: \(toolCall.function.arguments)")

        // Execute the tool
        let result = try await toolCall.execute(with: weatherTool)
        // Send result back to model...

    case .info(let info):
        print("\nDone: \(info.tokensPerSecond) tok/s")
    }
}
```

### Executing Tool Calls

```swift
// Type-safe execution
let toolCall: ToolCall = ...
let result = try await toolCall.execute(with: weatherTool)
// result is WeatherOutput

// Manual execution
let args = toolCall.function.arguments
let location = args["location"]  // JSONValue
```

## ToolCallProcessor

For streaming detection of tool calls:

```swift
let processor = ToolCallProcessor(format: .json)

// Process each chunk
for chunk in generatedChunks {
    if let text = processor.processChunk(chunk) {
        // Regular text output
        print(text, terminator: "")
    }
}

// After generation, check for tool calls
for toolCall in processor.toolCalls {
    print("Detected tool call: \(toolCall.function.name)")
}
```

### Processor with Tool Schemas

```swift
let processor = ToolCallProcessor(
    format: .lfm2,
    tools: [weatherTool.schema, searchTool.schema]  // For type-aware parsing
)
```

## Format Auto-Detection

Formats are auto-detected from model type:

```swift
// Auto-detected based on model_type in config.json
ToolCallFormat.infer(from: "lfm2")     // -> .lfm2
ToolCallFormat.infer(from: "glm4")     // -> .glm4
ToolCallFormat.infer(from: "gemma")    // -> .gemma
ToolCallFormat.infer(from: "llama")    // -> nil (use default .json)
```

### Explicit Format in Configuration

```swift
let config = ModelConfiguration(
    id: "mlx-community/GLM-4-9B-0414-4bit",
    toolCallFormat: .glm4
)
```

## ToolCall Structure

```swift
public struct ToolCall: Hashable, Codable, Sendable {
    public struct Function: Hashable, Codable, Sendable {
        public let name: String
        public let arguments: [String: JSONValue]
    }

    public let function: Function
}

// JSONValue handles various JSON types
public enum JSONValue: Hashable, Codable, Sendable {
    case null
    case bool(Bool)
    case int(Int)
    case double(Double)
    case string(String)
    case array([JSONValue])
    case object([String: JSONValue])
}
```

## Multi-Turn with Tool Results

```swift
var messages: [Chat.Message] = [
    .user("What's the weather in Paris?")
]

// Use streamDetails to receive tool calls (respond/streamResponse drops them)
var responseText = ""
var detectedToolCall: ToolCall?

for try await generation in session.streamDetails(to: "What's the weather?", images: [], videos: []) {
    switch generation {
    case .chunk(let text):
        responseText += text
    case .toolCall(let toolCall):
        detectedToolCall = toolCall
    case .info:
        break
    }
}

// If tool call detected, execute and add result
if let toolCall = detectedToolCall {
    let result = try await toolCall.execute(with: weatherTool)

    // Add assistant's tool call and result
    messages.append(.assistant(responseText))
    messages.append(.tool("""
        {"temperature": \(result.temperature), "condition": "\(result.condition)"}
        """))

    // Continue conversation with updated history
    let session = ChatSession(modelContainer, history: messages)
    let finalResponse = try await session.respond(to: "")
}
```

## Parser Protocol

Custom formats can implement `ToolCallParser`:

```swift
public protocol ToolCallParser: Sendable {
    var startTag: String? { get }  // nil for inline formats
    var endTag: String? { get }
    func parse(content: String, tools: [[String: any Sendable]]?) -> ToolCall?
}
```

## Error Handling

```swift
public enum ToolError: Error {
    case nameMismatch(toolName: String, functionName: String)
}

do {
    let result = try await toolCall.execute(with: myTool)
} catch ToolError.nameMismatch(let expected, let got) {
    print("Tool '\(got)' doesn't match expected '\(expected)'")
}
```

## Best Practices

### DO

```swift
// DO: Check tool call name before executing
guard toolCall.function.name == "get_weather" else {
    // Handle unknown tool
}

// DO: Handle missing optional arguments with pattern matching
let unit: String
if case .string(let value) = toolCall.function.arguments["unit"] {
    unit = value
} else {
    unit = "celsius"  // default
}

// DO: Use specific format for models that need it
let config = ModelConfiguration(
    id: "glm-model",
    toolCallFormat: .glm4  // Required for GLM4
)
```

### DON'T

```swift
// DON'T: Assume format from model family
// Some models in a family may use different formats

// DON'T: Ignore tool call errors
// Always handle potential parsing/execution failures
```

## Deprecated Patterns

No major deprecations in tool calling - this is a newer feature. However, ensure you're using the streaming `Generation.toolCall` pattern rather than post-hoc parsing of raw output.

### references/training.md

# LoRA Training

## Overview

mlx-swift-lm supports fine-tuning language models using LoRA (Low-Rank Adaptation) through the `LoRATrain` API. Training adapts only a small number of parameters while keeping the base model frozen.

**File:** `Libraries/MLXLLM/LoraTrain.swift`

## Quick Reference

| Type | Purpose |
|------|---------|
| `LoRATrain` | Namespace for training functions |
| `LoRATrain.Parameters` | Training hyperparameters |
| `LoRATrain.Progress` | Progress reporting enum |
| `LoRATrain.ProgressDisposition` | Continue/stop training |
| `LoRABatchIterator` | Internal batch iteration |

## Training Parameters

```swift
public struct Parameters: Sendable {
    public var batchSize: Int = 4
    public var iterations: Int = 1000
    public var stepsPerReport: Int = 10      // Loss reporting frequency
    public var stepsPerEval: Int = 100       // Validation frequency
    public var validationBatches: Int = 10   // 0 = full validation set
    public var saveEvery: Int = 100          // Checkpoint frequency
    public var adapterURL: URL?              // Save location

    public init(
        batchSize: Int = 4,
        iterations: Int = 1000,
        stepsPerReport: Int = 10,
        stepsPerEval: Int = 100,
        validationBatches: Int = 10,
        saveEvery: Int = 100,
        adapterURL: URL? = nil
    )
}
```

## Training Workflow

### 1. Load Model

```swift
import MLXLLM
import MLXLMCommon

// Load base model
let container = try await LLMModelFactory.shared.loadContainer(
    configuration: .init(id: "mlx-community/Llama-3.2-3B-Instruct-4bit")
)

// Extract model and tokenizer for training
let model = await container.perform { $0.model }
let tokenizer = await container.tokenizer
```

### 2. Apply LoRA Layers

```swift
// Create LoRA configuration
let loraConfig = LoRAConfiguration(
    numLayers: 16,
    fineTuneType: .lora,
    loraParameters: .init(rank: 8, scale: 10.0)
)

// Apply adapters (freezes base model)
let adapter = try LoRAContainer.from(
    model: model,
    configuration: loraConfig
)
```

### 3. Load Training Data

```swift
// Data format: Array of strings (each is a training example)
let trainData: [String] = [
    "Example prompt and completion 1",
    "Example prompt and completion 2",
    // ...
]

let validData: [String] = [
    "Validation example 1",
    // ...
]
```

### 4. Configure Optimizer

```swift
import MLXOptimizers

let optimizer = Adam(learningRate: 1e-5)

// Or with learning rate schedule
let schedule = LinearSchedule(
    init: 1e-5,
    end: 1e-6,
    steps: 1000
)
let optimizer = Adam(learningRate: schedule)
```

### 5. Train

```swift
let parameters = LoRATrain.Parameters(
    batchSize: 4,
    iterations: 1000,
    stepsPerReport: 10,
    stepsPerEval: 100,
    adapterURL: saveURL
)

try LoRATrain.train(
    model: model,
    train: trainData,
    validate: validData,
    optimizer: optimizer,
    tokenizer: tokenizer,
    parameters: parameters
) { progress in
    switch progress {
    case .train(let iter, let loss, let iterSec, let tokSec):
        print("Iter \(iter): loss=\(loss), \(tokSec) tok/s")

    case .validation(let iter, let valLoss, let time):
        print("Iter \(iter): val_loss=\(valLoss)")

    case .save(let iter, let url):
        print("Saved checkpoint at iteration \(iter)")
    }

    // Return .stop to halt training early
    return .more
}
```

## Progress Reporting

```swift
public enum Progress: CustomStringConvertible {
    case train(
        iteration: Int,
        trainingLoss: Float,
        iterationsPerSecond: Double,
        tokensPerSecond: Double
    )

    case validation(
        iteration: Int,
        validationLoss: Float,
        validationTime: Double
    )

    case save(
        iteration: Int,
        url: URL
    )
}

public enum ProgressDisposition {
    case stop   // Halt training
    case more   // Continue training
}
```

## Data Formats

### Plain Text (.txt)

One example per line:

```
First training example here.
Second training example here.
Third training example here.
```

### JSONL (.jsonl)

JSON Lines format with "text" field:

```json
{"text": "First training example here."}
{"text": "Second training example here."}
{"text": "Third training example here."}
```

### Loading Data

```swift
func loadLoRAData(directory: URL, name: String) throws -> [String] {
    let txtURL = directory.appending(component: "\(name).txt")
    let jsonlURL = directory.appending(component: "\(name).jsonl")

    if FileManager.default.fileExists(atPath: txtURL.path) {
        let content = try String(contentsOf: txtURL)
        return content.components(separatedBy: .newlines)
            .filter { !$0.isEmpty }
    } else if FileManager.default.fileExists(atPath: jsonlURL.path) {
        let content = try String(contentsOf: jsonlURL)
        return content.components(separatedBy: .newlines)
            .compactMap { line -> String? in
                guard !line.isEmpty,
                      let data = line.data(using: .utf8),
                      let json = try? JSONSerialization.jsonObject(with: data) as? [String: Any],
                      let text = json["text"] as? String
                else { return nil }
                return text
            }
    }
    throw NSError(domain: "LoRA", code: 1, userInfo: [
        NSLocalizedDescriptionKey: "No training data found"
    ])
}
```

## Loss Function

Default cross-entropy loss with length masking:

```swift
public static func loss(
    model: Module,
    inputs: MLXArray,
    targets: MLXArray,
    lengths: MLXArray
) -> (MLXArray, MLXArray) {
    let logits = model(inputs, cache: nil)
    let lengthMask = MLXArray(0..<inputs.dim(1))[.newAxis, 0...] .< lengths[0..., .newAxis]
    let ntoks = lengthMask.sum()
    let ce = (crossEntropy(logits: logits, targets: targets) * lengthMask).sum() / ntoks
    return (ce, ntoks)
}
```

### Custom Loss

```swift
func customLoss(
    model: Module,
    inputs: MLXArray,
    targets: MLXArray,
    lengths: MLXArray
) -> (MLXArray, MLXArray) {
    // Custom loss implementation
    // Return (loss, tokenCount)
}

try LoRATrain.train(
    model: model,
    train: trainData,
    validate: validData,
    optimizer: optimizer,
    loss: customLoss,  // Custom loss function
    tokenizer: tokenizer,
    parameters: parameters
) { progress in
    return .more
}
```

## Evaluation

Evaluate model on test data:

```swift
let testLoss = LoRATrain.evaluate(
    model: model,
    dataset: testData,
    tokenizer: tokenizer,
    batchSize: 4,
    batchCount: 0  // 0 = full dataset
)
print("Test loss: \(testLoss)")
```

## Saving Weights

### Automatic Checkpointing

Set `adapterURL` in parameters for automatic saves:

```swift
let parameters = LoRATrain.Parameters(
    saveEvery: 100,
    adapterURL: URL(filePath: "adapter.safetensors")
)
```

### Manual Saving

```swift
try LoRATrain.saveLoRAWeights(model: model, url: weightsURL)
```

### Loading Saved Weights

```swift
// Via LoRAContainer
let adapter = try LoRAContainer.from(directory: adapterDir)
try adapter.load(into: model)
```

## Memory Optimization

### Sequence Length

Long sequences increase memory usage:

```swift
// Warning printed if sequences > 2048 tokens
// Consider pre-splitting data for long documents
```

### Batch Size

Reduce batch size if running out of memory:

```swift
let parameters = LoRATrain.Parameters(
    batchSize: 1  // Minimum batch size
)
```

### Gradient Checkpointing

Not currently implemented in Swift - use smaller models or reduce batch size.

## Complete Example

```swift
import Foundation
import MLXLLM
import MLXLMCommon
import MLXOptimizers

func trainAdapter() async throws {
    // Load model
    let container = try await LLMModelFactory.shared.loadContainer(
        configuration: .init(id: "mlx-community/Llama-3.2-1B-Instruct-4bit")
    )

    let model = await container.perform { SendableBox($0.model) }.consume()
    let tokenizer = await container.tokenizer

    // Apply LoRA
    let adapter = try LoRAContainer.from(
        model: model as! LanguageModel,
        configuration: LoRAConfiguration(
            numLayers: 8,
            loraParameters: .init(rank: 8)
        )
    )

    // Load data
    let trainData = try loadData(name: "train")
    let validData = try loadData(name: "valid")

    // Train
    let optimizer = Adam(learningRate: 1e-5)
    let params = LoRATrain.Parameters(
        batchSize: 2,
        iterations: 500,
        adapterURL: URL(filePath: "adapter.safetensors")
    )

    try LoRATrain.train(
        model: model,
        train: trainData,
        validate: validData,
        optimizer: optimizer,
        tokenizer: tokenizer,
        parameters: params
    ) { progress in
        print(progress)
        return .more
    }

    print("Training complete!")
}
```

## Deprecated Patterns

No major deprecations in training API. The `LoRATrain` namespace provides a stable interface for training workflows.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ronaldmannak",
  "slug": "mlx-swift-lm",
  "displayName": "MLX Swift LM Expert",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769978310409,
    "commit": "https://github.com/clawdbot/skills/commit/013f7763b74ebbaa9652e26337bc956a118bf9ef"
  },
  "history": []
}
```

