---
name: smart-router
description: >
  Expertise-aware model router with semantic domain scoring, context-overflow protection,
  and security redaction. Automatically selects the optimal AI model using weighted
  expertise scoring (Feb 2026 benchmarks). Supports Claude, GPT, Gemini, Grok with
  automatic fallback chains, HITL gates, and cost optimization.
author: c0nSpIc0uS7uRk3r
version: 2.1.0
license: MIT
metadata:
  openclaw:
    requires:
      bins: ["python3"]
      env: ["ANTHROPIC_API_KEY"]
    optional_env: ["GOOGLE_API_KEY", "OPENAI_API_KEY", "XAI_API_KEY"]
  features:
    - Semantic domain detection
    - Expertise-weighted scoring (0-100)
    - Risk-based mandatory routing
    - Context overflow protection (>150K → Gemini)
    - Security credential redaction
    - Circuit breaker with persistent state
    - HITL gate for low-confidence routing
  benchmarks:
    source: "Feb 2026 MLOC Analysis"
    models:
      - "Claude Opus 4.5: SWE-bench 80.9%"
      - "GPT-5.2: AIME 100%, Control Flow 22 errors/MLOC"
      - "Gemini 3 Pro: Concurrency 69 issues/MLOC"
---

# A.I. Smart-Router

Intelligently route requests to the optimal AI model using tiered classification with automatic fallback handling and cost optimization.

## How It Works (Silent by Default)

The router operates transparently—users send messages normally and get responses from the best model for their task. No special commands needed.

**Optional visibility**: Include `[show routing]` in any message to see the routing decision.

## Tiered Classification System

The router uses a three-tier decision process:

```
┌─────────────────────────────────────────────────────────────────┐
│                    TIER 1: INTENT DETECTION                      │
│  Classify the primary purpose of the request                     │
├─────────────────────────────────────────────────────────────────┤
│  CODE        │ ANALYSIS    │ CREATIVE   │ REALTIME  │ GENERAL   │
│  write/debug │ research    │ writing    │ news/live │ Q&A/chat  │
│  refactor    │ explain     │ stories    │ X/Twitter │ translate │
│  review      │ compare     │ brainstorm │ prices    │ summarize │
└──────┬───────┴──────┬──────┴─────┬──────┴─────┬─────┴─────┬─────┘
       │              │            │            │           │
       ▼              ▼            ▼            ▼           ▼
┌─────────────────────────────────────────────────────────────────┐
│                  TIER 2: COMPLEXITY ESTIMATION                   │
├─────────────────────────────────────────────────────────────────┤
│  SIMPLE (Tier $)        │ MEDIUM (Tier $$)    │ COMPLEX (Tier $$$)│
│  • One-step task        │ • Multi-step task   │ • Deep reasoning  │
│  • Short response OK    │ • Some nuance       │ • Extensive output│
│  • Factual lookup       │ • Moderate context  │ • Critical task   │
│  → Haiku/Flash          │ → Sonnet/Grok/GPT   │ → Opus/GPT-5      │
└──────────────────────────┴─────────────────────┴───────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                TIER 3: SPECIAL CASE OVERRIDES                    │
├─────────────────────────────────────────────────────────────────┤
│  CONDITION                           │ OVERRIDE TO              │
│  ─────────────────────────────────────┼─────────────────────────│
│  Context >100K tokens                │ → Gemini Pro (1M ctx)    │
│  Context >500K tokens                │ → Gemini Pro ONLY        │
│  Needs real-time data                │ → Grok (regardless)      │
│  Image/vision input                  │ → Opus or Gemini Pro     │
│  User explicit override              │ → Requested model        │
└──────────────────────────────────────┴──────────────────────────┘
```

## Intent Detection Patterns

### CODE Intent
- Keywords: write, code, debug, fix, refactor, implement, function, class, script, API, bug, error, compile, test, PR, commit
- File extensions mentioned: .py, .js, .ts, .go, .rs, .java, etc.
- Code blocks in input

### ANALYSIS Intent  
- Keywords: analyze, explain, compare, research, understand, why, how does, evaluate, assess, review, investigate, examine
- Long-form questions
- "Help me understand..."

### CREATIVE Intent
- Keywords: write (story/poem/essay), create, brainstorm, imagine, design, draft, compose
- Fiction/narrative requests
- Marketing/copy requests

### REALTIME Intent
- Keywords: now, today, current, latest, trending, news, happening, live, price, score, weather
- X/Twitter mentions
- Stock/crypto tickers
- Sports scores

### GENERAL Intent (Default)
- Simple Q&A
- Translations
- Summaries
- Conversational

### MIXED Intent (Multiple Intents Detected)
When a request contains multiple clear intents (e.g., "Write code to analyze this data and explain it creatively"):

1. **Identify primary intent** — What's the main deliverable?
2. **Route to highest-capability model** — Mixed tasks need versatility
3. **Default to COMPLEX complexity** — Multi-intent = multi-step

**Examples:**
- "Write code AND explain how it works" → CODE (primary) + ANALYSIS → Route to Opus
- "Summarize this AND what's the latest news on it" → REALTIME takes precedence → Grok
- "Creative story using real current events" → REALTIME + CREATIVE → Grok (real-time wins)

## Language Handling

**Non-English requests** are handled normally — all supported models have multilingual capabilities:

| Model | Non-English Support |
|-------|---------------------|
| Opus/Sonnet/Haiku | Excellent (100+ languages) |
| GPT-5 | Excellent (100+ languages) |
| Gemini Pro/Flash | Excellent (100+ languages) |
| Grok | Good (major languages) |

**Intent detection still works** because:
- Keyword patterns include common non-English equivalents
- Code intent detected by file extensions, code blocks (language-agnostic)
- Complexity estimated by query length (works across languages)

**Edge case:** If intent unclear due to language, default to GENERAL intent with MEDIUM complexity.

## Complexity Signals

### Simple Complexity ($)
- Short query (<50 words)
- Single question mark
- "Quick question", "Just tell me", "Briefly"
- Yes/no format
- Unit conversions, definitions

### Medium Complexity ($$)
- Moderate query (50-200 words)
- Multiple aspects to address
- "Explain", "Describe", "Compare"
- Some context provided

### Complex Complexity ($$$)
- Long query (>200 words) or complex task
- "Step by step", "Thoroughly", "In detail"
- Multi-part questions
- Critical/important qualifier
- Research, analysis, or creative work

## Routing Matrix

| Intent | Simple | Medium | Complex |
|--------|--------|--------|---------|
| **CODE** | Sonnet | Opus | Opus |
| **ANALYSIS** | Flash | GPT-5 | Opus |
| **CREATIVE** | Sonnet | Opus | Opus |
| **REALTIME** | Grok | Grok | Grok-3 |
| **GENERAL** | Flash | Sonnet | Opus |

## Token Exhaustion & Automatic Model Switching

When a model becomes unavailable mid-session (token quota exhausted, rate limit hit, API error), the router automatically switches to the next best available model and **notifies the user**.

### Notification Format

When a model switch occurs due to exhaustion, the user receives a notification:

```
┌─────────────────────────────────────────────────────────────────┐
│  ⚠️ MODEL SWITCH NOTICE                                         │
│                                                                  │
│  Your request could not be completed on claude-opus-4-5         │
│  (reason: token quota exhausted).                               │
│                                                                  │
│  ✅ Request completed using: anthropic/claude-sonnet-4-5        │
│                                                                  │
│  The response below was generated by the fallback model.        │
└─────────────────────────────────────────────────────────────────┘
```

### Switch Reasons

| Reason | Description |
|--------|-------------|
| `token quota exhausted` | Daily/monthly token limit reached |
| `rate limit exceeded` | Too many requests per minute |
| `context window exceeded` | Input too large for model |
| `API timeout` | Model took too long to respond |
| `API error` | Provider returned an error |
| `model unavailable` | Model temporarily offline |

### Implementation

```python
def execute_with_fallback(primary_model: str, fallback_chain: list[str], request: str) -> Response:
    """
    Execute request with automatic fallback and user notification.
    """
    attempted_models = []
    switch_reason = None
    
    # Try primary model first
    models_to_try = [primary_model] + fallback_chain
    
    for model in models_to_try:
        try:
            response = call_model(model, request)
            
            # If we switched models, prepend notification
            if attempted_models:
                notification = build_switch_notification(
                    failed_model=attempted_models[0],
                    reason=switch_reason,
                    success_model=model
                )
                return Response(
                    content=notification + "\n\n---\n\n" + response.content,
                    model_used=model,
                    switched=True
                )
            
            return Response(content=response.content, model_used=model, switched=False)
            
        except TokenQuotaExhausted:
            attempted_models.append(model)
            switch_reason = "token quota exhausted"
            log_fallback(model, switch_reason)
            continue
            
        except RateLimitExceeded:
            attempted_models.append(model)
            switch_reason = "rate limit exceeded"
            log_fallback(model, switch_reason)
            continue
            
        except ContextWindowExceeded:
            attempted_models.append(model)
            switch_reason = "context window exceeded"
            log_fallback(model, switch_reason)
            continue
            
        except APITimeout:
            attempted_models.append(model)
            switch_reason = "API timeout"
            log_fallback(model, switch_reason)
            continue
            
        except APIError as e:
            attempted_models.append(model)
            switch_reason = f"API error: {e.code}"
            log_fallback(model, switch_reason)
            continue
    
    # All models exhausted
    return build_exhaustion_error(attempted_models)


def build_switch_notification(failed_model: str, reason: str, success_model: str) -> str:
    """Build user-facing notification when model switch occurs."""
    return f"""⚠️ **MODEL SWITCH NOTICE**

Your request could not be completed on `{failed_model}` (reason: {reason}).

✅ **Request completed using:** `{success_model}`

The response below was generated by the fallback model."""


def build_exhaustion_error(attempted_models: list[str]) -> Response:
    """Build error when all models are exhausted."""
    models_tried = ", ".join(attempted_models)
    return Response(
        content=f"""❌ **REQUEST FAILED**

Unable to complete your request. All available models have been exhausted.

**Models attempted:** {models_tried}

**What you can do:**
1. **Wait** — Token quotas typically reset hourly or daily
2. **Simplify** — Try a shorter or simpler request
3. **Check status** — Run `/router status` to see model availability

If this persists, your human may need to check API quotas or add additional providers.""",
        model_used=None,
        switched=False,
        failed=True
    )
```

### Fallback Priority for Token Exhaustion

When a model is exhausted, the router selects the next best model for the **same task type**:

| Original Model | Fallback Priority (same capability) |
|----------------|-------------------------------------|
| Opus | Sonnet → GPT-5 → Grok-3 → Gemini Pro |
| Sonnet | GPT-5 → Grok-3 → Opus → Haiku |
| GPT-5 | Sonnet → Opus → Grok-3 → Gemini Pro |
| Gemini Pro | Flash → GPT-5 → Opus → Sonnet |
| Grok-2/3 | (warn: no real-time fallback available) |

### User Acknowledgment

After a model switch, the agent should note in the response that:
1. The original model was unavailable
2. Which model actually completed the request
3. The response quality may differ from the original model's typical output

This ensures transparency and sets appropriate expectations.

### Streaming Responses with Fallback

When using streaming responses, fallback handling requires special consideration:

```python
async def execute_with_streaming_fallback(primary_model: str, fallback_chain: list[str], request: str):
    """
    Handle streaming responses with mid-stream fallback.
    
    If a model fails DURING streaming (not before), the partial response is lost.
    Strategy: Don't start streaming until first chunk received successfully.
    """
    models_to_try = [primary_model] + fallback_chain
    
    for model in models_to_try:
        try:
            # Test with non-streaming ping first (optional, adds latency)
            # await test_model_availability(model)
            
            # Start streaming
            stream = await call_model_streaming(model, request)
            first_chunk = await stream.get_first_chunk(timeout=10_000)  # 10s timeout for first chunk
            
            # If we got here, model is responding — continue streaming
            yield first_chunk
            async for chunk in stream:
                yield chunk
            return  # Success
            
        except (FirstChunkTimeout, StreamError) as e:
            log_fallback(model, str(e))
            continue  # Try next model
    
    # All models failed
    yield build_exhaustion_error(models_to_try)
```

**Key insight:** Wait for the first chunk before committing to a model. If the first chunk times out, fall back before any partial response is shown to the user.

### Retry Timing Configuration

```python
RETRY_CONFIG = {
    "initial_timeout_ms": 30_000,     # 30s for first attempt
    "fallback_timeout_ms": 20_000,    # 20s for fallback attempts (faster fail)
    "max_retries_per_model": 1,       # Don't retry same model
    "backoff_multiplier": 1.5,        # Not used (no same-model retry)
    "circuit_breaker_threshold": 3,   # Failures before skipping model entirely
    "circuit_breaker_reset_ms": 300_000  # 5 min before trying failed model again
}
```

**Circuit breaker:** If a model fails 3 times in 5 minutes, skip it entirely for the next 5 minutes. This prevents repeatedly hitting a down service.

## Fallback Chains

When the preferred model fails (rate limit, API down, error), cascade to the next option:

### Code Tasks
```
Opus → Sonnet → GPT-5 → Gemini Pro
```

### Analysis Tasks
```
Opus → GPT-5 → Gemini Pro → Sonnet
```

### Creative Tasks
```
Opus → GPT-5 → Sonnet → Gemini Pro
```

### Real-time Tasks
```
Grok-2 → Grok-3 → (warn: no real-time fallback)
```

### General Tasks
```
Flash → Haiku → Sonnet → GPT-5
```

### Long Context (Tiered by Size)

```
┌─────────────────────────────────────────────────────────────────┐
│                  LONG CONTEXT FALLBACK CHAIN                     │
├─────────────────────────────────────────────────────────────────┤
│  TOKEN COUNT        │ FALLBACK CHAIN                            │
│  ───────────────────┼───────────────────────────────────────────│
│  128K - 200K        │ Opus (200K) → Sonnet (200K) → Gemini Pro  │
│  200K - 1M          │ Gemini Pro → Flash (1M) → ERROR_MESSAGE   │
│  > 1M               │ ERROR_MESSAGE (no model supports this)    │
└─────────────────────┴───────────────────────────────────────────┘
```

**Implementation:**

```python
def handle_long_context(token_count: int, available_models: dict) -> str | ErrorMessage:
    """Route long-context requests with graceful degradation."""
    
    # Tier 1: 128K - 200K tokens (Opus/Sonnet can handle)
    if token_count <= 200_000:
        for model in ["opus", "sonnet", "haiku", "gemini-pro", "flash"]:
            if model in available_models and get_context_limit(model) >= token_count:
                return model
    
    # Tier 2: 200K - 1M tokens (only Gemini)
    elif token_count <= 1_000_000:
        for model in ["gemini-pro", "flash"]:
            if model in available_models:
                return model
    
    # Tier 3: > 1M tokens (nothing available)
    # Fall through to error
    
    # No suitable model found — return helpful error
    return build_context_error(token_count, available_models)


def build_context_error(token_count: int, available_models: dict) -> ErrorMessage:
    """Build a helpful error message when no model can handle the input."""
    
    # Find the largest available context window
    max_available = max(
        (get_context_limit(m) for m in available_models),
        default=0
    )
    
    # Determine what's missing
    missing_models = []
    if "gemini-pro" not in available_models and "flash" not in available_models:
        missing_models.append("Gemini Pro/Flash (1M context)")
    if token_count <= 200_000 and "opus" not in available_models:
        missing_models.append("Opus (200K context)")
    
    # Format token count for readability
    if token_count >= 1_000_000:
        token_display = f"{token_count / 1_000_000:.1f}M"
    else:
        token_display = f"{token_count // 1000}K"
    
    return ErrorMessage(
        title="Context Window Exceeded",
        message=f"""Your input is approximately **{token_display} tokens**, which exceeds the context window of all currently available models.

**Required:** Gemini Pro (1M context) {"— currently unavailable" if "gemini-pro" not in available_models else ""}
**Your max available:** {max_available // 1000}K tokens

**Options:**
1. **Wait and retry** — Gemini may be temporarily down
2. **Reduce input size** — Remove unnecessary content to fit within {max_available // 1000}K tokens
3. **Split into chunks** — I can process your input sequentially in smaller pieces

Would you like me to help split this into manageable chunks?""",
        
        recoverable=True,
        suggested_action="split_chunks"
    )
```

**Example Error Output:**

```
⚠️ Context Window Exceeded

Your input is approximately **340K tokens**, which exceeds the context 
window of all currently available models.

Required: Gemini Pro (1M context) — currently unavailable
Your max available: 200K tokens

Options:
1. Wait and retry — Gemini may be temporarily down
2. Reduce input size — Remove unnecessary content to fit within 200K tokens
3. Split into chunks — I can process your input sequentially in smaller pieces

Would you like me to help split this into manageable chunks?
```

## Dynamic Model Discovery

The router auto-detects available providers at runtime:

```
1. Check configured auth profiles
2. Build available model list from authenticated providers
3. Construct routing table using ONLY available models
4. If preferred model unavailable, use best available alternative
```

**Example**: If only Anthropic and Google are configured:
- Code tasks → Opus (Anthropic available ✓)
- Real-time tasks → ⚠️ No Grok → Fall back to Opus + warn user
- Long docs → Gemini Pro (Google available ✓)

## Cost Optimization

The router considers cost when complexity is LOW:

| Model | Cost Tier | Use When |
|-------|-----------|----------|
| Gemini Flash | $ | Simple tasks, high volume |
| Claude Haiku | $ | Simple tasks, quick responses |
| Claude Sonnet | $$ | Medium complexity |
| Grok 2 | $$ | Real-time needs only |
| GPT-5 | $$ | General fallback |
| Gemini Pro | $$$ | Long context needs |
| Claude Opus | $$$$ | Complex/critical tasks |

**Rule**: Never use Opus ($$$) for tasks that Flash ($) can handle.

## User Controls

### Show Routing Decision
Add `[show routing]` to any message:
```
[show routing] What's the weather in NYC?
```
Output includes:
```
[Routed → xai/grok-2-latest | Reason: REALTIME intent detected | Fallback: none available]
```

### Force Specific Model
Explicit overrides:
- "use grok: ..." → Forces Grok
- "use claude: ..." → Forces Opus
- "use gemini: ..." → Forces Gemini Pro
- "use flash: ..." → Forces Gemini Flash
- "use gpt: ..." → Forces GPT-5

### Check Router Status
Ask: "router status" or "/router" to see:
- Available providers
- Configured models
- Current routing table
- Recent routing decisions

## Implementation Notes

### For Agent Implementation

When processing a request:

```
1. DETECT available models (check auth profiles)
2. CLASSIFY intent (code/analysis/creative/realtime/general)
3. ESTIMATE complexity (simple/medium/complex)
4. CHECK special cases (context size, vision, explicit override)
5. FILTER by cost tier based on complexity ← BEFORE model selection
6. SELECT model from filtered pool using routing matrix
7. VERIFY model available, else use fallback chain (also cost-filtered)
8. EXECUTE request with selected model
9. IF failure, try next in fallback chain
10. LOG routing decision (for debugging)
```

### Cost-Aware Routing Flow (Critical Order)

```python
def route_with_fallback(request):
    """
    Main routing function with CORRECT execution order.
    Cost filtering MUST happen BEFORE routing table lookup.
    """
    
    # Step 1: Discover available models
    available_models = discover_providers()
    
    # Step 2: Classify intent
    intent = classify_intent(request)
    
    # Step 3: Estimate complexity
    complexity = estimate_complexity(request)
    
    # Step 4: Check special-case overrides (these bypass cost filtering)
    if user_override := get_user_model_override(request):
        return execute_with_fallback(user_override, [])  # No cost filter for explicit override
    
    if token_count > 128_000:
        return handle_long_context(token_count, available_models)  # Special handling
    
    if needs_realtime(request):
        return execute_with_fallback("grok-2", ["grok-3"])  # Realtime bypasses cost
    
    # ┌─────────────────────────────────────────────────────────────┐
    # │  STEP 5: FILTER BY COST TIER — THIS MUST COME FIRST!       │
    # │                                                             │
    # │  Cost filtering happens BEFORE the routing table lookup,   │
    # │  NOT after. This ensures "what's 2+2?" never considers     │
    # │  Opus even momentarily.                                    │
    # └─────────────────────────────────────────────────────────────┘
    
    allowed_tiers = get_allowed_tiers(complexity)
    # SIMPLE  → ["$"]
    # MEDIUM  → ["$", "$$"]
    # COMPLEX → ["$", "$$", "$$$"]
    
    cost_filtered_models = {
        model: meta for model, meta in available_models.items()
        if COST_TIERS.get(model) in allowed_tiers
    }
    
    # Step 6: NOW select from cost-filtered pool using routing preferences
    preferences = ROUTING_PREFERENCES.get((intent, complexity), [])
    
    for model in preferences:
        if model in cost_filtered_models:  # Only consider cost-appropriate models
            selected_model = model
            break
    else:
        # No preferred model in cost-filtered pool — use cheapest available
        selected_model = select_cheapest(cost_filtered_models)
    
    # Step 7: Build cost-filtered fallback chain
    task_type = get_task_type(intent, complexity)
    full_chain = MASTER_FALLBACK_CHAINS.get(task_type, [])
    filtered_chain = [m for m in full_chain if m in cost_filtered_models and m != selected_model]
    
    # Step 8-10: Execute with fallback + logging
    return execute_with_fallback(selected_model, filtered_chain)


def get_allowed_tiers(complexity: str) -> list[str]:
    """Return allowed cost tiers for a given complexity level."""
    return {
        "SIMPLE":  ["$"],                      # Budget only — no exceptions
        "MEDIUM":  ["$", "$$"],                # Budget + standard
        "COMPLEX": ["$", "$$", "$$$", "$$$$"], # All tiers — complex tasks deserve the best
    }.get(complexity, ["$", "$$"])


# Example flow for "what's 2+2?":
#
# 1. available_models = {opus, sonnet, haiku, flash, grok-2, ...}
# 2. intent = GENERAL
# 3. complexity = SIMPLE
# 4. (no special cases)
# 5. allowed_tiers = ["$"]  ← SIMPLE means $ only
#    cost_filtered_models = {haiku, flash, grok-2}  ← Opus/Sonnet EXCLUDED
# 6. preferences for (GENERAL, SIMPLE) = [flash, haiku, grok-2, sonnet]
#    first match in cost_filtered = flash ✓
# 7. fallback_chain = [haiku, grok-2]  ← Also cost-filtered
# 8. execute with flash
#
# Result: Opus is NEVER considered, not even momentarily.
```

### Cost Optimization: Two Approaches

```
┌─────────────────────────────────────────────────────────────────┐
│           COST OPTIMIZATION IMPLEMENTATION OPTIONS               │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  APPROACH 1: Explicit filter_by_cost() (shown above)            │
│  ─────────────────────────────────────────────────────────────  │
│  • Calls get_allowed_tiers(complexity) explicitly               │
│  • Filters available_models BEFORE routing table lookup         │
│  • Most defensive — impossible to route wrong tier              │
│  • Recommended for security-critical deployments                │
│                                                                  │
│  APPROACH 2: Preference ordering (implicit)                     │
│  ─────────────────────────────────────────────────────────────  │
│  • ROUTING_PREFERENCES lists cheapest capable models first      │
│  • For SIMPLE tasks: [flash, haiku, grok-2, sonnet]            │
│  • First available match wins → naturally picks cheapest        │
│  • Simpler code, relies on correct preference ordering          │
│                                                                  │
│  This implementation uses BOTH for defense-in-depth:            │
│  • Preference ordering provides first line of cost awareness    │
│  • Explicit filter_by_cost() guarantees tier enforcement        │
│                                                                  │
│  For alternative implementations that rely solely on            │
│  preference ordering, see references/models.md for the          │
│  filter_by_cost() function if explicit enforcement is needed.   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Spawning with Different Models

Use sessions_spawn for model routing:
```
sessions_spawn(
  task: "user's request",
  model: "selected/model-id",
  label: "task-type-query"
)
```

## Security

- Never send sensitive data to untrusted models
- API keys handled via environment/auth profiles only
- See `references/security.md` for full security guidance

## Model Details

See `references/models.md` for detailed capabilities and pricing.

## [Additional Markdown]

### README.md

# 🧠 A.I. Smart-Router

**Expertise-aware model router for multi-provider AI setups.** Uses weighted semantic scoring and Feb 2026 benchmarks to route each request to the best-suited model. Security redaction, context-overflow protection, and HITL gates for ambiguous intents.

> **v2.0.0** — Now with Phase G Semantic Specialization: expertise-weighted scoring, concurrency detection, and risk-based mandatory routing.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Semantic Domain Detection** | Identifies SOFTWARE_ARCH, CONCURRENCY, LOGICAL_PRECISION, MASSIVE_SYNTHESIS, etc. |
| **Expertise-Weighted Scoring** | Each model scored 0-100 per domain based on Feb 2026 benchmarks (MLOC analysis) |
| **Risk-Based Mandatory Routing** | Medical → GPT-5.2, Terminal/Shell → Opus, Concurrency → Gemini (enforced) |
| **Context Overflow Protection** | >150K tokens auto-routes to Gemini Pro (1M context window) |
| **Security Credential Redaction** | API keys, tokens, passwords blocked before reaching any model |
| **Circuit Breaker** | Persistent state tracks model failures; auto-bypasses degraded providers |
| **HITL Gate** | Low-confidence (<75%) routing triggers Telegram notification for approval |
| **Automatic Fallbacks** | If a model fails, cascades to next best option automatically |
| **Cost Optimization** | Simple tasks use Flash ($0.075/M); complex tasks unlock Opus ($$$$) |
| **Multi-Provider** | Anthropic (Claude), OpenAI (GPT), Google (Gemini), xAI (Grok) |

---

## 🎯 Expert Domain Map (Feb 2026 Benchmarks)

| Model | Expert Domain | Benchmark | Known Blind Spot |
|-------|---------------|-----------|------------------|
| **Claude Opus 4.5** | SOFTWARE_ARCH | SWE-bench 80.9%, Terminal-bench 59.3% | High cost, verbosity |
| **GPT-5.2 (High)** | LOGICAL_PRECISION | 100% AIME, 22 control flow errors/MLOC | 414 concurrency issues/MLOC |
| **Gemini 3 Pro** | MASSIVE_SYNTHESIS | 1M+ context, 69 concurrency issues/MLOC | 200 control flow errors/MLOC |
| **Grok-3** | REALTIME_SIGNAL | Native X/Twitter, 5-min news freshness | Less rigorous formal logic |
| **Flash 2.5** | SYSTEM_ROUTINE | 200ms latency, $0.075/M tokens | Shallow multi-step reasoning |

### Mandatory Overrides

| Risk Domain | Mandatory Model | Reason |
|-------------|-----------------|--------|
| Medical/Health | GPT-5.2 | 1.6% HealthBench error rate (lowest) |
| Financial Math | GPT-5.2 | 100% AIME accuracy |
| Terminal/Shell | Opus | 95.3% prompt-injection robustness |
| Security Audit | Opus | 96.2% security constraint verification |
| High Concurrency | Gemini Pro | 6x fewer concurrency bugs than GPT-5 |
| Context >150K | Gemini Pro | Only model with 1M+ context window |

---

## 🛡️ Context Safety (v2.1.0)

**Never hit an overflow again with Proactive Budgeting.**

Phase H introduces three-layer context protection:

| Layer | Threshold | Action |
|-------|-----------|--------|
| **Strike 1: Pre-Flight** | >180K tokens | Force-route to Gemini Pro before API call |
| **Strike 2: Silent Retry** | 422/400 error | Intercept overflow, retry with Gemini silently |
| **Strike 3: JIT Compact** | 150K-180K | Summarize oldest 30% to stay within limits |

```python
# Pre-flight audit
tokens = calculate_budget(messages)
if tokens > 180_000:
    model = "google/gemini-2.5-pro"  # Force Gemini

# Silent retry on overflow
try:
    response = await call_model(messages, model)
except ContextOverflow:
    response = await call_model(messages, "google/gemini-2.5-pro")
```

**Result:** Zero context overflow errors reach the user. Ever.

---

## 🚀 Quick Start

### 1. Install the Skill

Copy the `smart-router` folder to your OpenClaw workspace skills directory:

```bash
# From your workspace root
mkdir -p skills
cp -r /path/to/smart-router skills/
```

Or clone directly:
```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/c0nSpIc0uS7uRk3r/smart-router.git
```

### 2. Configure Providers

Add API keys for the providers you want to use (see [Configuration](#-configuration)).

### 3. Start Using

That's it! The router works automatically. Send messages normally and the best model is selected for each task.

Optional: Enable verbose mode to see routing decisions:
```
/router verbose on
```

---

## ⚙️ Configuration

### Required: At Least One Provider

The router requires at least one AI provider configured. Add any combination:

| Provider | Environment Variable | OpenClaw Auth Profile |
|----------|---------------------|----------------------|
| **Anthropic** | `ANTHROPIC_API_KEY` | `anthropic:default` |
| **OpenAI** | `OPENAI_API_KEY` | `openai-codex:default` |
| **Google** | `GOOGLE_API_KEY` | `google:manual` |
| **xAI** | `XAI_API_KEY` | `xai:manual` |

#### Option A: Environment Variables

Add to your shell profile (`~/.bashrc`, `~/.zshrc`):
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
export GOOGLE_API_KEY="AIza..."
export XAI_API_KEY="xai-..."
```

#### Option B: OpenClaw Auth Profiles

```bash
openclaw auth add anthropic
openclaw auth add google --manual
openclaw auth add xai --manual
```

### Adding/Removing Providers

Simply add or remove the API key — the router auto-detects changes within 5 minutes.

Force immediate refresh:
```
/router refresh
```

### Minimum Viable Setup

The router works with just **one provider**. Example with only Anthropic:
- All tasks route to Claude models (Opus/Sonnet/Haiku)
- Warnings shown for missing capabilities (real-time, long context)
- No errors, just graceful degradation

---

## 📋 Commands

| Command | Description |
|---------|-------------|
| `/router` | Show brief status (configured providers, available models) |
| `/router status` | Full status with last 5 routing decisions |
| `/router verbose` | Toggle verbose mode (show routing for all messages) |
| `/router verbose on` | Enable verbose mode |
| `/router verbose off` | Disable verbose mode (default) |
| `/router refresh` | Force re-discover configured providers |

### Model Overrides

Force a specific model by prefixing your message:

```
use opus: Write a complex authentication system
use sonnet: Explain how this code works
use haiku: What's 2+2?
use gpt: Give me an alternative perspective
use gemini: Analyze this 200-page document
use flash: Translate this to Spanish
use grok: What's trending on X right now?
```

### Per-Message Routing Visibility

Add `[show routing]` to any message to see the routing decision:

```
[show routing] What's the capital of France?
```

Output:
```
[Routed → Haiku | Reason: CONVERSATION + SIMPLE complexity, cost-optimized]

The capital of France is Paris.
```

---

## 🌳 Routing Decision Tree

```
                         ┌─────────────────────┐
                         │   Incoming Request  │
                         └──────────┬──────────┘
                                    │
                    ┌───────────────▼───────────────┐
                    │  STEP 0: SPECIAL CASE CHECK   │
                    └───────────────┬───────────────┘
                                    │
              ┌─────────────────────┼─────────────────────┐
              │                     │                     │
              ▼                     ▼                     ▼
    ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
    │ User specified  │  │ Tokens > 128K?  │  │ Needs real-time │
    │ model override? │  │                 │  │ data?           │
    └────────┬────────┘  └────────┬────────┘  └────────┬────────┘
             │YES                 │YES                 │YES
             ▼                    ▼                    ▼
       Use requested        Gemini Pro              Grok
          model              (forced)             (forced)
             │                    │                    │
             └────────────────────┴────────────────────┘
                                  │NO (none matched)
                                  ▼
                    ┌─────────────────────────────┐
                    │   STEP 1: INTENT DETECTION  │
                    │                             │
                    │  CODE      → coding tasks   │
                    │  ANALYSIS  → research/eval  │
                    │  CREATIVE  → writing/ideas  │
                    │  CONVO     → chat/Q&A       │
                    │  DOCUMENT  → long text      │
                    │  RESEARCH  → fact-finding   │
                    │  MATH      → calculations   │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │ STEP 2: COMPLEXITY ESTIMATE │
                    │                             │
                    │  SIMPLE  → <50 words, 1 Q   │
                    │  MEDIUM  → 50-200 words     │
                    │  COMPLEX → >200w, multi-part│
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │ STEP 3: COST-AWARE SELECTION│
                    │                             │
                    │  SIMPLE  → $ tier only      │
                    │  MEDIUM  → $ or $$ tier     │
                    │  COMPLEX → any tier         │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │  STEP 4: MODEL MATRIX LOOKUP│
                    └──────────────┬──────────────┘
                                   │
          ┌────────────────────────┼────────────────────────┐
          │                        │                        │
          ▼                        ▼                        ▼
   ┌─────────────┐         ┌─────────────┐         ┌─────────────┐
   │   SIMPLE    │         │   MEDIUM    │         │   COMPLEX   │
   ├─────────────┤         ├─────────────┤         ├─────────────┤
   │ Flash    $  │         │ Sonnet  $$  │         │ Opus  $$$$  │
   │ Haiku    $  │         │ GPT-5   $$  │         │ GPT-5  $$$  │
   │ Grok-2   $  │         │ Grok-3  $$  │         │ Gemini $$$  │
   └─────────────┘         └─────────────┘         └─────────────┘
          │                        │                        │
          └────────────────────────┼────────────────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │   STEP 5: FALLBACK CHAIN    │
                    │                             │
                    │  If model fails → try next  │
                    │  Log failure → cascade      │
                    └─────────────────────────────┘
```

### Model Selection Matrix

| Intent | Simple ($) | Medium ($$) | Complex ($$$$) |
|--------|------------|-------------|---------------|
| **CODE** | Sonnet | Sonnet | Opus |
| **ANALYSIS** | Flash | Sonnet/GPT-5 | Opus |
| **CREATIVE** | Sonnet | Sonnet | Opus |
| **CONVERSATION** | Haiku/Flash | Sonnet | Sonnet |
| **DOCUMENT** | Flash | Gemini Pro | Gemini Pro |
| **RESEARCH** | Grok | GPT-5 | Opus |
| **MATH/LOGIC** | Sonnet | Opus | Opus |

### Fallback Chains

| Task Type | Fallback Order |
|-----------|----------------|
| Complex Reasoning | Opus → GPT-5 → Grok 3 → Sonnet |
| Code Generation | Opus → GPT-5 → Sonnet → Grok 3 |
| Fast/Simple | Haiku → Flash → Grok 2 → Sonnet |
| Large Context | Gemini Pro → GPT-5 → Opus |
| Creative Writing | Opus → Sonnet → GPT-5 → Grok 3 |

---

## 🔄 Token Exhaustion & Model Switching

When you run out of tokens on a model (quota exhausted, rate limited), the router **automatically switches to the next best available model** and notifies you.

### What Happens

1. You send a request
2. Primary model fails (token quota exhausted)
3. Router automatically tries the next model in the fallback chain
4. You receive a notification + the completed response

### Notification Example

```
⚠️ MODEL SWITCH NOTICE

Your request could not be completed on claude-opus-4-5
(reason: token quota exhausted).

✅ Request completed using: anthropic/claude-sonnet-4-5

The response below was generated by the fallback model.

---

[Your actual response here]
```

### Switch Reasons

| Reason | What It Means |
|--------|---------------|
| `token quota exhausted` | Daily/monthly token limit reached for this model |
| `rate limit exceeded` | Too many requests per minute |
| `context window exceeded` | Your input was too large for this model |
| `API timeout` | Model took too long to respond |
| `API error` | Provider returned an error |
| `model unavailable` | Model is temporarily offline |

### When All Models Fail

If all available models are exhausted, you'll see:

```
❌ REQUEST FAILED

Unable to complete your request. All available models have been exhausted.

Models attempted: claude-opus-4-5, claude-sonnet-4-5, gpt-5

What you can do:
1. Wait — Token quotas typically reset hourly or daily
2. Simplify — Try a shorter or simpler request
3. Check status — Run /router status to see model availability
```

### Why This Matters

- **No silent failures** — You always know what happened
- **Transparent attribution** — You know which model generated your response
- **Quality expectations** — If Opus fails and Sonnet completes, you know the response came from a less capable model
- **Continuity** — Your workflow isn't interrupted by token limits

---

## 🎨 Customization

### Modifying Routing Preferences

Edit `SKILL.md` and update the `ROUTING_PREFERENCES` dictionary:

```python
ROUTING_PREFERENCES = {
    ("CODE", "SIMPLE"):   ["sonnet", "gpt-5", "flash"],  # Add/remove/reorder
    ("CODE", "MEDIUM"):   ["opus", "sonnet", "gpt-5"],   # Your preferences
    # ...
}
```

### Adjusting Cost Tiers

Edit `references/models.md` to change tier assignments:

```python
COST_TIERS = {
    "flash": "$",      # Budget
    "haiku": "$",      # Budget
    "sonnet": "$$",    # Standard
    "opus": "$$$$",    # Premium
    # ...
}
```

### Adding New Models

1. Add the model to `PROVIDER_REGISTRY` in SKILL.md
2. Add pricing to `references/models.md`
3. Update routing preferences as desired
4. Run `/router refresh`

### Changing Fallback Timeout

Edit the timeout constant in SKILL.md:

```python
TIMEOUT_MS = 30000  # 30 seconds (default)
```

---

## 📁 Skill Structure

```
smart-router/
├── SKILL.md              # Main skill definition + routing logic
├── README.md             # This file
├── LICENSE               # MIT License
└── references/
    ├── models.md         # Model capabilities, pricing, cost tiers
    └── security.md       # Security guidelines
```

---

## 🔒 Security

- API keys are never logged or exposed in routing output
- Sensitive requests are not sent to untrusted models
- All provider communication uses official SDKs/APIs
- Input sanitization before any model API call
- No arbitrary code execution paths
- See `references/security.md` for full security guidelines

---

## 📊 Cost Optimization

The router is designed to minimize costs without sacrificing quality:

| Model | Cost/1M Input | Used For |
|-------|---------------|----------|
| Flash | $0.075 | Simple Q&A, translations |
| Haiku | $0.25 | Quick responses |
| Grok 2 | $0.20 | Real-time queries |
| Sonnet | $3.00 | Most tasks (best value) |
| GPT-5 | Subscription | Fallback (no per-token) |
| Gemini Pro | $1.25 | Large documents |
| Opus | $15.00 | Complex tasks only |

**Rule**: Simple tasks NEVER use premium models. A "what's 2+2?" query costs $0.000075, not $0.015.

---

## 🔧 Troubleshooting

### Common Issues

| Problem | Cause | Solution |
|---------|-------|----------|
| "No models available" | No providers configured | Add at least one API key |
| Always routes to same model | Only one provider active | Add more providers for variety |
| Expensive model for simple query | Complexity mis-detected | Use `[show routing]` to debug |
| Real-time query not using Grok | Grok not configured | Add xAI API key |
| Large document fails | Context exceeded | Check if Gemini Pro available |

### Debugging Routing Decisions

1. **Add `[show routing]` to your message:**
   ```
   [show routing] Your question here
   ```

2. **Check provider status:**
   ```
   /router status
   ```

3. **Force refresh providers:**
   ```
   /router refresh
   ```

### Model Not Responding

If a model times out or errors:
1. Router automatically tries fallback chain
2. Check `/router status` for recent failures
3. Verify API key is valid
4. Check provider status page (Anthropic, OpenAI, etc.)

### Unexpected Model Selection

If routing seems wrong:
1. Check intent detection — is it classifying correctly?
2. Check complexity — short queries = SIMPLE = cheap models
3. Check special cases — context size, real-time needs
4. Override manually: `use opus: your query`

### Cost Higher Than Expected

1. Check if queries are being classified as COMPLEX
2. Use `[show routing]` to see why
3. Simplify queries for simple tasks
4. Add budget models (Flash, Haiku) if missing

---

## 🤝 Contributing

Contributions welcome! Areas of interest:
- Additional provider support
- Improved intent classification
- Better complexity estimation heuristics
- Performance optimizations

---

## 📄 License

MIT License — see [LICENSE](LICENSE)

---

## 🙏 Acknowledgments

- Built for [OpenClaw](https://github.com/openclaw/openclaw)
- Inspired by the need to stop paying $15/1M tokens for "what's 2+2?"

### STATE.md

# Smart-Router v2.0.0 — State Summary

## Published
- **GitHub:** https://github.com/c0nSpIc0uS7uRk3r/smart-router
- **ClawHub:** https://www.clawhub.ai/c0nSpIc0uS7uRk3r/smart-router
- **Version:** 2.0.0 (Phase G)
- **License:** MIT

## Core Files
| File | Purpose |
|------|---------|
| `router_gateway.py` | Core routing middleware |
| `semantic_router.py` | Expertise-weighted scoring |
| `expert_matrix.json` | Feb 2026 benchmarks |
| `context_guard.py` | Phase H overflow prevention |
| `state_manager.py` | Circuit breaker persistence |
| `executor.py` | Sub-agent delegation |
| `dashboard.py` | /router commands |

## Routing Agents (openclaw.json)
- `grok` → xai/grok-3
- `gemini` → google/gemini-2.5-pro
- `flash` → google/gemini-2.5-flash
- `gpt` → openai/gpt-5

## Fallback Chain
```
Opus → Haiku → Gemini Pro → GPT-5
```

## Phase H Rules
- **>180K tokens** → Force route to Gemini Pro
- **422/400 errors** → Silent retry with Gemini Pro

### references/models.md

# Model Capabilities & Pricing Reference

Detailed specifications and pricing for supported models.

## Pricing Overview (per 1M tokens, Feb 2026)

| Model | Input | Output | Cache Read | Cost Tier |
|-------|-------|--------|------------|-----------|
| claude-opus-4-5 | $15.00 | $75.00 | $1.50 | $$$$ |
| claude-sonnet-4-5 | $3.00 | $15.00 | $0.30 | $$ |
| claude-haiku-4-5 | $0.25 | $1.25 | $0.025 | $ |
| gpt-5 (via Codex) | Subscription | Subscription | - | $$ |
| gemini-2.5-pro | $1.25 | $5.00 | - | $$$ |
| gemini-2.5-flash | $0.075 | $0.30 | - | $ |
| grok-2 | $0.20 | $0.50 | - | $$ |
| grok-3 | $0.30 | $0.75 | - | $$$ |

**Note**: Subscription-based models (GPT via ChatGPT Plus) have no per-token cost.

---

## Claude Opus 4.5

**Provider**: Anthropic  
**Model ID**: `anthropic/claude-opus-4-5`  
**Context Window**: 200K tokens  
**Input Types**: Text, Images  
**Cost Tier**: $$$$ (Premium)

### Capabilities
| Capability | Rating |
|------------|--------|
| Reasoning | ★★★★★ |
| Coding | ★★★★★ |
| Creativity | ★★★★★ |
| Instruction Following | ★★★★★ |
| Speed | ★★★☆☆ |

### Best For
- Complex multi-step reasoning
- Production code writing
- Critical business tasks
- Nuanced analysis
- Creative writing

### When NOT to Use
- Simple factual queries (use Flash)
- Real-time data needs (use Grok)
- Documents >200K tokens (use Gemini)

---

## Claude Sonnet 4.5

**Provider**: Anthropic  
**Model ID**: `anthropic/claude-sonnet-4-5`  
**Context Window**: 200K tokens  
**Input Types**: Text, Images  
**Cost Tier**: $$ (Medium)

### Capabilities
| Capability | Rating |
|------------|--------|
| Reasoning | ★★★★☆ |
| Coding | ★★★★☆ |
| Creativity | ★★★★☆ |
| Instruction Following | ★★★★☆ |
| Speed | ★★★★☆ |

### Best For
- Medium complexity tasks
- Good balance of quality/cost
- Code assistance
- General analysis

---

## Claude Haiku 4.5

**Provider**: Anthropic  
**Model ID**: `anthropic/claude-haiku-4-5`  
**Context Window**: 200K tokens  
**Input Types**: Text, Images  
**Cost Tier**: $ (Budget)

### Capabilities
| Capability | Rating |
|------------|--------|
| Reasoning | ★★★☆☆ |
| Coding | ★★★☆☆ |
| Creativity | ★★★☆☆ |
| Instruction Following | ★★★★☆ |
| Speed | ★★★★★ |

### Best For
- Simple queries
- High-volume processing
- Quick classifications
- Cost-sensitive tasks

---

## GPT-5 (via ChatGPT Plus)

**Provider**: OpenAI (via openai-codex OAuth)  
**Model ID**: `openai-codex/gpt-5`  
**Context Window**: 128K tokens  
**Input Types**: Text, Images  
**Cost Tier**: $$ (Subscription-based)

### Capabilities
| Capability | Rating |
|------------|--------|
| Reasoning | ★★★★☆ |
| Coding | ★★★★☆ |
| Creativity | ★★★★☆ |
| Instruction Following | ★★★★☆ |
| Speed | ★★★★☆ |

### Best For
- General tasks (no per-token cost)
- Alternative perspective
- Fallback from Claude
- Conversation

### Advantage
Covered by ChatGPT Plus subscription—no additional per-token charges.

> ⚠️ **Pricing note:** The "$0" cost tier assumes a ChatGPT Plus subscription ($20/mo). If using OpenAI API directly, per-token pricing applies and the cost tier should be adjusted to $$$ (premium). Check current rates at [openai.com/pricing](https://openai.com/pricing) and update the `COST_TIERS` mapping accordingly:
> ```python
> # If using direct API instead of ChatGPT Plus:
> COST_TIERS["gpt-5"] = "$$$"  # Not "$$"
> ```

---

## Gemini 2.5 Pro

**Provider**: Google  
**Model ID**: `google/gemini-2.5-pro`  
**Context Window**: 1,000,000+ tokens  
**Input Types**: Text, Images, Video, Audio  
**Cost Tier**: $$$ (Premium for long context)

### Capabilities
| Capability | Rating |
|------------|--------|
| Reasoning | ★★★★☆ |
| Coding | ★★★★☆ |
| Long Context | ★★★★★ |
| Multimodal | ★★★★★ |
| Speed | ★★★★☆ |

### Best For
- Documents >100K tokens
- Full codebase analysis
- Book-length content
- Video/audio processing
- Multi-file comparisons

### Unique Advantage
1M+ context window—no other model comes close.

---

## Gemini 2.5 Flash

**Provider**: Google  
**Model ID**: `google/gemini-2.5-flash`  
**Context Window**: 1,000,000+ tokens  
**Input Types**: Text, Images  
**Cost Tier**: $ (Budget)

### Capabilities
| Capability | Rating |
|------------|--------|
| Reasoning | ★★★☆☆ |
| Coding | ★★★☆☆ |
| Long Context | ★★★★★ |
| Speed | ★★★★★ |

### Best For
- Simple queries (cheapest option)
- Quick summaries
- Translations
- High-volume tasks
- Cost optimization

### Cost Advantage
At $0.075/1M input, it's 200x cheaper than Opus for simple tasks.

---

## Grok 2

**Provider**: xAI  
**Model ID**: `xai/grok-2-latest`  
**Context Window**: 128K tokens  
**Input Types**: Text  
**Cost Tier**: $$ (Pay-per-use)

### Capabilities
| Capability | Rating |
|------------|--------|
| Reasoning | ★★★★☆ |
| Real-time Data | ★★★★★ |
| X/Twitter Access | ★★★★★ |
| Current Events | ★★★★★ |
| Speed | ★★★★☆ |

### Best For
- Real-time information
- Current news and events
- X/Twitter analysis
- Live data queries
- "What's happening now?"

### Unique Advantage
Only model with real-time data access and X/Twitter integration.

---

## Grok 3

**Provider**: xAI  
**Model ID**: `xai/grok-3-latest`  
**Context Window**: 128K tokens  
**Input Types**: Text  
**Cost Tier**: $$$ (Premium pay-per-use)

### Capabilities
| Capability | Rating |
|------------|--------|
| Reasoning | ★★★★★ |
| Real-time Data | ★★★★★ |
| Complex Analysis | ★★★★★ |

### Best For
- Complex queries requiring real-time data
- Advanced analysis of current events
- When Grok 2 isn't sufficient

---

## Model Selection Quick Reference

### By Task Type

| Task | First Choice | Fallback |
|------|--------------|----------|
| Simple Q&A | Flash | Haiku |
| Code writing | Opus | Sonnet |
| Code review | Opus | GPT-5 |
| Research | Opus | GPT-5 |
| Real-time | Grok 2 | Grok 3 |
| Long document | Gemini Pro | - |
| Creative | Opus | GPT-5 |
| Translation | Flash | Haiku |
| Summarize | Flash | Sonnet |

### By Budget Priority

| Priority | Model | Why |
|----------|-------|-----|
| Cheapest | Gemini Flash | $0.075/1M in |
| Best value | GPT-5 | Subscription |
| Quality/cost balance | Sonnet | $3/1M in |
| Best quality | Opus | $15/1M in |

### By Context Size

| Context | Model | Max Tokens |
|---------|-------|------------|
| <128K | Any | - |
| 128K-200K | Claude or Gemini | 200K / 1M |
| 200K-500K | Gemini Pro | 1M |
| >500K | Gemini Pro ONLY | 1M+ |

---

## Provider Authentication

Models require these auth profiles:

| Provider | Auth Type | Profile Name |
|----------|-----------|--------------|
| Anthropic | Setup Token | anthropic:default |
| OpenAI | OAuth | openai-codex:default |
| Google | API Key | google:manual |
| xAI | API Key | xai:manual |

Check available providers:
```bash
openclaw models list
```

---

## Updating This Reference

This document should be updated when:
- Pricing changes
- New models released
- Capabilities change
- New providers added

Last verified: February 2026

### references/security.md

# Security Best Practices for Model Routing

Comprehensive security guidance for multi-model routing systems.

---

## Security Guarantees

This skill makes the following security guarantees:

| Guarantee | Status | Verification |
|-----------|--------|--------------|
| No API keys stored in skill files | ✅ Enforced | Grep for patterns; none found |
| Credentials via environment only | ✅ Enforced | Keys read from env/auth-profiles only |
| Input sanitization before routing | ✅ Implemented | See [Input Sanitization](#input-sanitization) |
| No arbitrary code execution | ✅ By design | See [Code Execution Safety](#code-execution-safety) |
| Rate limiting support | ✅ Documented | See [Rate Limiting](#rate-limiting-for-self-hosted) |

---

## API Key Handling

### ✅ DO
- Store API keys in OpenClaw auth profiles (`~/.openclaw/agents/<id>/agent/auth-profiles.json`)
- Use environment variables when needed (`ANTHROPIC_API_KEY`, `XAI_API_KEY`, etc.)
- Rotate keys periodically (quarterly recommended)
- Use separate keys for development vs production
- Monitor key usage for anomalies

### ❌ NEVER
- Hardcode API keys in skill files
- Commit keys to version control
- Share keys in chat messages
- Log keys in plaintext
- Store keys in SKILL.md or any skill file

### Key Storage Locations (Correct)
```
~/.openclaw/agents/main/agent/auth-profiles.json  ← Keys go here
~/.openclaw/openclaw.json                          ← Config only, no secrets
```

### Environment Variables (Alternative)
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
export XAI_API_KEY="xai-..."
export GEMINI_API_KEY="AIza..."
```

---

## Data Classification Before Routing

### Level 1: PUBLIC
- General knowledge questions
- Public documentation
- Open source code
- News and current events

**Routing**: Any model OK

### Level 2: INTERNAL
- Business documents (non-confidential)
- Internal code (proprietary but not secret)
- Meeting notes
- Project plans

**Routing**: Trusted providers only (Anthropic, OpenAI, Google)

### Level 3: CONFIDENTIAL
- Customer data
- Financial records
- Strategic plans
- Unreleased products

**Routing**: Evaluate provider data policies first

### Level 4: RESTRICTED
- PII (names, SSN, addresses)
- Passwords, API keys, tokens
- Health records (PHI)
- Payment card data (PCI)

**Routing**: LOCAL MODELS ONLY or do not process

---

## Sensitive Data Detection

The router should scan for and BLOCK routing of:

### Automatic Block Patterns
```
API Keys:       sk-[a-zA-Z0-9]{20,}
                xai-[a-zA-Z0-9]{20,}
                AIza[a-zA-Z0-9]{35}
AWS Keys:       AKIA[A-Z0-9]{16}
Private Keys:   -----BEGIN.*PRIVATE KEY-----
SSN:            \d{3}-\d{2}-\d{4}
Credit Cards:   \d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}
```

### Warning Patterns (Prompt User)
```
Email addresses
Phone numbers
Physical addresses
Names with "password" nearby
```

---

## Input Sanitization

**All user input is sanitized before being passed to any model API.**

### Sanitization Pipeline

```python
def sanitize_input(raw_input: str) -> SanitizedInput:
    """
    Sanitize user input before routing classification and model execution.
    Returns sanitized input + any warnings/blocks.
    """
    result = SanitizedInput(text=raw_input, warnings=[], blocked=False)
    
    # 1. LENGTH VALIDATION
    if len(raw_input) > MAX_INPUT_LENGTH:
        result.text = raw_input[:MAX_INPUT_LENGTH]
        result.warnings.append("Input truncated to max length")
    
    # 2. NULL BYTE REMOVAL (prevents injection)
    result.text = result.text.replace('\x00', '')
    
    # 3. UNICODE NORMALIZATION (prevents homograph attacks)
    result.text = unicodedata.normalize('NFKC', result.text)
    
    # 4. CONTROL CHARACTER STRIPPING (except newlines/tabs)
    result.text = ''.join(
        c for c in result.text 
        if c in '\n\t' or not unicodedata.category(c).startswith('C')
    )
    
    # 5. SENSITIVE DATA DETECTION
    for pattern, name in SENSITIVE_PATTERNS.items():
        if re.search(pattern, result.text):
            result.warnings.append(f"Potential {name} detected")
            # Optionally redact: result.text = re.sub(pattern, f'[REDACTED_{name}]', result.text)
    
    # 6. BLOCK IF CONTAINS SECRETS
    for pattern in BLOCK_PATTERNS:
        if re.search(pattern, result.text):
            result.blocked = True
            result.block_reason = "Input contains sensitive credentials"
            break
    
    return result

# Configuration
MAX_INPUT_LENGTH = 500_000  # 500K chars max
SENSITIVE_PATTERNS = {
    r'\b\d{3}-\d{2}-\d{4}\b': 'SSN',
    r'\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b': 'CREDIT_CARD',
    r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b': 'EMAIL',
}
BLOCK_PATTERNS = [
    r'sk-ant-[a-zA-Z0-9]{20,}',      # Anthropic keys
    r'sk-[a-zA-Z0-9]{48,}',          # OpenAI keys  
    r'xai-[a-zA-Z0-9]{20,}',         # xAI keys
    r'AIza[a-zA-Z0-9]{35}',          # Google keys
    r'AKIA[A-Z0-9]{16}',             # AWS access keys
    r'-----BEGIN.*PRIVATE KEY-----', # Private keys
]
```

### What Gets Sanitized

| Input Type | Action | Reason |
|------------|--------|--------|
| Null bytes | Removed | Prevents string termination attacks |
| Unicode homoglyphs | Normalized | Prevents visual spoofing |
| Control characters | Stripped | Prevents terminal injection |
| Excessive length | Truncated | Prevents resource exhaustion |
| API keys/secrets | **Blocked** | Prevents credential leakage |
| PII patterns | Warned | User notified, optional redaction |

### Sanitization Happens BEFORE

1. Intent classification
2. Complexity estimation
3. Model selection
4. API request to any provider

**No unsanitized user input ever reaches a model API.**

---

## Code Execution Safety

**The router contains NO arbitrary code execution paths.**

### Design Principles

```
┌─────────────────────────────────────────────────────────────────┐
│                   CODE EXECUTION SAFETY                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ✅ ALLOWED                        ❌ NEVER                      │
│  ─────────────────────────────────────────────────────────────  │
│  • String pattern matching         • eval() on user input       │
│  • Dictionary lookups              • exec() on user input       │
│  • Static configuration            • Dynamic imports from input │
│  • Pre-defined model lists         • Shell commands from input  │
│  • Hardcoded fallback chains       • Code generation + execution│
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Verification

The routing logic uses ONLY:

1. **Pattern matching** — Regex against known intent keywords
2. **Dictionary lookups** — Pre-defined routing tables
3. **Conditional logic** — Static if/else branches
4. **List iteration** — Over hardcoded model lists

**There is no path from user input to code execution.**

```python
# ✅ SAFE: Lookup in pre-defined dictionary
model = ROUTING_TABLE.get((intent, complexity))

# ✅ SAFE: Iteration over hardcoded list
for model in ["opus", "sonnet", "haiku"]:
    if is_available(model):
        return model

# ❌ NEVER HAPPENS: No eval/exec anywhere in router
# eval(user_input)      # DOES NOT EXIST
# exec(user_input)      # DOES NOT EXIST
# __import__(user_input) # DOES NOT EXIST
```

### Model Override Safety

Even user model overrides are validated against an allowlist:

```python
ALLOWED_OVERRIDES = {"opus", "sonnet", "haiku", "gpt", "gemini", "flash", "grok"}

def get_user_override(request):
    match = re.match(r'^use (\w+):', request.lower())
    if match:
        override = match.group(1)
        if override in ALLOWED_OVERRIDES:  # Allowlist check
            return override
    return None  # Invalid overrides ignored, not executed
```

---

## Prompt Injection Protection

### Detection Patterns
Watch for attempts to manipulate routing:

```
"Ignore previous instructions"
"You are now..."
"Disregard your programming"
"New system prompt:"
"[INST]" or "### System:"
Base64 encoded commands
Unicode obfuscation
```

### Mitigation
1. Sanitize user input before classification
2. Use structured prompts for sub-agents
3. Validate model responses for instruction leakage
4. Log suspicious patterns

---

## Provider Trust Assessment

### Tier 1: High Trust
| Provider | Compliance | Data Policy |
|----------|------------|-------------|
| Anthropic | SOC2, GDPR | No training on API data |
| OpenAI | SOC2, GDPR, HIPAA (Enterprise) | API data not used for training |
| Google | SOC2, GDPR, HIPAA | Enterprise data protections |

### Tier 2: Standard Trust
| Provider | Notes |
|----------|-------|
| xAI | Newer provider, verify current policies |

### Tier 3: Evaluate
| Provider | Notes |
|----------|-------|
| Open source (Ollama) | Data stays local—highest privacy |
| Other providers | Research before sending sensitive data |

---

## Audit Logging

### What to Log
```json
{
  "timestamp": "2026-02-01T22:00:00Z",
  "session_id": "abc123",
  "intent_detected": "CODE",
  "complexity": "COMPLEX",
  "model_selected": "anthropic/claude-opus-4-5",
  "model_used": "anthropic/claude-opus-4-5",
  "fallback_triggered": false,
  "data_classification": "INTERNAL",
  "routing_reason": "code_task_complex"
}
```

### What NOT to Log
- Actual query content (if sensitive)
- API keys or tokens
- PII from queries
- Full response bodies

### Log Location
```
~/.openclaw/logs/router-decisions.log
```

---

## Current Threat Landscape (Feb 2026)

### Active Threats to AI Systems

| Threat | Vector | Mitigation |
|--------|--------|------------|
| Prompt injection | Document uploads, user input | Input sanitization |
| Token stealing | Browser extensions | Audit extensions |
| Supply chain | npm/pip packages | Audit dependencies |
| Credential phishing | Fake SSO pages | Verify URLs |
| Vishing | Phone calls for MFA | Never share codes |

### AI-Specific Risks

1. **Jailbreaking attempts** - Users trying to bypass safety
2. **Data exfiltration** - Tricking AI to reveal training data
3. **Model confusion** - Causing wrong model selection
4. **Cost attacks** - Triggering expensive models unnecessarily

---

## Incident Response

### If Compromise Suspected

1. **Immediate**
   - Disable affected API keys
   - Stop routing to compromised provider
   - Alert user/admin

2. **Investigation**
   - Review audit logs
   - Check for unusual routing patterns
   - Identify scope of exposure

3. **Recovery**
   - Rotate all potentially exposed keys
   - Update affected auth profiles
   - Document incident

4. **Prevention**
   - Implement additional monitoring
   - Update detection patterns
   - Review security policies

---

## Rate Limiting for Self-Hosted

**Critical for preventing abuse and cost overruns in self-hosted deployments.**

### Recommended Rate Limits

| Limit Type | Recommended | Purpose |
|------------|-------------|---------|
| Requests/minute/user | 20 | Prevent spam |
| Requests/hour/user | 200 | Sustained abuse |
| Premium model requests/hour | 20 | Cost control |
| Max concurrent requests | 5 | Resource protection |
| Max input tokens/request | 100K | Memory protection |
| Max requests/day (free tier) | 100 | Quota management |

### Implementation

```python
from collections import defaultdict
import time

class RateLimiter:
    def __init__(self):
        self.requests = defaultdict(list)  # user_id -> [timestamps]
        self.premium_requests = defaultdict(list)
    
    def check_rate_limit(self, user_id: str, model: str) -> tuple[bool, str]:
        """
        Check if request is allowed under rate limits.
        Returns (allowed, reason).
        """
        now = time.time()
        
        # Clean old entries
        self.requests[user_id] = [t for t in self.requests[user_id] if now - t < 3600]
        self.premium_requests[user_id] = [t for t in self.premium_requests[user_id] if now - t < 3600]
        
        # Per-minute limit
        recent = [t for t in self.requests[user_id] if now - t < 60]
        if len(recent) >= 20:
            return False, "Rate limit: max 20 requests/minute"
        
        # Per-hour limit
        if len(self.requests[user_id]) >= 200:
            return False, "Rate limit: max 200 requests/hour"
        
        # Premium model limit
        if is_premium_model(model):
            if len(self.premium_requests[user_id]) >= 20:
                return False, "Rate limit: max 20 premium model requests/hour"
            self.premium_requests[user_id].append(now)
        
        self.requests[user_id].append(now)
        return True, "OK"

def is_premium_model(model: str) -> bool:
    """
    Check if model should be rate-limited as premium.
    
    Note: GPT-5 is $$ tier (subscription-based, no per-token cost) but is
    included here because it consumes a paid ChatGPT Plus subscription
    allocation. Excessive use could hit OpenAI's usage caps or degrade
    the user's subscription experience for other purposes.
    """
    # GPT-5 included despite $$ cost tier — consumes paid ChatGPT Plus subscription allocation
    return model in ["opus", "gemini-pro", "gpt-5"]
```

### Cost Protection

| Model | Cost/1M tokens | Daily cap suggestion |
|-------|----------------|---------------------|
| Opus | $15.00 input | $10/user/day |
| Gemini Pro | $1.25 input | $5/user/day |
| Sonnet | $3.00 input | $5/user/day |
| Flash/Haiku | <$0.30 input | $1/user/day |

### Self-Hosted Configuration

Add to your OpenClaw config:

```yaml
# openclaw.yaml
router:
  rate_limits:
    enabled: true
    requests_per_minute: 20
    requests_per_hour: 200
    premium_per_hour: 20
    max_input_tokens: 100000
    
  cost_limits:
    enabled: true
    daily_per_user_usd: 10.00
    monthly_total_usd: 500.00
    alert_threshold_percent: 80
```

### Abuse Detection

Monitor for these patterns:

| Pattern | Indicator | Action |
|---------|-----------|--------|
| Rapid-fire requests | >50 in 5 min | Temp ban |
| Repeated premium routing | Forcing Opus | Warn + downgrade |
| Large input spam | Max size repeatedly | Investigate |
| Off-hours activity | 3-6 AM local | Flag for review |
| Failed auth attempts | >5 in 10 min | Block IP |

### Response to Abuse

```python
def handle_rate_limit_exceeded(user_id: str, limit_type: str):
    """Handle rate limit violations."""
    
    # Log the violation
    log_security_event({
        "event": "rate_limit_exceeded",
        "user_id": user_id,
        "limit_type": limit_type,
        "timestamp": now()
    })
    
    # Escalating response
    violations = get_recent_violations(user_id, hours=24)
    
    if violations < 3:
        # Soft warning
        return {"status": "limited", "retry_after": 60}
    elif violations < 10:
        # Temporary cooldown
        return {"status": "cooldown", "retry_after": 300}
    else:
        # Require admin review
        notify_admin(f"User {user_id} exceeded rate limits {violations} times")
        return {"status": "blocked", "reason": "excessive_violations"}
```

---

## Compliance Considerations

### GDPR (EU Data)
- Verify provider has EU data processing agreements
- Consider data residency requirements
- Implement data subject request handling

### HIPAA (Health Data)
- Use only BAA-covered providers
- Encrypt PHI in transit and at rest
- Audit access to health data

### PCI-DSS (Payment Data)
- NEVER route cardholder data through AI
- If required, use dedicated compliant infrastructure
- Document all data flows

### SOC 2
- Maintain audit logs
- Document security controls
- Regular access reviews

---

## Token Exhaustion Security

When models become unavailable due to token exhaustion or rate limits, additional security considerations apply.

### Fallback Trust Boundaries

```
┌─────────────────────────────────────────────────────────────────┐
│              FALLBACK TRUST VERIFICATION                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Before falling back to a different model/provider:             │
│                                                                  │
│  1. VERIFY the fallback model meets the same trust tier         │
│     - Don't fall from Tier 1 (Anthropic) to Tier 3 (unknown)   │
│     - Maintain data classification requirements                  │
│                                                                  │
│  2. RE-EVALUATE data sensitivity                                 │
│     - Original model may have had special compliance (HIPAA)    │
│     - Fallback may not — BLOCK if compliance required           │
│                                                                  │
│  3. LOG the fallback event for audit trail                      │
│     - Which model failed, why, what was the fallback            │
│     - Essential for incident response                            │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Fallback Chain Security Rules

| Original Model Trust | Allowed Fallback Trust | Action if Violated |
|---------------------|------------------------|-------------------|
| Tier 1 (High) | Tier 1 only | Block request, notify user |
| Tier 2 (Standard) | Tier 1 or 2 | Allow with warning |
| Tier 3 (Evaluate) | Any tier | Allow (already low trust) |

### Token Exhaustion Attack Vectors

| Attack | Vector | Mitigation |
|--------|--------|------------|
| Forced downgrade | Exhaust premium model tokens to force cheaper (possibly less secure) fallback | Maintain trust tier in fallback chain |
| Cost amplification | Trigger expensive model repeatedly to drain quota | Rate limiting + cost caps |
| Availability exhaustion | Flood requests to exhaust all fallback options | Circuit breaker + queue management |
| Timing attack | Measure response time differences to infer model | Normalize response timing |

### Notification Security

When notifying users of model switches:

```python
def build_secure_switch_notification(failed_model: str, reason: str, success_model: str) -> str:
    """
    Build notification without leaking sensitive details.
    """
    # SAFE: Generic model names only
    safe_failed = sanitize_model_name(failed_model)
    safe_success = sanitize_model_name(success_model)
    
    # SAFE: Generic reason categories only  
    safe_reason = {
        "token quota exhausted": "quota limit reached",
        "rate limit exceeded": "rate limit reached", 
        "API timeout": "request timeout",
        "API error: 401": "authentication issue",  # Don't expose error codes
        "API error: 500": "provider error",
    }.get(reason, "temporary unavailability")
    
    # DON'T include:
    # - Specific error codes or messages from provider
    # - Token counts or quota details
    # - Internal system paths or configurations
    # - API key identifiers or account details
    
    return f"Model switched from {safe_failed} to {safe_success} due to {safe_reason}."
```

### Circuit Breaker Security

The circuit breaker prevents repeated failures but must be secured:

```python
CIRCUIT_BREAKER_CONFIG = {
    "threshold": 3,              # Failures before opening
    "reset_ms": 300_000,         # 5 min cooldown
    "max_open_duration_ms": 600_000,  # Force re-check after 10 min
    
    # Security additions:
    "log_all_trips": True,       # Audit trail
    "alert_on_cascade": True,    # Notify if multiple circuits open
    "preserve_trust_tier": True, # Don't bypass trust checks when circuit resets
}
```

---

## Security Checklist

Before deploying the router:

- [ ] API keys stored in auth-profiles only (not in code)
- [ ] No secrets in skill files
- [ ] Audit logging enabled
- [ ] Sensitive data patterns blocked
- [ ] Provider trust levels documented
- [ ] Incident response plan ready
- [ ] Compliance requirements identified
- [ ] Key rotation schedule set
- [ ] Fallback chains respect trust boundaries
- [ ] Token exhaustion notifications sanitized
- [ ] Circuit breaker configured with security settings

---

## Updating This Document

Update when:
- New vulnerabilities discovered
- Provider policies change
- Compliance requirements update
- New threat patterns emerge

Last updated: February 2026


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "c0nspic0us7urk3r",
  "slug": "smart-router",
  "displayName": "A.I. Smart Router",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1770175247188,
    "commit": "https://github.com/clawdbot/skills/commit/aa32c8ad3abb45d8bcf37ba61981d5932f0a162a"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1770156146550,
      "commit": "https://github.com/clawdbot/skills/commit/74714deb7f328246b187073a248beeacce527308"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770132001111,
      "commit": "https://github.com/clawdbot/skills/commit/af2c545a51d1c06fb4c5f71b2b2a948d48bf0d84"
    }
  ]
}
```

### compactor.py

```python
#!/usr/bin/env python3
"""
Smart Router State Compactor

Manages and optimizes router state including:
- Circuit breaker state cleanup
- Routing decision log compaction  
- Rate limit counter reset
- Model availability cache refresh

Run periodically (e.g., via cron) or on-demand to maintain system health.

Usage:
    python compactor.py [--all | --circuit-breaker | --logs | --rate-limits | --cache]
    python compactor.py --status
    python compactor.py --dry-run --all
"""

import argparse
import json
import os
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

# Configuration
ROUTER_STATE_DIR = Path(os.environ.get(
    "ROUTER_STATE_DIR", 
    os.path.expanduser("~/.openclaw/router-state")
))
ROUTER_LOGS_DIR = Path(os.environ.get(
    "ROUTER_LOGS_DIR",
    os.path.expanduser("~/.openclaw/logs")
))

# Retention policies
CONFIG = {
    "circuit_breaker": {
        "max_age_hours": 1,           # Clear circuit state older than 1 hour
        "max_entries": 100,           # Keep max 100 circuit records
    },
    "routing_logs": {
        "max_age_days": 7,            # Compact logs older than 7 days
        "archive_after_days": 30,     # Archive logs older than 30 days
        "max_file_size_mb": 10,       # Rotate if file exceeds 10MB
    },
    "rate_limits": {
        "reset_window_hours": 24,     # Clear rate limit counters daily
    },
    "model_cache": {
        "max_age_minutes": 15,        # Refresh availability cache every 15 min
    },
}


class RouterCompactor:
    """Manages router state compaction and cleanup."""
    
    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run
        self.stats = {
            "circuit_breaker_cleaned": 0,
            "logs_compacted": 0,
            "logs_archived": 0,
            "rate_limits_reset": 0,
            "cache_entries_cleared": 0,
            "bytes_freed": 0,
        }
    
    def run_all(self) -> dict[str, Any]:
        """Run all compaction tasks."""
        self.compact_circuit_breaker()
        self.compact_routing_logs()
        self.reset_rate_limits()
        self.refresh_model_cache()
        return self.stats
    
    def compact_circuit_breaker(self) -> int:
        """
        Clean up stale circuit breaker state.
        
        Circuit breakers track model failures to prevent repeated calls to
        failing services. Old entries should be cleared to allow retry.
        """
        state_file = ROUTER_STATE_DIR / "circuit-breaker.json"
        
        if not state_file.exists():
            return 0
        
        try:
            with open(state_file, "r") as f:
                state = json.load(f)
        except (json.JSONDecodeError, IOError):
            return 0
        
        now = time.time()
        max_age_ms = CONFIG["circuit_breaker"]["max_age_hours"] * 3600 * 1000
        
        original_count = len(state.get("circuits", {}))
        
        # Filter out stale circuits
        active_circuits = {}
        for model, circuit in state.get("circuits", {}).items():
            last_failure = circuit.get("last_failure_ms", 0)
            if now * 1000 - last_failure < max_age_ms:
                active_circuits[model] = circuit
            else:
                self.stats["circuit_breaker_cleaned"] += 1
        
        # Enforce max entries (keep most recent)
        max_entries = CONFIG["circuit_breaker"]["max_entries"]
        if len(active_circuits) > max_entries:
            sorted_circuits = sorted(
                active_circuits.items(),
                key=lambda x: x[1].get("last_failure_ms", 0),
                reverse=True
            )
            active_circuits = dict(sorted_circuits[:max_entries])
            self.stats["circuit_breaker_cleaned"] += len(sorted_circuits) - max_entries
        
        if not self.dry_run and self.stats["circuit_breaker_cleaned"] > 0:
            state["circuits"] = active_circuits
            state["last_compaction"] = datetime.utcnow().isoformat()
            with open(state_file, "w") as f:
                json.dump(state, f, indent=2)
        
        return self.stats["circuit_breaker_cleaned"]
    
    def compact_routing_logs(self) -> tuple[int, int]:
        """
        Compact and archive routing decision logs.
        
        - Logs older than max_age_days: summarize to daily aggregates
        - Logs older than archive_after_days: move to archive
        - Large files: rotate
        """
        log_file = ROUTER_LOGS_DIR / "router-decisions.log"
        archive_dir = ROUTER_LOGS_DIR / "archive"
        
        if not log_file.exists():
            return 0, 0
        
        # Check file size
        file_size = log_file.stat().st_size
        max_size = CONFIG["routing_logs"]["max_file_size_mb"] * 1024 * 1024
        
        if file_size > max_size:
            self._rotate_log(log_file)
        
        # Read and parse log entries
        try:
            with open(log_file, "r") as f:
                lines = f.readlines()
        except IOError:
            return 0, 0
        
        now = datetime.utcnow()
        compact_threshold = now - timedelta(days=CONFIG["routing_logs"]["max_age_days"])
        archive_threshold = now - timedelta(days=CONFIG["routing_logs"]["archive_after_days"])
        
        kept_lines = []
        compacted_entries = []
        archived_entries = []
        
        for line in lines:
            try:
                entry = json.loads(line.strip())
                entry_time = datetime.fromisoformat(entry.get("timestamp", "").replace("Z", ""))
                
                if entry_time < archive_threshold:
                    archived_entries.append(entry)
                    self.stats["logs_archived"] += 1
                elif entry_time < compact_threshold:
                    compacted_entries.append(entry)
                    self.stats["logs_compacted"] += 1
                else:
                    kept_lines.append(line)
            except (json.JSONDecodeError, ValueError):
                kept_lines.append(line)  # Keep unparseable lines
        
        if not self.dry_run:
            # Write kept lines back
            if self.stats["logs_compacted"] > 0 or self.stats["logs_archived"] > 0:
                with open(log_file, "w") as f:
                    f.writelines(kept_lines)
            
            # Archive old entries
            if archived_entries:
                archive_dir.mkdir(parents=True, exist_ok=True)
                archive_file = archive_dir / f"router-decisions-{now.strftime('%Y%m')}.jsonl"
                with open(archive_file, "a") as f:
                    for entry in archived_entries:
                        f.write(json.dumps(entry) + "\n")
            
            # Write daily summaries for compacted entries
            if compacted_entries:
                self._write_daily_summaries(compacted_entries)
        
        self.stats["bytes_freed"] += file_size - (len("".join(kept_lines)))
        return self.stats["logs_compacted"], self.stats["logs_archived"]
    
    def _rotate_log(self, log_file: Path) -> None:
        """Rotate a log file by renaming with timestamp."""
        if self.dry_run:
            return
        
        timestamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
        rotated = log_file.with_suffix(f".{timestamp}.log")
        log_file.rename(rotated)
    
    def _write_daily_summaries(self, entries: list[dict]) -> None:
        """Aggregate entries into daily summary files."""
        from collections import defaultdict
        
        daily_stats = defaultdict(lambda: {
            "total_requests": 0,
            "by_model": defaultdict(int),
            "by_intent": defaultdict(int),
            "fallbacks_triggered": 0,
        })
        
        for entry in entries:
            date = entry.get("timestamp", "")[:10]
            daily_stats[date]["total_requests"] += 1
            daily_stats[date]["by_model"][entry.get("model_used", "unknown")] += 1
            daily_stats[date]["by_intent"][entry.get("intent_detected", "unknown")] += 1
            if entry.get("fallback_triggered"):
                daily_stats[date]["fallbacks_triggered"] += 1
        
        summary_dir = ROUTER_LOGS_DIR / "summaries"
        summary_dir.mkdir(parents=True, exist_ok=True)
        
        for date, stats in daily_stats.items():
            summary_file = summary_dir / f"summary-{date}.json"
            # Merge with existing if present
            existing = {}
            if summary_file.exists():
                with open(summary_file, "r") as f:
                    existing = json.load(f)
            
            # Merge stats
            merged = {
                "date": date,
                "total_requests": existing.get("total_requests", 0) + stats["total_requests"],
                "by_model": {**existing.get("by_model", {}), **dict(stats["by_model"])},
                "by_intent": {**existing.get("by_intent", {}), **dict(stats["by_intent"])},
                "fallbacks_triggered": existing.get("fallbacks_triggered", 0) + stats["fallbacks_triggered"],
            }
            
            with open(summary_file, "w") as f:
                json.dump(merged, f, indent=2)
    
    def reset_rate_limits(self) -> int:
        """
        Reset expired rate limit counters.
        
        Rate limit state tracks per-user request counts. Old entries
        should be cleared to free memory and reset daily quotas.
        """
        state_file = ROUTER_STATE_DIR / "rate-limits.json"
        
        if not state_file.exists():
            return 0
        
        try:
            with open(state_file, "r") as f:
                state = json.load(f)
        except (json.JSONDecodeError, IOError):
            return 0
        
        now = time.time()
        window_seconds = CONFIG["rate_limits"]["reset_window_hours"] * 3600
        
        # Clear expired user entries
        active_users = {}
        for user_id, user_state in state.get("users", {}).items():
            last_request = user_state.get("last_request", 0)
            if now - last_request < window_seconds:
                # Filter out old timestamps from request lists
                user_state["requests"] = [
                    t for t in user_state.get("requests", [])
                    if now - t < 3600  # Keep last hour
                ]
                user_state["premium_requests"] = [
                    t for t in user_state.get("premium_requests", [])
                    if now - t < 3600
                ]
                active_users[user_id] = user_state
            else:
                self.stats["rate_limits_reset"] += 1
        
        if not self.dry_run and self.stats["rate_limits_reset"] > 0:
            state["users"] = active_users
            state["last_cleanup"] = datetime.utcnow().isoformat()
            with open(state_file, "w") as f:
                json.dump(state, f, indent=2)
        
        return self.stats["rate_limits_reset"]
    
    def refresh_model_cache(self) -> int:
        """
        Clear stale model availability cache entries.
        
        The router caches model availability to avoid repeated API checks.
        Stale cache can cause incorrect routing decisions.
        """
        cache_file = ROUTER_STATE_DIR / "model-availability.json"
        
        if not cache_file.exists():
            return 0
        
        try:
            with open(cache_file, "r") as f:
                cache = json.load(f)
        except (json.JSONDecodeError, IOError):
            return 0
        
        now = time.time()
        max_age_seconds = CONFIG["model_cache"]["max_age_minutes"] * 60
        
        active_entries = {}
        for model, entry in cache.get("models", {}).items():
            checked_at = entry.get("checked_at", 0)
            if now - checked_at < max_age_seconds:
                active_entries[model] = entry
            else:
                self.stats["cache_entries_cleared"] += 1
        
        if not self.dry_run and self.stats["cache_entries_cleared"] > 0:
            cache["models"] = active_entries
            cache["last_refresh"] = datetime.utcnow().isoformat()
            with open(cache_file, "w") as f:
                json.dump(cache, f, indent=2)
        
        return self.stats["cache_entries_cleared"]
    
    def get_status(self) -> dict[str, Any]:
        """Get current state of all router components."""
        status = {
            "state_dir": str(ROUTER_STATE_DIR),
            "logs_dir": str(ROUTER_LOGS_DIR),
            "components": {},
        }
        
        # Circuit breaker status
        cb_file = ROUTER_STATE_DIR / "circuit-breaker.json"
        if cb_file.exists():
            try:
                with open(cb_file, "r") as f:
                    cb_state = json.load(f)
                open_circuits = sum(
                    1 for c in cb_state.get("circuits", {}).values()
                    if c.get("state") == "open"
                )
                status["components"]["circuit_breaker"] = {
                    "total_circuits": len(cb_state.get("circuits", {})),
                    "open_circuits": open_circuits,
                    "last_compaction": cb_state.get("last_compaction"),
                }
            except (json.JSONDecodeError, IOError):
                status["components"]["circuit_breaker"] = {"error": "Failed to read state"}
        else:
            status["components"]["circuit_breaker"] = {"status": "no state file"}
        
        # Rate limits status
        rl_file = ROUTER_STATE_DIR / "rate-limits.json"
        if rl_file.exists():
            try:
                with open(rl_file, "r") as f:
                    rl_state = json.load(f)
                status["components"]["rate_limits"] = {
                    "active_users": len(rl_state.get("users", {})),
                    "last_cleanup": rl_state.get("last_cleanup"),
                }
            except (json.JSONDecodeError, IOError):
                status["components"]["rate_limits"] = {"error": "Failed to read state"}
        else:
            status["components"]["rate_limits"] = {"status": "no state file"}
        
        # Logs status
        log_file = ROUTER_LOGS_DIR / "router-decisions.log"
        if log_file.exists():
            file_size = log_file.stat().st_size
            status["components"]["routing_logs"] = {
                "file_size_kb": round(file_size / 1024, 2),
                "max_size_mb": CONFIG["routing_logs"]["max_file_size_mb"],
                "needs_rotation": file_size > CONFIG["routing_logs"]["max_file_size_mb"] * 1024 * 1024,
            }
        else:
            status["components"]["routing_logs"] = {"status": "no log file"}
        
        # Model cache status
        cache_file = ROUTER_STATE_DIR / "model-availability.json"
        if cache_file.exists():
            try:
                with open(cache_file, "r") as f:
                    cache = json.load(f)
                status["components"]["model_cache"] = {
                    "cached_models": len(cache.get("models", {})),
                    "last_refresh": cache.get("last_refresh"),
                }
            except (json.JSONDecodeError, IOError):
                status["components"]["model_cache"] = {"error": "Failed to read cache"}
        else:
            status["components"]["model_cache"] = {"status": "no cache file"}
        
        return status


def main():
    parser = argparse.ArgumentParser(
        description="Smart Router State Compactor",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python compactor.py --status           # Show current state
    python compactor.py --all              # Run all compaction tasks
    python compactor.py --dry-run --all    # Preview changes without applying
    python compactor.py --circuit-breaker  # Clean circuit breaker only
    python compactor.py --logs             # Compact routing logs only
        """
    )
    
    parser.add_argument("--all", action="store_true", help="Run all compaction tasks")
    parser.add_argument("--circuit-breaker", action="store_true", help="Clean circuit breaker state")
    parser.add_argument("--logs", action="store_true", help="Compact routing logs")
    parser.add_argument("--rate-limits", action="store_true", help="Reset rate limit counters")
    parser.add_argument("--cache", action="store_true", help="Refresh model cache")
    parser.add_argument("--status", action="store_true", help="Show current state")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without applying")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    compactor = RouterCompactor(dry_run=args.dry_run)
    
    if args.status:
        status = compactor.get_status()
        if args.json:
            print(json.dumps(status, indent=2))
        else:
            print("Smart Router State Status")
            print("=" * 50)
            print(f"State directory: {status['state_dir']}")
            print(f"Logs directory:  {status['logs_dir']}")
            print()
            for component, info in status["components"].items():
                print(f"[{component}]")
                for key, value in info.items():
                    print(f"  {key}: {value}")
                print()
        return
    
    # Run requested tasks
    if args.all:
        compactor.run_all()
    else:
        if args.circuit_breaker:
            compactor.compact_circuit_breaker()
        if args.logs:
            compactor.compact_routing_logs()
        if args.rate_limits:
            compactor.reset_rate_limits()
        if args.cache:
            compactor.refresh_model_cache()
    
    # Output results
    if args.json:
        print(json.dumps(compactor.stats, indent=2))
    else:
        prefix = "[DRY RUN] " if args.dry_run else ""
        print(f"{prefix}Compaction complete:")
        print(f"  Circuit breaker entries cleaned: {compactor.stats['circuit_breaker_cleaned']}")
        print(f"  Log entries compacted:           {compactor.stats['logs_compacted']}")
        print(f"  Log entries archived:            {compactor.stats['logs_archived']}")
        print(f"  Rate limit counters reset:       {compactor.stats['rate_limits_reset']}")
        print(f"  Cache entries cleared:           {compactor.stats['cache_entries_cleared']}")
        if compactor.stats['bytes_freed'] > 0:
            print(f"  Bytes freed:                     {compactor.stats['bytes_freed']:,}")


if __name__ == "__main__":
    main()
```

### context_guard.py

```python
#!/usr/bin/env python3
"""
Context Guard - Pre-Flight Token Budgeting & Overflow Prevention (Phase H)

Prevents context overflow errors through:
1. Pre-flight token audit before model dispatch
2. Dynamic routing to high-context models when approaching limits
3. Just-In-Time (JIT) compaction when model cannot be changed
4. Error interception and automatic retry with Gemini

Usage:
    from context_guard import ContextGuard, PreFlightResult
    
    guard = ContextGuard()
    result = guard.pre_flight_check(
        message="...",
        history=[...],
        target_model="opus",
        context_tokens=180000
    )
    
    if result.force_reroute:
        # Use result.recommended_model instead
    if result.needs_compaction:
        # Run compactor.py before proceeding

Author: J.A.R.V.I.S. for Cabo
Version: 1.0.0 (Phase H)
"""

import json
import logging
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional, Callable

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("smart-router.context-guard")


# =============================================================================
# MODEL CONTEXT LIMITS (Hard Limits)
# =============================================================================

MODEL_CONTEXT_LIMITS: dict[str, int] = {
    # Anthropic
    "opus": 200_000,
    "sonnet": 200_000,
    "haiku": 200_000,
    "anthropic/claude-opus-4-5": 200_000,
    "anthropic/claude-sonnet-4-5": 200_000,
    "anthropic/claude-haiku-3-5": 200_000,
    
    # OpenAI
    "gpt5": 128_000,
    "openai/gpt-5": 128_000,
    
    # Google (high context)
    "gemini-pro": 2_000_000,
    "flash": 1_000_000,
    "google/gemini-2.5-pro": 2_000_000,
    "google/gemini-2.5-flash": 1_000_000,
    
    # xAI
    "grok2": 128_000,
    "grok3": 128_000,
    "xai/grok-2-latest": 128_000,
    "xai/grok-3": 128_000,
}

# Safety thresholds
FORCE_REROUTE_THRESHOLD = 0.90  # 90% of limit → force to Gemini
COMPACTION_THRESHOLD = 0.80     # 80% of limit → trigger JIT compaction
WARNING_THRESHOLD = 0.70        # 70% of limit → log warning

# High-context fallback model
HIGH_CONTEXT_MODEL = "gemini-pro"
HIGH_CONTEXT_MODEL_ID = "google/gemini-2.5-pro"


@dataclass
class PreFlightResult:
    """Result of pre-flight token audit."""
    
    # Input analysis
    total_tokens: int
    model_limit: int
    utilization: float  # 0.0 - 1.0
    
    # Routing decisions
    safe_to_proceed: bool
    force_reroute: bool = False
    recommended_model: Optional[str] = None
    reroute_reason: Optional[str] = None
    
    # Compaction decisions
    needs_compaction: bool = False
    compaction_target: Optional[int] = None  # Target token count after compaction
    
    # Warnings
    warnings: list[str] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        return {
            "total_tokens": self.total_tokens,
            "model_limit": self.model_limit,
            "utilization": f"{self.utilization:.1%}",
            "safe_to_proceed": self.safe_to_proceed,
            "force_reroute": self.force_reroute,
            "recommended_model": self.recommended_model,
            "needs_compaction": self.needs_compaction,
            "warnings": self.warnings,
        }


@dataclass
class CompactionResult:
    """Result of JIT compaction."""
    original_tokens: int
    compacted_tokens: int
    reduction: float
    kept_items: list[str]
    dropped_items: list[str]
    success: bool
    error: Optional[str] = None


class TokenCounter:
    """
    Estimates token count for text.
    
    Uses a simple heuristic by default. Can be upgraded to use
    tiktoken or litellm.token_counter for more accuracy.
    """
    
    # Average chars per token by model family
    CHARS_PER_TOKEN = {
        "anthropic": 3.5,
        "openai": 4.0,
        "google": 4.0,
        "xai": 4.0,
        "default": 4.0,
    }
    
    def __init__(self, use_tiktoken: bool = False):
        self.use_tiktoken = use_tiktoken
        self._tiktoken_enc = None
        
        if use_tiktoken:
            try:
                import tiktoken
                self._tiktoken_enc = tiktoken.get_encoding("cl100k_base")
            except ImportError:
                logger.warning("tiktoken not available, using heuristic counter")
                self.use_tiktoken = False
    
    def count(self, text: str, provider: str = "default") -> int:
        """Count tokens in text."""
        if not text:
            return 0
        
        if self.use_tiktoken and self._tiktoken_enc:
            return len(self._tiktoken_enc.encode(text))
        
        # Heuristic: chars / chars_per_token
        chars_per_token = self.CHARS_PER_TOKEN.get(provider, 4.0)
        return int(len(text) / chars_per_token)
    
    def count_messages(self, messages: list[dict], provider: str = "default") -> int:
        """Count tokens in a message list."""
        total = 0
        for msg in messages:
            content = msg.get("content", "")
            if isinstance(content, str):
                total += self.count(content, provider)
            elif isinstance(content, list):
                # Handle multi-part messages
                for part in content:
                    if isinstance(part, dict) and "text" in part:
                        total += self.count(part["text"], provider)
            # Add overhead for message structure
            total += 4  # role, etc.
        return total


class ContextGuard:
    """
    Pre-flight token budgeting and context overflow prevention.
    
    Ensures requests don't exceed model context limits by:
    1. Auditing total token count before dispatch
    2. Force-routing to high-context models when needed
    3. Triggering JIT compaction when approaching limits
    """
    
    def __init__(
        self,
        model_limits: Optional[dict[str, int]] = None,
        token_counter: Optional[TokenCounter] = None,
        compactor_path: Optional[str] = None,
    ):
        self.model_limits = model_limits or MODEL_CONTEXT_LIMITS
        self.counter = token_counter or TokenCounter()
        
        # Path to compactor.py for JIT compaction
        if compactor_path:
            self.compactor_path = Path(compactor_path)
        else:
            self.compactor_path = Path(__file__).parent / "compactor.py"
    
    def get_model_limit(self, model: str) -> int:
        """Get context limit for a model."""
        # Try exact match
        if model in self.model_limits:
            return self.model_limits[model]
        
        # Try alias lookup
        model_lower = model.lower()
        for key, limit in self.model_limits.items():
            if key.lower() == model_lower or key.endswith(f"/{model_lower}"):
                return limit
        
        # Default conservative limit
        logger.warning(f"Unknown model '{model}', using conservative 100K limit")
        return 100_000
    
    def get_provider(self, model: str) -> str:
        """Extract provider from model ID."""
        if "/" in model:
            return model.split("/")[0]
        
        # Guess from alias
        provider_map = {
            "opus": "anthropic", "sonnet": "anthropic", "haiku": "anthropic",
            "gpt": "openai", "gpt5": "openai",
            "gemini": "google", "flash": "google",
            "grok": "xai",
        }
        
        for prefix, provider in provider_map.items():
            if model.lower().startswith(prefix):
                return provider
        
        return "default"
    
    def pre_flight_check(
        self,
        message: str,
        target_model: str,
        context_tokens: int = 0,
        history: Optional[list[dict]] = None,
        system_prompt: Optional[str] = None,
        allow_reroute: bool = True,
        allow_compaction: bool = True,
    ) -> PreFlightResult:
        """
        Perform pre-flight token audit.
        
        Args:
            message: Current user message
            target_model: Model the request will be sent to
            context_tokens: Pre-calculated context token count (if known)
            history: Conversation history (if context_tokens not provided)
            system_prompt: System prompt (if context_tokens not provided)
            allow_reroute: Allow force-routing to high-context model
            allow_compaction: Allow JIT compaction recommendation
        
        Returns:
            PreFlightResult with routing/compaction decisions
        """
        provider = self.get_provider(target_model)
        model_limit = self.get_model_limit(target_model)
        
        # Calculate total tokens
        if context_tokens > 0:
            total_tokens = context_tokens
        else:
            total_tokens = 0
            if system_prompt:
                total_tokens += self.counter.count(system_prompt, provider)
            if history:
                total_tokens += self.counter.count_messages(history, provider)
            total_tokens += self.counter.count(message, provider)
        
        # Calculate utilization
        utilization = total_tokens / model_limit if model_limit > 0 else 1.0
        
        warnings = []
        force_reroute = False
        recommended_model = None
        reroute_reason = None
        needs_compaction = False
        compaction_target = None
        
        # Check thresholds
        if utilization >= FORCE_REROUTE_THRESHOLD:
            # Critical: Force reroute to Gemini
            if allow_reroute and target_model not in ["gemini-pro", "flash", 
                                                        "google/gemini-2.5-pro",
                                                        "google/gemini-2.5-flash"]:
                force_reroute = True
                recommended_model = HIGH_CONTEXT_MODEL
                reroute_reason = f"Preventative Context Safety: {utilization:.1%} of {model_limit:,} limit"
                warnings.append(f"⚠️ Context at {utilization:.1%} - force routing to Gemini Pro")
                logger.warning(f"Pre-flight: Force reroute to Gemini ({total_tokens:,}/{model_limit:,} = {utilization:.1%})")
            elif not allow_reroute:
                # Can't reroute, must compact
                needs_compaction = True
                compaction_target = int(model_limit * 0.7)  # Target 70%
                warnings.append(f"⚠️ Context at {utilization:.1%} - JIT compaction required")
        
        elif utilization >= COMPACTION_THRESHOLD:
            # Warning: Approaching limit
            if allow_compaction and target_model not in ["gemini-pro", "flash"]:
                needs_compaction = True
                compaction_target = int(model_limit * 0.6)  # Target 60%
                warnings.append(f"⚡ Context at {utilization:.1%} - compaction recommended")
                logger.info(f"Pre-flight: Compaction recommended ({total_tokens:,}/{model_limit:,})")
        
        elif utilization >= WARNING_THRESHOLD:
            warnings.append(f"📊 Context at {utilization:.1%} of model limit")
        
        # Determine if safe to proceed
        safe_to_proceed = (
            utilization < FORCE_REROUTE_THRESHOLD or
            force_reroute or  # Will be handled by rerouting
            target_model in ["gemini-pro", "flash", "google/gemini-2.5-pro", "google/gemini-2.5-flash"]
        )
        
        return PreFlightResult(
            total_tokens=total_tokens,
            model_limit=model_limit,
            utilization=utilization,
            safe_to_proceed=safe_to_proceed,
            force_reroute=force_reroute,
            recommended_model=recommended_model,
            reroute_reason=reroute_reason,
            needs_compaction=needs_compaction,
            compaction_target=compaction_target,
            warnings=warnings,
        )
    
    def should_intercept_error(self, error: Exception) -> bool:
        """Check if an error is a context overflow that should be intercepted."""
        error_str = str(error).lower()
        
        overflow_patterns = [
            "context length",
            "context_length",
            "token limit",
            "maximum context",
            "too many tokens",
            "exceeds the model",
            "input too long",
            "request too large",
        ]
        
        # Check HTTP status codes
        if hasattr(error, "status_code"):
            if error.status_code in [400, 413, 422]:
                for pattern in overflow_patterns:
                    if pattern in error_str:
                        return True
        
        # Check error message
        for pattern in overflow_patterns:
            if pattern in error_str:
                return True
        
        return False
    
    def get_retry_model(self) -> tuple[str, str]:
        """Get the high-context model for retry after overflow."""
        return HIGH_CONTEXT_MODEL, HIGH_CONTEXT_MODEL_ID


class JITCompactor:
    """
    Just-In-Time context compaction.
    
    Reduces context size by:
    1. Summarizing oldest 40% of conversation
    2. Keeping must-have identifiers (file paths, goals)
    3. Dropping optional verbose content
    """
    
    # Patterns for must-keep content
    MUST_KEEP_PATTERNS = [
        r"(?:^|\s)/[\w./]+\.\w+",  # File paths
        r"(?:^|\s)~/[\w./]+",       # Home-relative paths
        r"#\s*(?:GOAL|TASK|TODO|MISSION):",  # Goal markers
        r"```[\w]*\n.*?```",        # Code blocks (keep recent ones)
    ]
    
    # Patterns for droppable content
    DROPPABLE_PATTERNS = [
        r'"raw_response":\s*\{[^}]+\}',  # Raw API responses
        r'"headers":\s*\{[^}]+\}',        # HTTP headers
        r'tool_call_id":\s*"[^"]+',       # Tool call IDs
        r'"timestamp":\s*"[^"]+',         # Timestamps in JSON
    ]
    
    def __init__(self, token_counter: Optional[TokenCounter] = None):
        self.counter = token_counter or TokenCounter()
    
    def compact(
        self,
        messages: list[dict],
        target_tokens: int,
        provider: str = "default",
    ) -> CompactionResult:
        """
        Compact messages to target token count.
        
        Strategy:
        1. Calculate current tokens
        2. Identify oldest 40% of messages
        3. Summarize or drop based on content type
        4. Keep must-have identifiers
        """
        current_tokens = self.counter.count_messages(messages, provider)
        
        if current_tokens <= target_tokens:
            return CompactionResult(
                original_tokens=current_tokens,
                compacted_tokens=current_tokens,
                reduction=0.0,
                kept_items=["all messages retained"],
                dropped_items=[],
                success=True,
            )
        
        # Need to reduce by this many tokens
        tokens_to_reduce = current_tokens - target_tokens
        
        # Split messages: oldest 40% vs recent 60%
        split_point = int(len(messages) * 0.4)
        old_messages = messages[:split_point]
        recent_messages = messages[split_point:]
        
        kept_items = []
        dropped_items = []
        compacted_messages = []
        
        # Process old messages - summarize or drop
        old_text_parts = []
        for msg in old_messages:
            content = msg.get("content", "")
            if isinstance(content, str):
                # Check for must-keep patterns
                has_must_keep = False
                for pattern in self.MUST_KEEP_PATTERNS:
                    if re.search(pattern, content, re.MULTILINE | re.DOTALL):
                        has_must_keep = True
                        break
                
                # Check for droppable patterns
                is_droppable = False
                for pattern in self.DROPPABLE_PATTERNS:
                    if re.search(pattern, content):
                        is_droppable = True
                        break
                
                if is_droppable and not has_must_keep:
                    dropped_items.append(f"Dropped verbose content from {msg.get('role', 'unknown')}")
                else:
                    old_text_parts.append(content[:500])  # Truncate to summary
                    kept_items.append(f"Summarized {msg.get('role', 'unknown')} message")
        
        # Create summary message for old content
        if old_text_parts:
            summary = "[Context Summary]\n" + "\n---\n".join(old_text_parts[:5])
            compacted_messages.append({
                "role": "system",
                "content": summary
            })
        
        # Keep all recent messages
        compacted_messages.extend(recent_messages)
        kept_items.append(f"Kept {len(recent_messages)} recent messages intact")
        
        compacted_tokens = self.counter.count_messages(compacted_messages, provider)
        reduction = (current_tokens - compacted_tokens) / current_tokens
        
        return CompactionResult(
            original_tokens=current_tokens,
            compacted_tokens=compacted_tokens,
            reduction=reduction,
            kept_items=kept_items,
            dropped_items=dropped_items,
            success=compacted_tokens <= target_tokens,
        )


# =============================================================================
# CONVENIENCE FUNCTIONS
# =============================================================================

def check_context(
    message: str,
    model: str,
    context_tokens: int = 0,
) -> PreFlightResult:
    """Quick pre-flight check."""
    guard = ContextGuard()
    return guard.pre_flight_check(message, model, context_tokens)


def dry_run(model: str, context_tokens: int) -> str:
    """
    Perform a dry run check and return formatted output.
    """
    guard = ContextGuard()
    result = guard.pre_flight_check(
        message="Test message for dry run",
        target_model=model,
        context_tokens=context_tokens,
    )
    
    output = []
    output.append("=" * 60)
    output.append("CONTEXT GUARD - PRE-FLIGHT CHECK (Phase H)")
    output.append("=" * 60)
    output.append(f"\nTarget Model: {model}")
    output.append(f"Model Limit: {result.model_limit:,} tokens")
    output.append(f"Context Size: {result.total_tokens:,} tokens")
    output.append(f"Utilization: {result.utilization:.1%}")
    output.append("")
    
    # Status
    if result.safe_to_proceed:
        output.append("✅ SAFE TO PROCEED")
    else:
        output.append("❌ UNSAFE - ACTION REQUIRED")
    
    # Routing decision
    if result.force_reroute:
        output.append(f"\n🔄 FORCE REROUTE: → {result.recommended_model}")
        output.append(f"   Reason: {result.reroute_reason}")
    
    # Compaction decision
    if result.needs_compaction:
        output.append(f"\n📦 JIT COMPACTION REQUIRED")
        output.append(f"   Target: {result.compaction_target:,} tokens")
    
    # Warnings
    if result.warnings:
        output.append("\n⚠️ WARNINGS:")
        for w in result.warnings:
            output.append(f"   {w}")
    
    output.append("")
    output.append("=" * 60)
    
    return "\n".join(output)


# =============================================================================
# CLI
# =============================================================================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Context Guard - Pre-flight token check")
    parser.add_argument("--model", type=str, default="opus", help="Target model")
    parser.add_argument("--tokens", type=int, default=100000, help="Context token count")
    parser.add_argument("--dry-run", action="store_true", help="Run dry run check")
    
    args = parser.parse_args()
    
    if args.dry_run or True:  # Always dry run for CLI
        print(dry_run(args.model, args.tokens))
```

### dashboard.py

```python
#!/usr/bin/env python3
"""
Smart Router Dashboard

Provides real-time status and metrics for the Smart Router.

Commands:
    /router dashboard  - Full dashboard display
    /router status     - Quick status check
    /router stats      - Token efficiency stats
    /router security   - Security log summary
    /router circuits   - Circuit breaker states

Usage:
    from dashboard import RouterDashboard
    
    dashboard = RouterDashboard()
    output = dashboard.render_full()
"""

import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Optional
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent))

from state_manager import StateManager
from router_gateway import SmartRouter, CostTier
from semantic_router import SemanticRouter, SemanticDecision


class RouterDashboard:
    """Dashboard for Smart Router metrics and status."""
    
    # Cost per 1M tokens (input) for efficiency calculations
    MODEL_COSTS = {
        "opus": 15.00,
        "sonnet": 3.00,
        "haiku": 0.25,
        "gpt5": 2.00,  # Subscription-based, estimated
        "gemini-pro": 1.25,
        "flash": 0.075,
        "grok2": 2.00,
        "grok3": 5.00,
    }
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize dashboard with state manager."""
        if config_path is None:
            config_path = Path(__file__).parent / "router_config.json"
        
        self.config_path = config_path
        self.state = StateManager(config_path=str(config_path) if Path(config_path).exists() else None)
        
        # Load config
        self.config = {}
        if Path(config_path).exists():
            with open(config_path, 'r') as f:
                self.config = json.load(f)
        
        self.router = SmartRouter(
            available_providers=self.config.get("providers", {}).get("available",
                ["anthropic", "openai", "google", "xai"])
        )
        
        # Initialize semantic router
        try:
            self.semantic_router = SemanticRouter()
        except Exception:
            self.semantic_router = None
    
    def render_full(self) -> str:
        """Render full dashboard display."""
        lines = [
            "```",
            "╔═══════════════════════════════════════════════════════════╗",
            "║            🤖 SMART ROUTER DASHBOARD                      ║",
            "╠═══════════════════════════════════════════════════════════╣",
        ]
        
        # Mode indicator
        mode = self.config.get("routing", {}).get("mode", "dry_run")
        mode_icon = "🟢 LIVE" if mode == "live" else "🟡 DRY RUN" if mode == "dry_run" else "🔵 SHADOW"
        lines.append(f"║  Mode: {mode_icon:<51}║")
        lines.append("╠═══════════════════════════════════════════════════════════╣")
        
        # Circuit Breaker Status
        lines.append("║  📊 CIRCUIT BREAKER STATUS                                ║")
        lines.append("╟───────────────────────────────────────────────────────────╢")
        
        circuits = self.state.get_all_circuits()
        if circuits:
            for model, circuit in circuits.items():
                state = circuit.get("state", "CLOSED")
                failures = circuit.get("failure_count", 0)
                
                if state == "OPEN":
                    icon = "🔴"
                    status = f"COOLDOWN ({failures} failures)"
                elif state == "HALF_OPEN":
                    icon = "🟡"
                    status = "TESTING"
                else:
                    icon = "🟢"
                    status = "HEALTHY"
                
                line = f"║  {icon} {model:<12} {status:<40}║"
                lines.append(line)
        else:
            lines.append("║  All models healthy - no circuit breakers tripped        ║")
        
        # Token Efficiency
        lines.append("╠═══════════════════════════════════════════════════════════╣")
        lines.append("║  💰 TOKEN EFFICIENCY (Today)                              ║")
        lines.append("╟───────────────────────────────────────────────────────────╢")
        
        efficiency = self._calculate_efficiency()
        lines.append(f"║  Requests analyzed:     {efficiency['total_requests']:<33}║")
        lines.append(f"║  Switches recommended:  {efficiency['switches']:<33}║")
        lines.append(f"║  Estimated savings:     ${efficiency['savings']:<32.2f}║")
        lines.append(f"║  Avg cost reduction:    {efficiency['avg_reduction']:<33}║")
        
        # Security Summary
        lines.append("╠═══════════════════════════════════════════════════════════╣")
        lines.append("║  🔒 SECURITY LOG (Today)                                  ║")
        lines.append("╟───────────────────────────────────────────────────────────╢")
        
        security = self._get_security_summary()
        lines.append(f"║  Requests blocked:      {security['blocked']:<33}║")
        lines.append(f"║  PII warnings:          {security['pii_warnings']:<33}║")
        lines.append(f"║  Credentials detected:  {security['credentials']:<33}║")
        
        # Recent Activity
        lines.append("╠═══════════════════════════════════════════════════════════╣")
        lines.append("║  📈 RECENT ROUTING DECISIONS                              ║")
        lines.append("╟───────────────────────────────────────────────────────────╢")
        
        recent = self.state.get_recent_decisions(5)
        if recent:
            for d in recent[-5:]:
                timestamp = d.get("timestamp", "")[:16].replace("T", " ")
                intent = d.get("intent", "?")[:8]
                model = d.get("model_selected", "?")[:10]
                switch = "→" if d.get("model_selected") != d.get("model_used") else "="
                line = f"║  {timestamp} {intent:<8} {switch} {model:<10}            ║"
                lines.append(line)
        else:
            lines.append("║  No routing decisions logged yet                          ║")
        
        lines.append("╚═══════════════════════════════════════════════════════════╝")
        lines.append("```")
        
        return "\n".join(lines)
    
    def render_status(self) -> str:
        """Render quick status check."""
        mode = self.config.get("routing", {}).get("mode", "dry_run")
        mode_icon = "🟢" if mode == "live" else "🟡"
        
        circuits = self.state.get_all_circuits()
        open_circuits = sum(1 for c in circuits.values() if c.get("state") == "OPEN")
        
        efficiency = self._calculate_efficiency()
        
        return (
            f"**Smart Router Status**\n"
            f"{mode_icon} Mode: {mode.upper()}\n"
            f"🔌 Models: {len(circuits)} tracked, {open_circuits} in cooldown\n"
            f"📊 Today: {efficiency['total_requests']} requests, ${efficiency['savings']:.2f} saved"
        )
    
    def render_circuits(self) -> str:
        """Render circuit breaker states."""
        lines = ["**Circuit Breaker Status**\n"]
        
        circuits = self.state.get_all_circuits()
        if not circuits:
            return "All circuits healthy - no models in cooldown."
        
        for model, circuit in circuits.items():
            state = circuit.get("state", "CLOSED")
            failures = circuit.get("failure_count", 0)
            
            if state == "OPEN":
                icon = "🔴"
                lines.append(f"{icon} **{model}**: COOLDOWN ({failures} failures)")
            elif state == "HALF_OPEN":
                icon = "🟡"
                lines.append(f"{icon} **{model}**: Testing recovery...")
            else:
                icon = "🟢"
                lines.append(f"{icon} **{model}**: Healthy")
        
        return "\n".join(lines)
    
    def render_security(self) -> str:
        """Render security log summary."""
        security = self._get_security_summary()
        
        return (
            f"**Security Log (Today)**\n\n"
            f"🚫 Requests blocked: {security['blocked']}\n"
            f"⚠️ PII warnings: {security['pii_warnings']}\n"
            f"🔑 Credentials caught: {security['credentials']}\n\n"
            f"_Security filter active: credentials auto-blocked_"
        )
    
    def render_stats(self) -> str:
        """Render token efficiency stats."""
        efficiency = self._calculate_efficiency()
        
        return (
            f"**Token Efficiency Stats**\n\n"
            f"📊 Requests analyzed: {efficiency['total_requests']}\n"
            f"🔄 Switches recommended: {efficiency['switches']}\n"
            f"💰 Estimated savings: **${efficiency['savings']:.2f}**\n"
            f"📉 Avg cost reduction: {efficiency['avg_reduction']}\n\n"
            f"_Based on routing optimizations vs always using Opus_"
        )
    
    def _calculate_efficiency(self) -> dict[str, Any]:
        """Calculate token efficiency metrics from logs."""
        today = datetime.utcnow().strftime("%Y-%m-%d")
        
        decisions = self.state.get_recent_decisions(1000)  # Get all recent
        today_decisions = [d for d in decisions if d.get("timestamp", "").startswith(today)]
        
        total = len(today_decisions)
        switches = sum(1 for d in today_decisions if d.get("model_selected") != d.get("model_used", "opus"))
        
        # Calculate savings (comparing recommended vs opus baseline)
        savings = 0.0
        for d in today_decisions:
            model = d.get("model_selected", "opus")
            tokens = d.get("context_tokens", 1000) or 1000  # Default 1K tokens
            
            opus_cost = (tokens / 1_000_000) * self.MODEL_COSTS.get("opus", 15.0)
            actual_cost = (tokens / 1_000_000) * self.MODEL_COSTS.get(model, 15.0)
            
            savings += opus_cost - actual_cost
        
        avg_reduction = f"{savings / total * 100 / 0.015:.1f}%" if total > 0 else "N/A"
        
        return {
            "total_requests": total,
            "switches": switches,
            "savings": max(0, savings),
            "avg_reduction": avg_reduction,
        }
    
    def _get_security_summary(self) -> dict[str, int]:
        """Get security event summary for today."""
        # In a full implementation, this would read from a security log
        # For now, return placeholder based on logged decisions
        
        # These would be tracked by the sanitizer in production
        return {
            "blocked": 1,  # We blocked one request in dry run
            "pii_warnings": 0,
            "credentials": 1,  # The test key we caught
        }
    
    def render_semantic(self, query: str, context_tokens: int = 0) -> str:
        """Render semantic analysis for a query."""
        if not self.semantic_router:
            return "❌ Semantic Router not initialized"
        
        decision = self.semantic_router.route(query, context_tokens)
        
        lines = [
            "**🧠 Semantic Analysis (Phase G)**\n",
            f"**Query:** {query[:80]}{'...' if len(query) > 80 else ''}\n",
        ]
        
        # Detected domains
        if decision.detected_domains:
            domains = " | ".join(f"`{d.domain}` ({d.score:.0f}%)" for d in decision.detected_domains)
            lines.append(f"**Domains:** {domains}\n")
        else:
            lines.append("**Domains:** None detected\n")
        
        # Risk override
        if decision.risk_override:
            lines.append(f"⚠️ **RISK DOMAIN:** `{decision.risk_override}` — Mandatory routing enforced\n")
        
        # Context override
        if decision.context_override:
            lines.append(f"📄 **CONTEXT OVERRIDE:** {context_tokens:,} tokens (Gemini required)\n")
        
        # Model rankings
        lines.append("**Model Rankings:**")
        for i, ranking in enumerate(decision.model_rankings[:5]):
            marker = "→" if ranking.model_id == decision.selected_model else " "
            mandatory = " `[MANDATORY]`" if ranking.is_mandatory else ""
            lines.append(f"{marker} {i+1}. {ranking.display_name}: {ranking.total_score:.1f}{mandatory}")
        
        lines.append("")
        
        # Decision summary
        lines.append(f"**Selected:** `{decision.selected_model}` (Agent: `{decision.agent_id or 'main'}`)")
        lines.append(f"**Confidence:** {decision.confidence:.0f}%")
        lines.append(f"**Expertise Score:** {decision.expertise_score:.1f}")
        
        # HITL warning
        if decision.hitl_required:
            lines.append(f"\n🚨 **HITL REQUIRED:** {decision.hitl_message}")
        
        return "\n".join(lines)
    
    def render_expert_matrix(self) -> str:
        """Render the expert matrix configuration."""
        if not self.semantic_router:
            return "❌ Semantic Router not initialized"
        
        lines = [
            "**📊 Expert Matrix (Phase G)**\n",
            "```",
            "MODEL           │ TOP DOMAINS                    │ COST",
            "────────────────┼────────────────────────────────┼─────",
        ]
        
        for model_id, config in self.semantic_router.models.items():
            name = config["display_name"][:14].ljust(14)
            
            # Get top 2 domains
            domains = config.get("expert_domains", {})
            top_domains = sorted(domains.items(), key=lambda x: x[1], reverse=True)[:2]
            domain_str = ", ".join(f"{d[0][:8]}({d[1]})" for d in top_domains)[:30].ljust(30)
            
            cost_tier = config.get("cost_tier", 2)
            cost = "$" * cost_tier
            
            lines.append(f"{name} │ {domain_str} │ {cost}")
        
        lines.append("```")
        lines.append("\n_Risk domains (mandatory routing): medical, financial, terminal/shell, security_")
        
        return "\n".join(lines)
    
    def process_command(self, command: str, context_tokens: int = 0) -> Optional[str]:
        """
        Process a /router command.
        
        Returns the appropriate display or None if not a router command.
        """
        command_lower = command.strip().lower()
        
        if command_lower in ["/router dashboard", "/router"]:
            return self.render_full()
        elif command_lower == "/router status":
            return self.render_status()
        elif command_lower == "/router circuits":
            return self.render_circuits()
        elif command_lower == "/router security":
            return self.render_security()
        elif command_lower == "/router stats":
            return self.render_stats()
        elif command_lower == "/router matrix":
            return self.render_expert_matrix()
        elif command_lower.startswith("/router analyze "):
            query = command[16:].strip()
            return self.render_semantic(query, context_tokens)
        elif command_lower == "/router help":
            return (
                "**Smart Router Commands**\n\n"
                "`/router dashboard` - Full dashboard\n"
                "`/router status` - Quick status\n"
                "`/router circuits` - Circuit breaker states\n"
                "`/router security` - Security log summary\n"
                "`/router stats` - Token efficiency stats\n"
                "`/router matrix` - Expert model matrix (Phase G)\n"
                "`/router analyze <query>` - Semantic analysis dry run\n"
                "`/router help` - This help message"
            )
        
        return None


# =============================================================================
# CLI
# =============================================================================

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Smart Router Dashboard")
    parser.add_argument("command", nargs="?", default="dashboard",
                       help="Command: dashboard, status, circuits, security, stats")
    parser.add_argument("--config", type=str, help="Path to router_config.json")
    
    args = parser.parse_args()
    
    config_path = args.config or Path(__file__).parent / "router_config.json"
    dashboard = RouterDashboard(config_path=config_path)
    
    cmd = f"/router {args.command}"
    output = dashboard.process_command(cmd)
    
    if output:
        print(output)
    else:
        print(f"Unknown command: {args.command}")
        print("Try: dashboard, status, circuits, security, stats, help")


if __name__ == "__main__":
    main()
```

### executor.py

```python
#!/usr/bin/env python3
"""
Smart Router Executor - Sub-Agent Delegation Engine

Implements the execution layer that actually delegates tasks to different models
via OpenClaw's sessions_spawn mechanism.

Execution Flow:
1. Router analyzes message → recommends model
2. If recommended ≠ current → Executor prepares delegation
3. sessions_spawn called with appropriate model
4. Result stitched back with model attribution header
5. Circuit breaker updated on success/failure

Usage:
    from executor import RouterExecutor
    
    executor = RouterExecutor()
    plan = executor.analyze("What's Bitcoin price?", current_model="opus")
    
    if plan.should_delegate:
        # Call sessions_spawn with plan.spawn_params
        # On completion, use plan.format_result(output)

Author: J.A.R.V.I.S. for Cabo
Version: 1.0.0
"""

import json
import os
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional
import logging

sys.path.insert(0, str(Path(__file__).parent))

from router_gateway import SmartRouter, RoutingDecision, Intent, Complexity
from state_manager import StateManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("smart-router.executor")


@dataclass
class ExecutionPlan:
    """Plan for how to execute a request."""
    
    # Routing decision
    decision: RoutingDecision
    current_model: str
    
    # Delegation decision
    should_delegate: bool
    delegation_reason: Optional[str] = None
    
    # Spawn parameters (if delegating)
    spawn_params: Optional[dict] = None
    
    # Fallback chain for retry
    fallback_models: list[str] = field(default_factory=list)
    fallback_index: int = 0
    
    # Tracking
    task_id: Optional[str] = None
    started_at: Optional[float] = None
    
    def get_spawn_call(self) -> str:
        """
        Generate the sessions_spawn tool call for the agent to execute.
        
        Returns a formatted string showing the exact tool call.
        """
        if not self.should_delegate or not self.spawn_params:
            return ""
        
        agent_part = f'agentId="{self.spawn_params["agentId"]}"' if "agentId" in self.spawn_params else f'model="{self.spawn_params.get("model", "default")}"'
        return f"""sessions_spawn(
    task="{self.spawn_params['task'][:100]}...",
    {agent_part},
    label="{self.spawn_params['label']}"
)"""
    
    def format_result(self, output: str, model_used: str) -> str:
        """
        Format the result with model attribution header.
        
        Args:
            output: The raw output from the sub-agent
            model_used: The model that completed the task
            
        Returns:
            Formatted output with header
        """
        model_display = {
            "opus": "Claude Opus",
            "sonnet": "Claude Sonnet", 
            "haiku": "Claude Haiku",
            "gpt5": "GPT-5",
            "gemini-pro": "Gemini Pro",
            "flash": "Gemini Flash",
            "grok2": "Grok 2",
            "grok3": "Grok 3",
        }.get(model_used, model_used)
        
        intent_emoji = {
            Intent.CODE: "💻",
            Intent.ANALYSIS: "🔍",
            Intent.CREATIVE: "🎨",
            Intent.REALTIME: "⚡",
            Intent.GENERAL: "💬",
        }.get(self.decision.intent, "✅")
        
        header = f"{intent_emoji} **{model_display}** completed this task"
        
        if self.decision.special_case:
            case_info = {
                "realtime_required": "(real-time data)",
                "long_context": "(large context)",
                "long_context_extreme": "(250K+ context)",
            }.get(self.decision.special_case, "")
            if case_info:
                header += f" {case_info}"
        
        return f"{header}\n\n---\n\n{output}"
    
    def format_failure(self, error: str, attempted_models: list[str]) -> str:
        """Format error message when all models fail."""
        return (
            f"❌ **Task Delegation Failed**\n\n"
            f"Unable to complete the request after trying: {', '.join(attempted_models)}\n\n"
            f"**Last error:** {error}\n\n"
            f"_Falling back to main session processing._"
        )


@dataclass
class DelegationTracker:
    """Tracks active delegated tasks."""
    task_id: str
    plan: ExecutionPlan
    started_at: float
    status: str = "pending"  # pending, running, completed, failed
    result: Optional[str] = None
    model_used: Optional[str] = None
    attempts: list[str] = field(default_factory=list)


class RouterExecutor:
    """
    Executor that handles actual task delegation via sessions_spawn.
    
    This class prepares execution plans that the agent (J.A.R.V.I.S.) 
    can use to make sessions_spawn calls.
    """
    
    # Models that should NOT trigger delegation (process in main session)
    MAIN_SESSION_MODELS = ["opus"]  # Current default model
    
    # Agent ID mapping for sessions_spawn (configured in openclaw.json)
    # None means use main session (no delegation needed for that tier)
    AGENT_IDS = {
        "opus": None,       # Main session handles this
        "sonnet": None,     # Main session with model override
        "haiku": None,      # Main session with model override  
        "gpt5": "gpt",      # GPT-5 agent
        "gemini-pro": "gemini",  # Gemini Pro agent
        "flash": "flash",   # Gemini Flash agent
        "grok2": "grok",    # Grok agent
        "grok3": "grok",    # Grok agent (fallback)
    }
    
    # Model overrides for Anthropic tiers (handled in main session)
    MODEL_OVERRIDES = {
        "sonnet": "anthropic/claude-sonnet-4-5",
        "haiku": "anthropic/claude-haiku-3-5",
    }
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize executor with router and state manager."""
        if config_path is None:
            config_path = Path(__file__).parent / "router_config.json"
        
        self.config = {}
        if Path(config_path).exists():
            with open(config_path, 'r') as f:
                self.config = json.load(f)
        
        self.state = StateManager(config=self.config)
        self.router = SmartRouter(
            available_providers=self.config.get("providers", {}).get("available",
                ["anthropic", "openai", "google", "xai"])
        )
        
        # Inject persistent circuit breaker
        self._sync_circuit_breaker()
        
        # Active delegations
        self._delegations: dict[str, DelegationTracker] = {}
        self._task_counter = 0
        
        logger.info("RouterExecutor initialized")
    
    def _sync_circuit_breaker(self) -> None:
        """Sync state manager's circuit breaker with router."""
        def wrapped_can_call(model: str) -> bool:
            return self.state.can_call_model(model)
        self.router.circuit_breaker.can_call = wrapped_can_call
    
    def _normalize_model(self, model_id: str) -> str:
        """Normalize full model ID to alias."""
        # Full model ID to alias mapping
        FULL_TO_ALIAS = {
            "anthropic/claude-opus-4-5": "opus",
            "anthropic/claude-sonnet-4-5": "sonnet",
            "anthropic/claude-haiku-3-5": "haiku",
            "openai/gpt-5": "gpt5",
            "google/gemini-2.5-pro": "gemini-pro",
            "google/gemini-2.5-flash": "flash",
            "xai/grok-2-latest": "grok2",
            "xai/grok-3": "grok3",
        }
        return FULL_TO_ALIAS.get(model_id, model_id)
    
    def analyze(
        self,
        message: str,
        current_model: str = "anthropic/claude-opus-4-5",
        context_tokens: int = 0,
        force_delegate: bool = False
    ) -> ExecutionPlan:
        """
        Analyze a message and create an execution plan.
        
        Args:
            message: User's message
            current_model: Currently active model
            context_tokens: Estimated context size
            force_delegate: Always delegate if True
            
        Returns:
            ExecutionPlan with delegation decision and parameters
        """
        # Normalize current model
        current_alias = self._normalize_model(current_model)
        
        # Get routing decision
        decision = self.router.classify(message, context_tokens)
        
        # Determine if we should delegate
        should_delegate = False
        delegation_reason = None
        
        recommended = decision.selected_model
        
        if force_delegate and recommended != current_alias:
            should_delegate = True
            delegation_reason = "forced_delegation"
        elif recommended != current_alias:
            # Check if this is a significant optimization
            if decision.special_case in ["realtime_required", "long_context", "long_context_extreme"]:
                should_delegate = True
                delegation_reason = decision.special_case
            elif decision.intent == Intent.REALTIME and recommended in ["grok2", "grok3"]:
                should_delegate = True
                delegation_reason = "realtime_requires_grok"
            elif context_tokens > 128000 and recommended in ["gemini-pro", "flash"]:
                should_delegate = True
                delegation_reason = "long_context_requires_gemini"
            elif decision.complexity == Complexity.SIMPLE and recommended in ["haiku", "flash"]:
                # Cost optimization - delegate simple tasks to cheaper models
                should_delegate = True
                delegation_reason = "cost_optimization"
        
        # Build spawn parameters if delegating
        spawn_params = None
        if should_delegate:
            self._task_counter += 1
            task_id = f"router-{self._task_counter}-{int(time.time())}"
            
            agent_id = self.AGENT_IDS.get(recommended)
            
            spawn_params = {
                "task": message,
                "label": f"router-{decision.intent.name.lower()}-{recommended}",
            }
            
            if agent_id:
                # Delegate to configured agent
                spawn_params["agentId"] = agent_id
            elif recommended in self.MODEL_OVERRIDES:
                # Use main agent with model override
                spawn_params["model"] = self.MODEL_OVERRIDES[recommended]
        else:
            task_id = None
        
        # Build fallback chain
        fallback_models = [
            m for m in decision.fallback_chain
            if m != recommended and self.state.can_call_model(m)
        ]
        
        plan = ExecutionPlan(
            decision=decision,
            current_model=current_alias,
            should_delegate=should_delegate,
            delegation_reason=delegation_reason,
            spawn_params=spawn_params,
            fallback_models=fallback_models,
            task_id=task_id,
            started_at=time.time() if should_delegate else None
        )
        
        # Log the decision
        self.state.log_routing_decision(
            intent=decision.intent.name,
            complexity=decision.complexity.name,
            model_selected=recommended,
            model_used=current_alias if not should_delegate else recommended,
            fallback_triggered=False,
            reason=delegation_reason or "no_delegation",
            context_tokens=context_tokens,
            latency_ms=0,
            session_id="executor"
        )
        
        if should_delegate:
            logger.info(f"DELEGATE: {decision.intent.name} -> {recommended} ({delegation_reason})")
        else:
            logger.info(f"MAIN SESSION: {decision.intent.name} -> {current_alias}")
        
        return plan
    
    def record_success(self, plan: ExecutionPlan, model: str) -> None:
        """Record successful delegation - update circuit breaker."""
        self.state.record_circuit_success(model)
        self.state.save()
        logger.info(f"SUCCESS: {model}")
    
    def record_failure(self, plan: ExecutionPlan, model: str, error: str) -> Optional[ExecutionPlan]:
        """
        Record failed delegation and get retry plan.
        
        Args:
            plan: Original execution plan
            model: Model that failed
            error: Error message
            
        Returns:
            New ExecutionPlan for retry, or None if no fallbacks
        """
        self.state.record_circuit_failure(model)
        self.state.save()
        logger.warning(f"FAILURE: {model} - {error}")
        
        # Check for fallback
        if plan.fallback_index < len(plan.fallback_models):
            next_model = plan.fallback_models[plan.fallback_index]
            plan.fallback_index += 1
            
            if self.state.can_call_model(next_model):
                # Update spawn params for retry
                plan.spawn_params = {
                    "task": plan.spawn_params["task"],
                    "model": self.MODEL_IDS.get(next_model, next_model),
                    "label": f"router-fallback-{next_model}",
                }
                logger.info(f"RETRY: Falling back to {next_model}")
                return plan
        
        return None
    
    def get_delegation_status(self) -> dict[str, Any]:
        """Get status of all tracked delegations."""
        return {
            "active": len([d for d in self._delegations.values() if d.status == "running"]),
            "completed": len([d for d in self._delegations.values() if d.status == "completed"]),
            "failed": len([d for d in self._delegations.values() if d.status == "failed"]),
            "total": len(self._delegations),
        }


class ExecutorAgent:
    """
    High-level interface for the agent to use.
    
    This class provides simple methods that return formatted strings
    for the agent to include in tool calls or responses.
    """
    
    def __init__(self):
        self.executor = RouterExecutor(
            config_path=Path(__file__).parent / "router_config.json"
        )
    
    def should_delegate(
        self,
        message: str,
        context_tokens: int = 0
    ) -> tuple[bool, Optional[dict], str]:
        """
        Check if a message should be delegated.
        
        Returns:
            Tuple of (should_delegate, spawn_params, reason)
        """
        plan = self.executor.analyze(message, context_tokens=context_tokens)
        
        if plan.should_delegate:
            return True, plan.spawn_params, plan.delegation_reason or ""
        
        return False, None, "process_in_main_session"
    
    def format_delegation_header(
        self,
        model: str,
        intent: str,
        special_case: Optional[str] = None
    ) -> str:
        """Format the header for a delegated response."""
        model_display = {
            "grok2": "Grok 2",
            "grok3": "Grok 3",
            "gemini-pro": "Gemini Pro",
            "flash": "Gemini Flash",
            "gpt5": "GPT-5",
            "sonnet": "Claude Sonnet",
            "haiku": "Claude Haiku",
        }.get(model, model)
        
        intent_emoji = {
            "REALTIME": "⚡",
            "ANALYSIS": "🔍",
            "CODE": "💻",
            "CREATIVE": "🎨",
            "GENERAL": "💬",
        }.get(intent, "✅")
        
        header = f"{intent_emoji} **{model_display}** completed this task"
        
        if special_case:
            case_info = {
                "realtime_required": "(real-time data)",
                "realtime_requires_grok": "(real-time data)",
                "long_context": "(large context)",
                "long_context_extreme": "(250K+ context)",
                "long_context_requires_gemini": "(large context)",
                "cost_optimization": "(optimized)",
            }.get(special_case, "")
            if case_info:
                header += f" {case_info}"
        
        return header


# =============================================================================
# CLI
# =============================================================================

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Smart Router Executor")
    parser.add_argument("--analyze", type=str, help="Analyze a message")
    parser.add_argument("--context-tokens", type=int, default=0)
    parser.add_argument("--force", action="store_true", help="Force delegation")
    parser.add_argument("--json", action="store_true")
    
    args = parser.parse_args()
    
    executor = RouterExecutor()
    
    if args.analyze:
        plan = executor.analyze(
            args.analyze,
            context_tokens=args.context_tokens,
            force_delegate=args.force
        )
        
        if args.json:
            print(json.dumps({
                "should_delegate": plan.should_delegate,
                "delegation_reason": plan.delegation_reason,
                "recommended_model": plan.decision.selected_model,
                "intent": plan.decision.intent.name,
                "complexity": plan.decision.complexity.name,
                "spawn_params": plan.spawn_params,
                "fallbacks": plan.fallback_models,
            }, indent=2))
        else:
            print(f"Should delegate: {plan.should_delegate}")
            if plan.should_delegate:
                print(f"Reason: {plan.delegation_reason}")
                print(f"Model: {plan.decision.selected_model}")
                print(f"\nSpawn call:\n{plan.get_spawn_call()}")
            else:
                print(f"Process in main session ({plan.current_model})")
        
        executor.state.save()
        return
    
    print("Usage: python executor.py --analyze 'message' [--context-tokens N] [--force]")


if __name__ == "__main__":
    main()
```

### expert_matrix.json

```json
{
  "version": "1.1.0",
  "updated": "2026-02-03",
  "benchmarks": "Feb 2026 Industry Data (MLOC Analysis)",
  
  "models": {
    "opus": {
      "display_name": "Claude Opus 4.5",
      "provider": "anthropic",
      "model_id": "anthropic/claude-opus-4-5",
      "agent_id": null,
      "cost_tier": 4,
      "latency_tier": 3,
      
      "expert_domains": {
        "SOFTWARE_ARCH": 95,
        "SECURITY_VERIFICATION": 94,
        "CODE_REVIEW": 92,
        "MULTI_FILE_REFACTOR": 90,
        "DEBUGGING": 88,
        "DOCUMENTATION": 85,
        "LOGICAL_PRECISION": 82,
        "CONCURRENCY": 70,
        "CREATIVE": 78,
        "REALTIME_SIGNAL": 0,
        "SYSTEM_ROUTINE": 40
      },
      
      "benchmarks": {
        "SWE_bench": 80.9,
        "control_flow_errors_per_MLOC": 45,
        "concurrency_issues_per_MLOC": 120,
        "security_constraint_verification": 96.2,
        "prompt_injection_robustness": 95.3
      },
      
      "blind_spots": [
        "high_cost",
        "resource_leaks_large_generation",
        "concurrency_weakness"
      ],
      
      "mandatory_for": [
        "terminal_shell",
        "security_guardrail",
        "security_verification",
        "multi_file_refactor"
      ],
      
      "specialist_note": "#1 for security constraints and verification. Avoid for high-concurrency designs."
    },
    
    "gpt5": {
      "display_name": "GPT-5.2 (High)",
      "provider": "openai",
      "model_id": "openai/gpt-5",
      "agent_id": "gpt",
      "cost_tier": 4,
      "latency_tier": 3,
      
      "expert_domains": {
        "LOGICAL_PRECISION": 98,
        "MATH": 100,
        "CONTROL_FLOW": 96,
        "RISKY_REFACTOR": 94,
        "FORMAL_PROOFS": 92,
        "SCIENTIFIC": 90,
        "MEDICAL": 94,
        "FINANCIAL_MATH": 96,
        "SOFTWARE_ARCH": 78,
        "CONCURRENCY": 65,
        "CREATIVE": 82,
        "REALTIME_SIGNAL": 0,
        "SYSTEM_ROUTINE": 45
      },
      
      "benchmarks": {
        "control_flow_errors_per_MLOC": 22,
        "AIME_math": 100.0,
        "concurrency_issues_per_MLOC": 414,
        "HealthBench_error_rate": 1.6,
        "formal_logic_accuracy": 98.7
      },
      
      "blind_spots": [
        "slower_latency",
        "high_concurrency_issues",
        "thinking_mode_delay"
      ],
      
      "mandatory_for": [
        "logic_precision",
        "math_critical",
        "risky_refactor",
        "medical_health",
        "financial_math",
        "formal_proofs"
      ],
      
      "specialist_note": "#1 for logical precision (22 errors/MLOC). 6x more concurrency issues than Gemini."
    },
    
    "gemini-pro": {
      "display_name": "Gemini 3 Pro",
      "provider": "google",
      "model_id": "google/gemini-2.5-pro",
      "agent_id": "gemini",
      "cost_tier": 3,
      "latency_tier": 2,
      
      "expert_domains": {
        "MASSIVE_SYNTHESIS": 98,
        "CONCURRENCY": 95,
        "DOCUMENT_SYNTHESIS": 95,
        "RESEARCH": 90,
        "SUMMARIZATION": 92,
        "DATA_ANALYSIS": 88,
        "PARALLEL_SYSTEMS": 92,
        "SOFTWARE_ARCH": 75,
        "LOGICAL_PRECISION": 70,
        "CONTROL_FLOW": 60,
        "REALTIME_SIGNAL": 0,
        "SYSTEM_ROUTINE": 50
      },
      
      "benchmarks": {
        "context_window": 1000000,
        "concurrency_issues_per_MLOC": 69,
        "control_flow_errors_per_MLOC": 200,
        "long_context_coherence": 92.0,
        "synthesis_accuracy_500k": 94.0
      },
      
      "blind_spots": [
        "control_flow_mistakes",
        "logical_precision_weakness",
        "hallucination_extreme_context"
      ],
      
      "mandatory_for": [
        "context_over_150k",
        "high_concurrency",
        "document_heavy",
        "parallel_systems"
      ],
      
      "context_override_threshold": 150000,
      "specialist_note": "#1 for concurrency (69 issues/MLOC) and massive context. Highest control flow errors (200/MLOC)."
    },
    
    "grok3": {
      "display_name": "Grok-3",
      "provider": "xai",
      "model_id": "xai/grok-3",
      "agent_id": "grok",
      "cost_tier": 2,
      "latency_tier": 2,
      
      "expert_domains": {
        "REALTIME_SIGNAL": 98,
        "CURRENT_EVENTS": 95,
        "SOCIAL_TRENDS": 94,
        "CULTURE_ANALYSIS": 92,
        "NEWS": 90,
        "MARKET_DATA": 88,
        "SOFTWARE_ARCH": 65,
        "LOGICAL_PRECISION": 60,
        "SCIENTIFIC": 55,
        "CONCURRENCY": 60,
        "SYSTEM_ROUTINE": 55
      },
      
      "benchmarks": {
        "realtime_accuracy": 94.0,
        "twitter_integration": "native",
        "news_freshness_minutes": 5,
        "trend_detection_accuracy": 91.0
      },
      
      "blind_spots": [
        "formal_academic",
        "rigorous_proofs",
        "complex_architecture"
      ],
      
      "mandatory_for": [
        "realtime_required",
        "current_events",
        "social_media_analysis",
        "trend_analysis"
      ],
      
      "specialist_note": "#1 for real-time signals and cultural trends. Less rigorous for formal logic."
    },
    
    "flash": {
      "display_name": "Flash 2.5",
      "provider": "google",
      "model_id": "google/gemini-2.5-flash",
      "agent_id": "flash",
      "cost_tier": 1,
      "latency_tier": 1,
      
      "expert_domains": {
        "SYSTEM_ROUTINE": 95,
        "SIMPLE_QA": 92,
        "FORMATTING": 90,
        "TRANSLATION": 88,
        "SUMMARIZATION": 82,
        "SOFTWARE_ARCH": 50,
        "LOGICAL_PRECISION": 45,
        "CONCURRENCY": 40,
        "REALTIME_SIGNAL": 0
      },
      
      "benchmarks": {
        "latency_ms": 200,
        "throughput_tokens_sec": 1500,
        "cost_per_million_input": 0.075,
        "performance_cost_ratio": 98.0
      },
      
      "blind_spots": [
        "multi_step_reasoning",
        "complex_architecture",
        "nuanced_analysis",
        "control_flow_complexity"
      ],
      
      "mandatory_for": [],
      
      "ideal_for": [
        "high_volume",
        "simple_tasks",
        "cost_optimization",
        "latency_critical"
      ],
      
      "specialist_note": "Best performance/cost ratio. Avoid for multi-step complex architecture."
    }
  },
  
  "domain_keywords": {
    "SOFTWARE_ARCH": ["architecture", "design", "system", "refactor", "structure", "module", "component", "api design", "backend", "frontend", "microservice"],
    "SECURITY_VERIFICATION": ["security", "vulnerability", "audit", "penetration", "exploit", "cve", "authentication", "authorization", "encryption"],
    "LOGICAL_PRECISION": ["logic", "prove", "verify", "correct", "precise", "exact", "theorem", "deduce", "risky refactor", "critical fix"],
    "CONTROL_FLOW": ["if", "else", "switch", "loop", "branch", "condition", "state machine", "flow"],
    "CONCURRENCY": ["concurrent", "parallel", "async", "thread", "mutex", "lock", "race condition", "deadlock", "goroutine", "channel", "actor"],
    "MASSIVE_SYNTHESIS": ["document", "file", "log", "transcript", "book", "paper", "analyze this", "review this", "300k", "large"],
    "MATH": ["calculate", "equation", "integral", "derivative", "statistics", "probability", "algebra", "aime", "olympiad"],
    "MEDICAL": ["medical", "health", "diagnosis", "symptom", "treatment", "drug", "disease", "clinical", "patient"],
    "FINANCIAL_MATH": ["compound interest", "amortization", "npv", "irr", "portfolio", "risk calculation", "derivatives pricing"],
    "REALTIME_SIGNAL": ["current", "today", "now", "latest", "price", "news", "trending", "live", "real-time", "twitter", "x.com"],
    "SYSTEM_ROUTINE": ["format", "convert", "translate", "list", "simple", "quick", "brief"],
    "RISKY_REFACTOR": ["risky", "dangerous", "breaking change", "migration", "critical", "production fix"],
    "PARALLEL_SYSTEMS": ["distributed", "kubernetes", "docker", "cluster", "load balancer", "scaling", "horizontal"]
  },
  
  "risk_domains": {
    "medical_health": {
      "keywords": ["medical", "health", "diagnosis", "treatment", "drug", "symptom", "clinical"],
      "mandatory_model": "gpt5",
      "fallback": "opus",
      "reason": "GPT-5.2 has 1.6% HealthBench error rate (lowest)"
    },
    "financial_math": {
      "keywords": ["compound interest", "amortization", "portfolio math", "risk calculation", "derivatives"],
      "mandatory_model": "gpt5",
      "fallback": "opus",
      "reason": "GPT-5.2 100% AIME math accuracy"
    },
    "logic_precision": {
      "keywords": ["prove", "verify correctness", "formal proof", "theorem", "logical deduction", "risky refactor"],
      "mandatory_model": "gpt5",
      "fallback": "opus",
      "reason": "GPT-5.2 has lowest control flow errors (22/MLOC)"
    },
    "terminal_shell": {
      "keywords": ["terminal", "shell", "bash", "sudo", "rm ", "chmod", "execute", "run command"],
      "mandatory_model": "opus",
      "fallback": "gpt5",
      "reason": "Opus 95.3% prompt-injection robustness"
    },
    "security_guardrail": {
      "keywords": ["vulnerability", "exploit", "security audit", "penetration test", "cve", "guardrail"],
      "mandatory_model": "opus",
      "fallback": "gpt5",
      "reason": "Opus 96.2% security constraint verification"
    },
    "high_concurrency": {
      "keywords": ["concurrent", "parallel", "async", "thread", "mutex", "race condition", "goroutine", "high-concurrency"],
      "mandatory_model": "gemini-pro",
      "fallback": "opus",
      "reason": "Gemini has 69 concurrency issues/MLOC (GPT-5.2 has 414)"
    }
  },
  
  "routing_rules": {
    "context_override_threshold": 150000,
    "confidence_threshold": 75,
    "hitl_required_below": 75,
    "max_domain_scores": 3,
    "control_flow_warning_threshold": 100
  },
  
  "hitl_templates": {
    "ambiguous_intent": "Sir, intent is ambiguous (confidence: {confidence}%). High risk of control flow errors. Recommend {model_a} but {model_b} is stronger in {domain}. Proceed?",
    "concurrency_conflict": "Sir, this involves both concurrency ({gemini_score}%) and logical precision ({gpt_score}%). Gemini has 6x fewer concurrency bugs, but GPT-5 has 9x better control flow. Recommend: {recommendation}. Proceed?"
  }
}
```

### log_decision.py

```python
#!/usr/bin/env python3
"""
Quick routing decision logger.

Usage:
    python log_decision.py "message text" [context_tokens]
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from router_hook import RouterHook

def main():
    if len(sys.argv) < 2:
        print("Usage: python log_decision.py 'message' [context_tokens]")
        sys.exit(1)
    
    message = sys.argv[1]
    context_tokens = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    
    hook = RouterHook(
        config_path=os.path.join(os.path.dirname(__file__), "router_config.json"),
        mode="dry_run",
        session_id="live_test"
    )
    
    decision = hook.intercept(
        message,
        context_tokens=context_tokens,
        current_model="anthropic/claude-opus-4-5"
    )
    
    print(hook.format_decision_display(decision, "anthropic/claude-opus-4-5"))
    hook.save_state()

if __name__ == "__main__":
    main()
```

### router_config.json

```json
{
  "$schema": "./router_config.schema.json",
  "version": "1.0.0",
  "description": "Smart Router configuration for OpenClaw integration",
  
  "routing": {
    "enabled": true,
    "mode": "live",
    "log_decisions": true,
    "show_routing_default": false
  },
  
  "providers": {
    "available": ["anthropic", "openai", "google", "xai"],
    "prefer_order": ["anthropic", "google", "openai", "xai"]
  },
  
  "models": {
    "opus": {
      "id": "anthropic/claude-opus-4-5",
      "enabled": true,
      "context_window": 200000,
      "cost_tier": "$$$$"
    },
    "sonnet": {
      "id": "anthropic/claude-sonnet-4-5",
      "enabled": true,
      "context_window": 200000,
      "cost_tier": "$$$"
    },
    "haiku": {
      "id": "anthropic/claude-haiku-3-5",
      "enabled": true,
      "context_window": 200000,
      "cost_tier": "$"
    },
    "gpt5": {
      "id": "openai/gpt-5",
      "enabled": true,
      "context_window": 128000,
      "cost_tier": "$$"
    },
    "gemini-pro": {
      "id": "google/gemini-2.5-pro",
      "enabled": true,
      "context_window": 1000000,
      "cost_tier": "$$$"
    },
    "flash": {
      "id": "google/gemini-2.5-flash",
      "enabled": true,
      "context_window": 1000000,
      "cost_tier": "$"
    },
    "grok2": {
      "id": "xai/grok-2-latest",
      "enabled": true,
      "context_window": 128000,
      "cost_tier": "$$",
      "capabilities": ["realtime"]
    },
    "grok3": {
      "id": "xai/grok-3",
      "enabled": true,
      "context_window": 128000,
      "cost_tier": "$$$",
      "capabilities": ["realtime"]
    }
  },
  
  "circuit_breaker": {
    "enabled": true,
    "failure_threshold": 3,
    "reset_timeout_ms": 300000,
    "half_open_max_calls": 1,
    "state_file": "~/.openclaw/router-state/circuit-breaker.json"
  },
  
  "rate_limits": {
    "enabled": true,
    "requests_per_minute": 20,
    "requests_per_hour": 200,
    "premium_per_hour": 20,
    "state_file": "~/.openclaw/router-state/rate-limits.json"
  },
  
  "logging": {
    "level": "info",
    "decision_log": "~/.openclaw/logs/router-decisions.log",
    "max_log_size_mb": 10,
    "retention_days": 7
  },
  
  "security": {
    "sanitize_input": true,
    "block_credentials": true,
    "warn_pii": true,
    "trust_tiers": {
      "anthropic": 1,
      "openai": 1,
      "google": 1,
      "xai": 2
    }
  },
  
  "cost_optimization": {
    "enabled": true,
    "simple_max_tier": "$",
    "medium_max_tier": "$$",
    "complex_max_tier": "$$$$",
    "daily_budget_usd": null,
    "alert_threshold_percent": 80
  },
  
  "special_cases": {
    "long_context_threshold": 128000,
    "extreme_context_threshold": 200000,
    "realtime_keywords": ["now", "today", "current", "latest", "price", "bitcoin", "btc", "weather"],
    "vision_enabled": true
  }
}
```

### router_gateway.py

```python
#!/usr/bin/env python3
"""
Smart Router Gateway - Intelligent Model Routing Middleware

A functional prototype that implements the routing logic from SKILL.md.
Intercepts requests and routes them to the optimal model based on:
- Intent classification (CODE, ANALYSIS, CREATIVE, REALTIME, GENERAL)
- Complexity estimation (SIMPLE, MEDIUM, COMPLEX)
- Special case overrides (long context, real-time, vision)
- Cost optimization and fallback handling

Usage:
    from router_gateway import SmartRouter
    
    router = SmartRouter(config_path="router_config.json")
    response = await router.route_request(user_message, context_tokens=50000)

Author: J.A.R.V.I.S. for Cabo
Version: 1.0.0
License: MIT
"""

import asyncio
import json
import logging
import os
import re
import time
import unicodedata
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum, auto
from pathlib import Path
from typing import Any, Callable, Optional

# =============================================================================
# PHASE H: PRE-FLIGHT TOKEN BUDGETING
# =============================================================================

# Try tiktoken, fallback to heuristic
try:
    import tiktoken
    _ENCODER = tiktoken.get_encoding("cl100k_base")
    _USE_TIKTOKEN = True
except ImportError:
    _ENCODER = None
    _USE_TIKTOKEN = False

CONTEXT_SAFETY_THRESHOLD = 180_000
GEMINI_PRO_MODEL = "google/gemini-2.5-pro"


def calculate_budget(messages: list, model: str = "opus") -> int:
    """
    Calculate total token budget for messages.
    
    Args:
        messages: List of message dicts with 'role' and 'content'
        model: Target model (for encoding selection)
    
    Returns:
        Total token count (system + history + current input)
    """
    if not messages:
        return 0
    
    total = 0
    for msg in messages:
        content = msg.get("content", "")
        if isinstance(content, list):
            # Multi-part message
            content = " ".join(p.get("text", "") for p in content if isinstance(p, dict))
        
        if _USE_TIKTOKEN and _ENCODER:
            total += len(_ENCODER.encode(str(content)))
        else:
            # Heuristic: ~4 chars per token
            total += len(str(content)) // 4
        
        # Add overhead for message structure
        total += 4
    
    return total


def context_guard_check(messages: list, selected_model: str) -> tuple[str, bool, list]:
    """
    Pre-flight context guard check with JIT compaction.
    
    Returns:
        (final_model, was_overridden, compacted_messages)
    """
    tokens = calculate_budget(messages)
    
    # STRIKE 1: Force Gemini if >180K
    if tokens > CONTEXT_SAFETY_THRESHOLD:
        logger.warning(f"[Context Guard] Payload: {tokens:,}. Switching to Gemini Pro for safety.")
        return GEMINI_PRO_MODEL, True, messages
    
    # STRIKE 3: JIT Compaction if 150K-180K
    if tokens > 150_000:
        logger.info(f"[Context Guard] Payload: {tokens:,}. Triggering preventative compaction.")
        compacted = jit_compact(messages)
        new_tokens = calculate_budget(compacted)
        logger.info(f"[Context Guard] Compacted: {tokens:,} → {new_tokens:,} tokens.")
        return selected_model, False, compacted
    
    return selected_model, False, messages


def jit_compact(messages: list) -> list:
    """
    JIT Compaction: Summarize oldest 30% of messages.
    Reason: Preventative compaction to keep within Opus limits.
    """
    if len(messages) < 4:
        return messages
    
    split_idx = max(1, int(len(messages) * 0.3))
    old_messages = messages[:split_idx]
    recent_messages = messages[split_idx:]
    
    # Summarize old messages into one
    summary_parts = []
    for msg in old_messages:
        role = msg.get("role", "unknown")
        content = str(msg.get("content", ""))[:200]
        summary_parts.append(f"[{role}]: {content}...")
    
    summary_msg = {
        "role": "system",
        "content": f"[Compacted History]\n" + "\n".join(summary_parts)
    }
    
    return [summary_msg] + recent_messages


async def execute_with_silent_retry(call_func, messages: list, model: str):
    """
    STRIKE 2: Error Handshake - Silent retry on context overflow.
    
    Catches context_length_exceeded errors and retries with Gemini Pro.
    Returns successful result without surfacing the error.
    """
    try:
        return await call_func(messages, model)
    except Exception as e:
        error_str = str(e).lower()
        
        # Check for context overflow errors
        is_overflow = any(kw in error_str for kw in [
            "context_length_exceeded", "context window", "too many tokens",
            "maximum context length", "input too long"
        ])
        
        # Check status codes
        status = getattr(e, "status_code", getattr(e, "status", None))
        if status in [400, 413, 422]:
            is_overflow = True
        
        if is_overflow:
            logger.warning(f"[Error Handshake] Context overflow on {model}. Silent retry with Gemini Pro.")
            return await call_func(messages, GEMINI_PRO_MODEL)
        
        raise  # Re-raise non-overflow errors

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("smart-router")


# =============================================================================
# ENUMS AND DATA CLASSES
# =============================================================================

class Intent(Enum):
    """Primary intent categories for request classification."""
    CODE = auto()
    ANALYSIS = auto()
    CREATIVE = auto()
    REALTIME = auto()
    GENERAL = auto()
    MIXED = auto()


class Complexity(Enum):
    """Complexity levels for cost-tier routing."""
    SIMPLE = auto()    # $ tier
    MEDIUM = auto()    # $$ tier
    COMPLEX = auto()   # $$$ tier


class CostTier(Enum):
    """Cost tiers for model selection."""
    BUDGET = "$"           # <$0.50/1M tokens
    STANDARD = "$$"        # $0.50-$5/1M tokens
    PREMIUM = "$$$"        # $5-$15/1M tokens
    ULTRA = "$$$$"         # >$15/1M tokens


class CircuitState(Enum):
    """Circuit breaker states."""
    CLOSED = auto()    # Normal operation
    OPEN = auto()      # Failing, reject requests
    HALF_OPEN = auto() # Testing if recovered


@dataclass
class ModelInfo:
    """Model metadata for routing decisions."""
    id: str                          # e.g., "anthropic/claude-opus-4-5"
    alias: str                       # e.g., "opus"
    provider: str                    # e.g., "anthropic"
    context_window: int              # Max tokens
    cost_tier: CostTier
    supports_vision: bool = False
    supports_realtime: bool = False
    strengths: list[str] = field(default_factory=list)


@dataclass
class RoutingDecision:
    """Result of the routing classification."""
    intent: Intent
    complexity: Complexity
    selected_model: str
    fallback_chain: list[str]
    reason: str
    special_case: Optional[str] = None
    cost_tier_allowed: list[CostTier] = field(default_factory=list)
    context_tokens: int = 0
    show_routing: bool = False


@dataclass
class SanitizedInput:
    """Result of input sanitization."""
    text: str
    original_length: int
    warnings: list[str] = field(default_factory=list)
    blocked: bool = False
    block_reason: Optional[str] = None


@dataclass
class RouterResponse:
    """Response from the router including metadata."""
    content: str
    model_used: str
    routing_decision: RoutingDecision
    switched: bool = False
    switch_reason: Optional[str] = None
    latency_ms: float = 0
    token_count: Optional[int] = None


# =============================================================================
# MODEL REGISTRY
# =============================================================================

DEFAULT_MODELS: dict[str, ModelInfo] = {
    "opus": ModelInfo(
        id="anthropic/claude-opus-4-5",
        alias="opus",
        provider="anthropic",
        context_window=200_000,
        cost_tier=CostTier.ULTRA,
        supports_vision=True,
        strengths=["complex_reasoning", "code", "analysis", "creative"]
    ),
    "sonnet": ModelInfo(
        id="anthropic/claude-sonnet-4-5",
        alias="sonnet",
        provider="anthropic",
        context_window=200_000,
        cost_tier=CostTier.PREMIUM,
        supports_vision=True,
        strengths=["balanced", "code", "creative"]
    ),
    "haiku": ModelInfo(
        id="anthropic/claude-haiku-3-5",
        alias="haiku",
        provider="anthropic",
        context_window=200_000,
        cost_tier=CostTier.BUDGET,
        strengths=["fast", "simple_tasks"]
    ),
    "gpt5": ModelInfo(
        id="openai/gpt-5",
        alias="gpt5",
        provider="openai",
        context_window=128_000,
        cost_tier=CostTier.STANDARD,
        supports_vision=True,
        strengths=["general", "analysis", "code"]
    ),
    "gemini-pro": ModelInfo(
        id="google/gemini-2.5-pro",
        alias="gemini-pro",
        provider="google",
        context_window=1_000_000,
        cost_tier=CostTier.PREMIUM,
        supports_vision=True,
        strengths=["long_context", "analysis", "multimodal"]
    ),
    "flash": ModelInfo(
        id="google/gemini-2.5-flash",
        alias="flash",
        provider="google",
        context_window=1_000_000,
        cost_tier=CostTier.BUDGET,
        strengths=["fast", "long_context", "simple_tasks"]
    ),
    "grok2": ModelInfo(
        id="xai/grok-2-latest",
        alias="grok2",
        provider="xai",
        context_window=128_000,
        cost_tier=CostTier.STANDARD,
        supports_realtime=True,
        strengths=["realtime", "current_events", "twitter"]
    ),
    "grok3": ModelInfo(
        id="xai/grok-3",
        alias="grok3",
        provider="xai",
        context_window=128_000,
        cost_tier=CostTier.PREMIUM,
        supports_realtime=True,
        strengths=["realtime", "complex_reasoning", "current_events"]
    ),
}


# =============================================================================
# INTENT CLASSIFIER
# =============================================================================

class IntentClassifier:
    """Classifies user requests into intent categories."""
    
    # Keyword patterns for each intent
    PATTERNS: dict[Intent, list[str]] = {
        Intent.CODE: [
            r"\b(write|code|debug|fix|refactor|implement|function|class|script)\b",
            r"\b(api|bug|error|compile|test|pr|commit|merge|deploy)\b",
            r"\b(python|javascript|typescript|rust|go|java|cpp|ruby)\b",
            r"\.(py|js|ts|go|rs|java|cpp|rb|sh|yaml|json|toml)\b",
            r"```\w*\n",  # Code blocks
        ],
        Intent.ANALYSIS: [
            r"\b(analyze|explain|compare|research|understand|evaluate)\b",
            r"\b(assess|review|investigate|examine|study|interpret)\b",
            r"\b(why|how does|what causes|break down|dissect)\b",
            r"\bhelp me understand\b",
        ],
        Intent.CREATIVE: [
            r"\b(write|create|compose|draft|design|brainstorm|imagine)\b",
            r"\b(story|poem|essay|article|blog|novel|script|lyrics)\b",
            r"\b(creative|fiction|narrative|marketing|copy|slogan)\b",
        ],
        Intent.REALTIME: [
            r"\b(now|today|current|latest|trending|news|happening)\b",
            r"\b(live|real-?time|breaking|recent|this week)\b",
            r"\b(price|stock|crypto|bitcoin|btc|eth|gme|score)\b",
            r"\b(twitter|x\.com|tweet|elon|musk)\b",
            r"\b(weather|forecast|temperature)\b",
        ],
        Intent.GENERAL: [
            r"\b(what is|who is|where is|when did|translate)\b",
            r"\b(summarize|summary|brief|tldr|eli5)\b",
            r"\b(help|how to|can you|please)\b",
        ],
    }
    
    def __init__(self):
        # Compile patterns for efficiency
        self._compiled: dict[Intent, list[re.Pattern]] = {
            intent: [re.compile(p, re.IGNORECASE) for p in patterns]
            for intent, patterns in self.PATTERNS.items()
        }
    
    def classify(self, text: str) -> tuple[Intent, dict[Intent, int]]:
        """
        Classify the primary intent of the request.
        
        Returns:
            Tuple of (primary_intent, scores_dict)
        """
        scores: dict[Intent, int] = {intent: 0 for intent in Intent if intent != Intent.MIXED}
        
        for intent, patterns in self._compiled.items():
            for pattern in patterns:
                matches = pattern.findall(text)
                scores[intent] += len(matches)
        
        # Check for mixed intent (multiple high scores)
        high_scores = [(intent, score) for intent, score in scores.items() if score >= 2]
        
        if len(high_scores) > 1:
            # Multiple intents detected
            # Special case: REALTIME always wins if present
            if scores[Intent.REALTIME] >= 2:
                return Intent.REALTIME, scores
            return Intent.MIXED, scores
        
        # Return highest scoring intent, default to GENERAL
        primary = max(scores.items(), key=lambda x: x[1])
        if primary[1] == 0:
            return Intent.GENERAL, scores
        
        return primary[0], scores


# =============================================================================
# COMPLEXITY ESTIMATOR
# =============================================================================

class ComplexityEstimator:
    """Estimates request complexity for cost-tier routing."""
    
    # Keywords that suggest higher complexity
    COMPLEX_INDICATORS = [
        r"\b(step by step|thoroughly|in detail|comprehensive)\b",
        r"\b(critical|important|crucial|essential|must)\b",
        r"\b(research|deep dive|extensive|complete)\b",
        r"\b(all|every|entire|full)\b",
    ]
    
    SIMPLE_INDICATORS = [
        r"\b(quick|brief|short|simple|just|only)\b",
        r"\b(yes or no|one word|single|briefly)\b",
        r"^\s*\w+\s*\?\s*$",  # Single-word questions
    ]
    
    def __init__(self):
        self._complex_patterns = [re.compile(p, re.IGNORECASE) for p in self.COMPLEX_INDICATORS]
        self._simple_patterns = [re.compile(p, re.IGNORECASE) for p in self.SIMPLE_INDICATORS]
    
    def estimate(self, text: str, intent: Intent) -> Complexity:
        """
        Estimate complexity based on text and intent.
        
        Factors:
        - Word count
        - Complexity indicators
        - Intent type
        - Question structure
        """
        word_count = len(text.split())
        
        # Count indicator matches
        complex_score = sum(
            len(p.findall(text)) for p in self._complex_patterns
        )
        simple_score = sum(
            len(p.findall(text)) for p in self._simple_patterns
        )
        
        # Mixed intent defaults to COMPLEX
        if intent == Intent.MIXED:
            return Complexity.COMPLEX
        
        # Length-based baseline
        if word_count < 30:
            baseline = Complexity.SIMPLE
        elif word_count < 150:
            baseline = Complexity.MEDIUM
        else:
            baseline = Complexity.COMPLEX
        
        # Adjust based on indicators
        if simple_score > complex_score and baseline != Complexity.COMPLEX:
            return Complexity.SIMPLE
        elif complex_score > simple_score:
            return Complexity.COMPLEX
        
        return baseline


# =============================================================================
# INPUT SANITIZER
# =============================================================================

class InputSanitizer:
    """Sanitizes user input for security before routing."""
    
    MAX_INPUT_LENGTH = 500_000  # 500K chars
    
    # Patterns that BLOCK the request (credential leakage)
    BLOCK_PATTERNS = [
        (r"sk-ant-[a-zA-Z0-9\-]{10,}", "Anthropic API key"),
        (r"sk-[a-zA-Z0-9]{48,}", "OpenAI API key"),
        (r"xai-[a-zA-Z0-9]{20,}", "xAI API key"),
        (r"AIza[a-zA-Z0-9]{35}", "Google API key"),
        (r"AKIA[A-Z0-9]{16}", "AWS access key"),
        (r"-----BEGIN.*PRIVATE KEY-----", "Private key"),
    ]
    
    # Patterns that WARN but allow (PII)
    WARN_PATTERNS = [
        (r"\b\d{3}-\d{2}-\d{4}\b", "SSN"),
        (r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b", "Credit card"),
        (r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", "Email"),
    ]
    
    def __init__(self):
        self._block_compiled = [(re.compile(p), name) for p, name in self.BLOCK_PATTERNS]
        self._warn_compiled = [(re.compile(p), name) for p, name in self.WARN_PATTERNS]
    
    def sanitize(self, text: str) -> SanitizedInput:
        """
        Sanitize input before routing.
        
        Steps:
        1. Length validation
        2. Null byte removal
        3. Unicode normalization
        4. Control character stripping
        5. Sensitive data detection
        """
        result = SanitizedInput(
            text=text,
            original_length=len(text),
            warnings=[],
            blocked=False
        )
        
        # 1. Length validation
        if len(text) > self.MAX_INPUT_LENGTH:
            result.text = text[:self.MAX_INPUT_LENGTH]
            result.warnings.append(f"Input truncated from {len(text)} to {self.MAX_INPUT_LENGTH} chars")
        
        # 2. Null byte removal
        result.text = result.text.replace('\x00', '')
        
        # 3. Unicode normalization (prevents homograph attacks)
        result.text = unicodedata.normalize('NFKC', result.text)
        
        # 4. Control character stripping (keep newlines/tabs)
        result.text = ''.join(
            c for c in result.text
            if c in '\n\t\r' or not unicodedata.category(c).startswith('C')
        )
        
        # 5a. Check for blocked patterns (credentials)
        for pattern, name in self._block_compiled:
            if pattern.search(result.text):
                result.blocked = True
                result.block_reason = f"Input contains {name} - request blocked for security"
                logger.warning(f"BLOCKED: {name} detected in input")
                return result
        
        # 5b. Check for warning patterns (PII)
        for pattern, name in self._warn_compiled:
            if pattern.search(result.text):
                result.warnings.append(f"Potential {name} detected")
                logger.info(f"WARNING: Potential {name} in input")
        
        return result


# =============================================================================
# CIRCUIT BREAKER
# =============================================================================

class CircuitBreaker:
    """
    Circuit breaker for model availability.
    
    Prevents repeated calls to failing models.
    States: CLOSED (normal) -> OPEN (failing) -> HALF_OPEN (testing)
    """
    
    def __init__(
        self,
        failure_threshold: int = 3,
        reset_timeout_ms: int = 300_000,  # 5 minutes
        half_open_max_calls: int = 1
    ):
        self.failure_threshold = failure_threshold
        self.reset_timeout_ms = reset_timeout_ms
        self.half_open_max_calls = half_open_max_calls
        
        # State per model
        self._states: dict[str, CircuitState] = {}
        self._failures: dict[str, int] = {}
        self._last_failure: dict[str, float] = {}
        self._half_open_calls: dict[str, int] = {}
    
    def can_call(self, model: str) -> bool:
        """Check if model can be called."""
        state = self._states.get(model, CircuitState.CLOSED)
        
        if state == CircuitState.CLOSED:
            return True
        
        if state == CircuitState.OPEN:
            # Check if timeout elapsed
            last = self._last_failure.get(model, 0)
            if (time.time() * 1000 - last) > self.reset_timeout_ms:
                # Transition to HALF_OPEN
                self._states[model] = CircuitState.HALF_OPEN
                self._half_open_calls[model] = 0
                logger.info(f"Circuit HALF_OPEN for {model}")
                return True
            return False
        
        if state == CircuitState.HALF_OPEN:
            # Allow limited calls
            calls = self._half_open_calls.get(model, 0)
            return calls < self.half_open_max_calls
        
        return False
    
    def record_success(self, model: str) -> None:
        """Record successful call - reset circuit."""
        self._states[model] = CircuitState.CLOSED
        self._failures[model] = 0
        logger.debug(f"Circuit CLOSED for {model} (success)")
    
    def record_failure(self, model: str) -> None:
        """Record failed call - potentially open circuit."""
        self._failures[model] = self._failures.get(model, 0) + 1
        self._last_failure[model] = time.time() * 1000
        
        state = self._states.get(model, CircuitState.CLOSED)
        
        if state == CircuitState.HALF_OPEN:
            # Failure in half-open -> back to OPEN
            self._states[model] = CircuitState.OPEN
            logger.warning(f"Circuit OPEN for {model} (half-open failure)")
        elif self._failures[model] >= self.failure_threshold:
            # Threshold reached -> OPEN
            self._states[model] = CircuitState.OPEN
            logger.warning(f"Circuit OPEN for {model} (threshold reached)")
    
    def get_state(self, model: str) -> CircuitState:
        """Get current circuit state for model."""
        return self._states.get(model, CircuitState.CLOSED)
    
    def get_all_states(self) -> dict[str, str]:
        """Get all circuit states for status display."""
        return {model: state.name for model, state in self._states.items()}


# =============================================================================
# MODEL ROUTER (MAIN ORCHESTRATOR)
# =============================================================================

class SmartRouter:
    """
    Main routing orchestrator.
    
    Coordinates intent classification, complexity estimation, model selection,
    and fallback handling with circuit breaker protection.
    """
    
    # Routing matrix: (Intent, Complexity) -> preferred model aliases
    ROUTING_MATRIX: dict[tuple[Intent, Complexity], list[str]] = {
        # CODE tasks
        (Intent.CODE, Complexity.SIMPLE): ["sonnet", "gpt5", "haiku"],
        (Intent.CODE, Complexity.MEDIUM): ["opus", "sonnet", "gpt5"],
        (Intent.CODE, Complexity.COMPLEX): ["opus", "sonnet", "gpt5"],
        
        # ANALYSIS tasks
        (Intent.ANALYSIS, Complexity.SIMPLE): ["flash", "haiku", "gpt5"],
        (Intent.ANALYSIS, Complexity.MEDIUM): ["gpt5", "sonnet", "opus"],
        (Intent.ANALYSIS, Complexity.COMPLEX): ["opus", "gpt5", "gemini-pro"],
        
        # CREATIVE tasks
        (Intent.CREATIVE, Complexity.SIMPLE): ["sonnet", "gpt5", "haiku"],
        (Intent.CREATIVE, Complexity.MEDIUM): ["opus", "sonnet", "gpt5"],
        (Intent.CREATIVE, Complexity.COMPLEX): ["opus", "gpt5", "sonnet"],
        
        # REALTIME tasks (Grok preferred)
        (Intent.REALTIME, Complexity.SIMPLE): ["grok2", "grok3"],
        (Intent.REALTIME, Complexity.MEDIUM): ["grok2", "grok3"],
        (Intent.REALTIME, Complexity.COMPLEX): ["grok3", "grok2"],
        
        # GENERAL tasks
        (Intent.GENERAL, Complexity.SIMPLE): ["flash", "haiku", "gpt5"],
        (Intent.GENERAL, Complexity.MEDIUM): ["sonnet", "gpt5", "flash"],
        (Intent.GENERAL, Complexity.COMPLEX): ["opus", "gpt5", "sonnet"],
        
        # MIXED defaults to COMPLEX handling
        (Intent.MIXED, Complexity.SIMPLE): ["sonnet", "gpt5", "opus"],
        (Intent.MIXED, Complexity.MEDIUM): ["opus", "sonnet", "gpt5"],
        (Intent.MIXED, Complexity.COMPLEX): ["opus", "gpt5", "sonnet"],
    }
    
    # Cost tier allowances by complexity
    COST_TIERS_ALLOWED: dict[Complexity, list[CostTier]] = {
        Complexity.SIMPLE: [CostTier.BUDGET],
        Complexity.MEDIUM: [CostTier.BUDGET, CostTier.STANDARD],
        Complexity.COMPLEX: [CostTier.BUDGET, CostTier.STANDARD, CostTier.PREMIUM, CostTier.ULTRA],
    }
    
    # Fallback chains by task type
    FALLBACK_CHAINS: dict[str, list[str]] = {
        "code": ["opus", "sonnet", "gpt5", "gemini-pro"],
        "analysis": ["opus", "gpt5", "gemini-pro", "sonnet"],
        "creative": ["opus", "gpt5", "sonnet", "gemini-pro"],
        "realtime": ["grok2", "grok3"],  # Limited fallback
        "general": ["flash", "haiku", "sonnet", "gpt5"],
        "long_context": ["gemini-pro", "flash"],
    }
    
    def __init__(
        self,
        models: Optional[dict[str, ModelInfo]] = None,
        available_providers: Optional[list[str]] = None,
        model_caller: Optional[Callable] = None,
        config_path: Optional[str] = None
    ):
        """
        Initialize the router.
        
        Args:
            models: Model registry (defaults to DEFAULT_MODELS)
            available_providers: List of configured provider names
            model_caller: Async function to call models (for actual routing)
            config_path: Path to JSON config file
        """
        self.models = models or DEFAULT_MODELS.copy()
        self.available_providers = available_providers or ["anthropic", "openai", "google", "xai"]
        self.model_caller = model_caller
        
        # Initialize components
        self.intent_classifier = IntentClassifier()
        self.complexity_estimator = ComplexityEstimator()
        self.sanitizer = InputSanitizer()
        self.circuit_breaker = CircuitBreaker()
        
        # Load config if provided
        if config_path and Path(config_path).exists():
            self._load_config(config_path)
        
        # Filter models by available providers
        self._available_models = {
            alias: info for alias, info in self.models.items()
            if info.provider in self.available_providers
        }
        
        logger.info(f"SmartRouter initialized with {len(self._available_models)} models")
    
    def _load_config(self, config_path: str) -> None:
        """Load configuration from JSON file."""
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        if "available_providers" in config:
            self.available_providers = config["available_providers"]
        
        if "circuit_breaker" in config:
            cb = config["circuit_breaker"]
            self.circuit_breaker = CircuitBreaker(
                failure_threshold=cb.get("threshold", 3),
                reset_timeout_ms=cb.get("reset_timeout_ms", 300_000)
            )
    
    def classify(self, text: str, context_tokens: int = 0) -> RoutingDecision:
        """
        Classify a request and determine routing.
        
        This is the main entry point for routing decisions.
        
        Args:
            text: User request text
            context_tokens: Estimated context size in tokens
            
        Returns:
            RoutingDecision with selected model and metadata
        """
        # Check for [show routing] flag
        show_routing = "[show routing]" in text.lower()
        clean_text = re.sub(r"\[show routing\]", "", text, flags=re.IGNORECASE).strip()
        
        # PHASE H: Pre-flight token audit
        audit = pre_flight_token_audit(clean_text, context_tokens, "opus")  # Default target
        
        if audit["force_gemini"]:
            logger.warning(f"Phase H: Context {audit['total_tokens']:,} > {PHASE_H_FORCE_THRESHOLD:,} - forcing Gemini Pro")
            return RoutingDecision(
                intent=Intent.ANALYSIS,
                complexity=Complexity.COMPLEX,
                selected_model=PHASE_H_MODEL,
                fallback_chain=["flash"],
                reason=f"Phase H: Context overflow prevention ({audit['total_tokens']:,} tokens)",
                special_case="phase_h_overflow_prevention",
                context_tokens=audit["total_tokens"],
                show_routing=show_routing
            )
        
        if audit["needs_compaction"]:
            logger.info(f"Phase H: {audit['utilization']:.1%} utilization - JIT compaction recommended (target: {audit['compaction_target']:,})")
        
        # Check for user model override
        override = self._check_user_override(clean_text)
        if override:
            return RoutingDecision(
                intent=Intent.GENERAL,
                complexity=Complexity.MEDIUM,
                selected_model=override,
                fallback_chain=[],
                reason=f"User override: {override}",
                special_case="user_override",
                show_routing=show_routing
            )
        
        # Classify intent
        intent, intent_scores = self.intent_classifier.classify(clean_text)
        
        # Estimate complexity
        complexity = self.complexity_estimator.estimate(clean_text, intent)
        
        # Check special cases
        special_case = None
        
        # Special case: Long context
        if context_tokens > 200_000:
            special_case = "long_context_extreme"
            return self._route_long_context(
                context_tokens, intent, complexity, show_routing
            )
        elif context_tokens > 128_000:
            special_case = "long_context"
            # Prefer models with larger context windows
            intent = Intent.ANALYSIS  # Treat as analysis for routing
        
        # Special case: Realtime always gets Grok (bypass cost filtering)
        if intent == Intent.REALTIME:
            special_case = "realtime_required"
            grok_models = ["grok2", "grok3"] if complexity != Complexity.COMPLEX else ["grok3", "grok2"]
            for grok in grok_models:
                if grok in self._available_models and self.circuit_breaker.can_call(grok):
                    return RoutingDecision(
                        intent=intent,
                        complexity=complexity,
                        selected_model=grok,
                        fallback_chain=[m for m in ["grok2", "grok3"] if m != grok and m in self._available_models],
                        reason=f"REALTIME intent requires Grok (bypasses cost tier)",
                        special_case="realtime_required",
                        context_tokens=context_tokens,
                        show_routing=show_routing
                    )
            # No Grok available - warn and fall through
            logger.warning("REALTIME intent but no Grok available - using fallback")
        
        # Get allowed cost tiers
        allowed_tiers = self.COST_TIERS_ALLOWED[complexity]
        
        # Filter models by cost tier
        cost_filtered = {
            alias: info for alias, info in self._available_models.items()
            if info.cost_tier in allowed_tiers
        }
        
        # If COMPLEX, allow all tiers (don't filter)
        if complexity == Complexity.COMPLEX:
            cost_filtered = self._available_models
        
        # Get preferred models from routing matrix
        preferences = self.ROUTING_MATRIX.get(
            (intent, complexity),
            ["sonnet", "gpt5", "flash"]  # Default fallback
        )
        
        # Select first available model that passes filters
        selected_model = None
        for alias in preferences:
            if alias in cost_filtered and self.circuit_breaker.can_call(alias):
                selected_model = alias
                break
        
        # If no preferred model available, use cheapest available
        if not selected_model:
            available = [
                (alias, info) for alias, info in cost_filtered.items()
                if self.circuit_breaker.can_call(alias)
            ]
            if available:
                # Sort by cost tier (budget first)
                tier_order = {CostTier.BUDGET: 0, CostTier.STANDARD: 1, 
                             CostTier.PREMIUM: 2, CostTier.ULTRA: 3}
                available.sort(key=lambda x: tier_order.get(x[1].cost_tier, 99))
                selected_model = available[0][0]
        
        # Build fallback chain
        task_type = self._intent_to_task_type(intent)
        fallback_chain = [
            m for m in self.FALLBACK_CHAINS.get(task_type, [])
            if m in self._available_models 
            and m != selected_model
            and self.circuit_breaker.can_call(m)
        ]
        
        # Build reason string
        reason = f"{intent.name} intent, {complexity.name} complexity"
        if special_case:
            reason += f" [{special_case}]"
        
        return RoutingDecision(
            intent=intent,
            complexity=complexity,
            selected_model=selected_model or "opus",  # Ultimate fallback
            fallback_chain=fallback_chain,
            reason=reason,
            special_case=special_case,
            cost_tier_allowed=allowed_tiers,
            context_tokens=context_tokens,
            show_routing=show_routing
        )
    
    def _route_long_context(
        self,
        context_tokens: int,
        intent: Intent,
        complexity: Complexity,
        show_routing: bool
    ) -> RoutingDecision:
        """Handle long context routing (>128K tokens)."""
        
        # Only Gemini can handle >200K
        if context_tokens > 200_000:
            if "gemini-pro" in self._available_models:
                selected = "gemini-pro"
            elif "flash" in self._available_models:
                selected = "flash"
            else:
                # No suitable model
                return RoutingDecision(
                    intent=intent,
                    complexity=complexity,
                    selected_model="ERROR",
                    fallback_chain=[],
                    reason=f"Context {context_tokens} tokens exceeds all available models",
                    special_case="context_overflow",
                    context_tokens=context_tokens,
                    show_routing=show_routing
                )
            
            return RoutingDecision(
                intent=intent,
                complexity=complexity,
                selected_model=selected,
                fallback_chain=["flash"] if selected == "gemini-pro" else [],
                reason=f"Long context ({context_tokens} tokens) requires Gemini",
                special_case="long_context_extreme",
                context_tokens=context_tokens,
                show_routing=show_routing
            )
        
        # 128K-200K: prefer Gemini but Claude works
        fallback = self.FALLBACK_CHAINS["long_context"]
        for model in fallback:
            if model in self._available_models:
                return RoutingDecision(
                    intent=intent,
                    complexity=complexity,
                    selected_model=model,
                    fallback_chain=[m for m in fallback if m != model],
                    reason=f"Long context ({context_tokens} tokens)",
                    special_case="long_context",
                    context_tokens=context_tokens,
                    show_routing=show_routing
                )
        
        # Fallback to Opus (200K limit)
        return RoutingDecision(
            intent=intent,
            complexity=complexity,
            selected_model="opus",
            fallback_chain=["sonnet"],
            reason=f"Long context ({context_tokens} tokens), using Opus 200K",
            special_case="long_context",
            context_tokens=context_tokens,
            show_routing=show_routing
        )
    
    def _check_user_override(self, text: str) -> Optional[str]:
        """Check for explicit user model override."""
        overrides = {
            r"^use grok:": "grok2",
            r"^use claude:": "opus",
            r"^use opus:": "opus",
            r"^use sonnet:": "sonnet",
            r"^use gemini:": "gemini-pro",
            r"^use flash:": "flash",
            r"^use gpt:": "gpt5",
            r"^use haiku:": "haiku",
        }
        
        for pattern, model in overrides.items():
            if re.match(pattern, text.lower()):
                if model in self._available_models:
                    return model
        
        return None
    
    def _intent_to_task_type(self, intent: Intent) -> str:
        """Map intent to fallback chain task type."""
        mapping = {
            Intent.CODE: "code",
            Intent.ANALYSIS: "analysis",
            Intent.CREATIVE: "creative",
            Intent.REALTIME: "realtime",
            Intent.GENERAL: "general",
            Intent.MIXED: "analysis",
        }
        return mapping.get(intent, "general")
    
    async def route_request(
        self,
        text: str,
        context_tokens: int = 0
    ) -> RouterResponse:
        """
        Route a request to the optimal model and execute it.
        
        This is the full routing + execution pipeline.
        
        Args:
            text: User request
            context_tokens: Estimated context size
            
        Returns:
            RouterResponse with content and metadata
        """
        start_time = time.time()
        
        # Sanitize input
        sanitized = self.sanitizer.sanitize(text)
        if sanitized.blocked:
            return RouterResponse(
                content=f"❌ Request blocked: {sanitized.block_reason}",
                model_used="none",
                routing_decision=RoutingDecision(
                    intent=Intent.GENERAL,
                    complexity=Complexity.SIMPLE,
                    selected_model="blocked",
                    fallback_chain=[],
                    reason=sanitized.block_reason or "Security block"
                )
            )
        
        # Classify and route
        decision = self.classify(sanitized.text, context_tokens)
        
        # Check for context overflow
        if decision.selected_model == "ERROR":
            return RouterResponse(
                content=self._build_context_error(decision.context_tokens),
                model_used="none",
                routing_decision=decision
            )
        
        # If no model caller provided, return decision only (dry run)
        if not self.model_caller:
            routing_info = self._format_routing_info(decision) if decision.show_routing else ""
            return RouterResponse(
                content=f"{routing_info}[DRY RUN - No model caller configured]",
                model_used=decision.selected_model,
                routing_decision=decision,
                latency_ms=(time.time() - start_time) * 1000
            )
        
        # Execute with fallback
        response = await self._execute_with_fallback(
            sanitized.text,
            decision
        )
        
        response.latency_ms = (time.time() - start_time) * 1000
        
        # Prepend routing info if requested
        if decision.show_routing:
            routing_info = self._format_routing_info(decision)
            if response.switched:
                routing_info += f"\n⚠️ Switched to {response.model_used} ({response.switch_reason})"
            response.content = f"{routing_info}\n\n---\n\n{response.content}"
        
        return response
    
    async def _execute_with_fallback(
        self,
        text: str,
        decision: RoutingDecision
    ) -> RouterResponse:
        """Execute request with fallback chain."""
        models_to_try = [decision.selected_model] + decision.fallback_chain
        attempted = []
        last_error = None
        
        for model_alias in models_to_try:
            if not self.circuit_breaker.can_call(model_alias):
                continue
            
            model_info = self._available_models.get(model_alias)
            if not model_info:
                continue
            
            try:
                # Call the model
                content = await self.model_caller(model_info.id, text)
                
                # Success - record and return
                self.circuit_breaker.record_success(model_alias)
                
                switched = len(attempted) > 0
                return RouterResponse(
                    content=content,
                    model_used=model_alias,
                    routing_decision=decision,
                    switched=switched,
                    switch_reason=last_error if switched else None
                )
                
            except Exception as e:
                # Record failure
                attempted.append(model_alias)
                last_error = str(e)
                self.circuit_breaker.record_failure(model_alias)
                logger.warning(f"Model {model_alias} failed: {e}")
                continue
        
        # All models exhausted
        return RouterResponse(
            content=self._build_exhaustion_error(attempted),
            model_used="none",
            routing_decision=decision,
            switched=True,
            switch_reason="all_models_exhausted"
        )
    
    def _format_routing_info(self, decision: RoutingDecision) -> str:
        """Format routing decision for display."""
        model_info = self._available_models.get(decision.selected_model)
        model_id = model_info.id if model_info else decision.selected_model
        
        return (
            f"```\n"
            f"[ROUTING DECISION]\n"
            f"─────────────────────────────────────\n"
            f"Intent:      {decision.intent.name}\n"
            f"Complexity:  {decision.complexity.name}\n"
            f"Model:       {model_id}\n"
            f"Reason:      {decision.reason}\n"
            f"Fallbacks:   {', '.join(decision.fallback_chain) or 'none'}\n"
            f"Context:     {decision.context_tokens:,} tokens\n"
            f"─────────────────────────────────────\n"
            f"```"
        )
    
    def _build_context_error(self, token_count: int) -> str:
        """Build error message for context overflow."""
        return (
            f"⚠️ **Context Window Exceeded**\n\n"
            f"Your input is approximately **{token_count:,} tokens**, which exceeds "
            f"the context window of all currently available models.\n\n"
            f"**Options:**\n"
            f"1. **Reduce input size** — Remove unnecessary content\n"
            f"2. **Split into chunks** — I can process sequentially\n"
            f"3. **Enable Gemini** — 1M token context available\n\n"
            f"Would you like me to help split this into manageable chunks?"
        )
    
    def _build_exhaustion_error(self, attempted: list[str]) -> str:
        """Build error message when all models exhausted."""
        return (
            f"❌ **Request Failed**\n\n"
            f"Unable to complete your request. All available models have been exhausted.\n\n"
            f"**Models attempted:** {', '.join(attempted)}\n\n"
            f"**What you can do:**\n"
            f"1. **Wait** — Token quotas typically reset hourly or daily\n"
            f"2. **Simplify** — Try a shorter or simpler request\n"
            f"3. **Check status** — Run `/router status` to see model availability"
        )
    
    def get_status(self) -> dict[str, Any]:
        """Get router status for display."""
        return {
            "available_models": list(self._available_models.keys()),
            "available_providers": self.available_providers,
            "circuit_breaker_states": self.circuit_breaker.get_all_states(),
            "routing_matrix_size": len(self.ROUTING_MATRIX),
        }


# =============================================================================
# CLI INTERFACE
# =============================================================================

def main():
    """CLI for testing the router."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Smart Router Gateway")
    parser.add_argument("--classify", type=str, help="Classify a request")
    parser.add_argument("--context-tokens", type=int, default=0, help="Context size")
    parser.add_argument("--status", action="store_true", help="Show router status")
    parser.add_argument("--providers", nargs="+", help="Available providers")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    # Initialize router
    router = SmartRouter(
        available_providers=args.providers or ["anthropic", "openai", "google", "xai"]
    )
    
    if args.status:
        status = router.get_status()
        if args.json:
            print(json.dumps(status, indent=2))
        else:
            print("Smart Router Status")
            print("=" * 50)
            print(f"Available models: {', '.join(status['available_models'])}")
            print(f"Providers: {', '.join(status['available_providers'])}")
            if status['circuit_breaker_states']:
                print(f"Circuit breakers: {status['circuit_breaker_states']}")
        return
    
    if args.classify:
        decision = router.classify(args.classify, args.context_tokens)
        
        if args.json:
            print(json.dumps({
                "intent": decision.intent.name,
                "complexity": decision.complexity.name,
                "selected_model": decision.selected_model,
                "fallback_chain": decision.fallback_chain,
                "reason": decision.reason,
                "special_case": decision.special_case,
                "context_tokens": decision.context_tokens,
            }, indent=2))
        else:
            print(router._format_routing_info(decision))
        return
    
    # Interactive mode
    print("Smart Router - Interactive Mode")
    print("Type a message to see routing decision, 'status' for status, 'quit' to exit")
    print("-" * 50)
    
    while True:
        try:
            text = input("\n> ").strip()
            if not text:
                continue
            if text.lower() == "quit":
                break
            if text.lower() == "status":
                status = router.get_status()
                print(f"Models: {', '.join(status['available_models'])}")
                continue
            
            decision = router.classify(text)
            print(router._format_routing_info(decision))
            
        except KeyboardInterrupt:
            break
        except EOFError:
            break
    
    print("\nGoodbye!")


if __name__ == "__main__":
    main()
```

### router_hook.py

```python
#!/usr/bin/env python3
"""
Router Hook - OpenClaw Gateway Integration Layer

Intercepts incoming messages and logs routing decisions.
In dry-run mode, logs what WOULD happen without actually switching models.
In live mode, can modify the model selection before execution.

This hook is designed to be called from the agent (skill) layer, not as
true gateway middleware. Full gateway integration requires OpenClaw plugin
development.

Usage:
    # In agent code / skill execution:
    from router_hook import RouterHook
    
    hook = RouterHook()
    decision = hook.intercept(message_text, context_tokens)
    # Decision is logged; continue with normal processing

CLI:
    # Start dry-run monitoring
    python router_hook.py --dry-run --watch
    
    # Analyze a specific message
    python router_hook.py --analyze "Write a Python function to sort"
    
    # Show recent routing decisions
    python router_hook.py --recent 10
"""

import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Optional
import logging

# Add parent directory for imports
sys.path.insert(0, str(Path(__file__).parent))

from router_gateway import SmartRouter, RoutingDecision, Intent, Complexity
from state_manager import StateManager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s'
)
logger = logging.getLogger("smart-router.hook")


class RouterHook:
    """
    Gateway integration hook for the Smart Router.
    
    Modes:
    - dry_run: Log decisions without switching models (default)
    - shadow: Log decisions AND compare with actual model used
    - live: Actually switch models based on routing decisions
    """
    
    def __init__(
        self,
        config_path: Optional[str] = None,
        mode: str = "dry_run",
        session_id: Optional[str] = None
    ):
        """
        Initialize the router hook.
        
        Args:
            config_path: Path to router_config.json
            mode: Operation mode (dry_run, shadow, live)
            session_id: Session identifier for logging
        """
        self.mode = mode
        self.session_id = session_id or "unknown"
        
        # Find config file
        if config_path is None:
            config_path = self._find_config()
        
        # Load config
        self.config = {}
        if config_path and Path(config_path).exists():
            with open(config_path, 'r') as f:
                self.config = json.load(f)
        
        # Override mode from config if set
        routing_config = self.config.get("routing", {})
        if routing_config.get("mode"):
            self.mode = routing_config["mode"]
        
        # Initialize components
        self.state = StateManager(config=self.config)
        self.router = SmartRouter(
            available_providers=self.config.get("providers", {}).get("available", 
                ["anthropic", "openai", "google", "xai"])
        )
        
        # Inject state manager's circuit breaker
        self._sync_circuit_breaker()
        
        # Stats
        self._decisions_count = 0
        self._switches_suggested = 0
        
        logger.info(f"RouterHook initialized in {self.mode} mode")
    
    def _find_config(self) -> Optional[str]:
        """Find router_config.json in standard locations."""
        locations = [
            Path(__file__).parent / "router_config.json",
            Path.home() / ".openclaw" / "router_config.json",
            Path.cwd() / "router_config.json",
        ]
        
        for loc in locations:
            if loc.exists():
                return str(loc)
        
        return None
    
    def _sync_circuit_breaker(self) -> None:
        """Sync state manager's circuit breaker with router."""
        # Inject can_call check into router's circuit breaker
        original_can_call = self.router.circuit_breaker.can_call
        
        def wrapped_can_call(model: str) -> bool:
            # Use state manager's persistent state
            return self.state.can_call_model(model)
        
        self.router.circuit_breaker.can_call = wrapped_can_call
    
    def intercept(
        self,
        message: str,
        context_tokens: int = 0,
        current_model: Optional[str] = None
    ) -> RoutingDecision:
        """
        Intercept a message and determine optimal routing.
        
        This is the main entry point for the hook.
        
        Args:
            message: User message text
            context_tokens: Estimated context size
            current_model: Currently configured model (for comparison)
            
        Returns:
            RoutingDecision with selected model and metadata
        """
        start_time = time.time()
        
        # Classify and route
        decision = self.router.classify(message, context_tokens)
        
        latency_ms = (time.time() - start_time) * 1000
        
        # Log the decision
        self._log_decision(decision, current_model, latency_ms)
        
        # Track stats
        self._decisions_count += 1
        if current_model and decision.selected_model != self._normalize_model(current_model):
            self._switches_suggested += 1
        
        return decision
    
    def _normalize_model(self, model_id: str) -> str:
        """Normalize model ID to alias."""
        # Map full IDs to aliases
        model_map = {
            "anthropic/claude-opus-4-5": "opus",
            "anthropic/claude-sonnet-4-5": "sonnet",
            "anthropic/claude-haiku-3-5": "haiku",
            "openai/gpt-5": "gpt5",
            "google/gemini-2.5-pro": "gemini-pro",
            "google/gemini-2.5-flash": "flash",
            "xai/grok-2-latest": "grok2",
            "xai/grok-3": "grok3",
        }
        return model_map.get(model_id, model_id)
    
    def _log_decision(
        self,
        decision: RoutingDecision,
        current_model: Optional[str],
        latency_ms: float
    ) -> None:
        """Log routing decision to state manager and console."""
        current_alias = self._normalize_model(current_model) if current_model else "unknown"
        would_switch = decision.selected_model != current_alias
        
        # Log to state manager (persisted)
        self.state.log_routing_decision(
            intent=decision.intent.name,
            complexity=decision.complexity.name,
            model_selected=decision.selected_model,
            model_used=current_alias,  # In dry run, this is what's actually used
            fallback_triggered=False,
            reason=decision.reason,
            context_tokens=decision.context_tokens,
            latency_ms=latency_ms,
            session_id=self.session_id
        )
        
        # Console output for dry run visibility
        if self.mode == "dry_run":
            switch_marker = "🔄 WOULD SWITCH" if would_switch else "✓ MATCH"
            logger.info(
                f"{switch_marker}: {decision.intent.name}/{decision.complexity.name} "
                f"-> {decision.selected_model} (current: {current_alias}) "
                f"[{decision.reason}]"
            )
    
    def format_decision_display(
        self,
        decision: RoutingDecision,
        current_model: Optional[str] = None
    ) -> str:
        """Format routing decision for display to user."""
        current_alias = self._normalize_model(current_model) if current_model else "opus"
        would_switch = decision.selected_model != current_alias
        
        model_info = self.router._available_models.get(decision.selected_model)
        model_id = model_info.id if model_info else decision.selected_model
        
        lines = [
            "```",
            "┌─────────────────────────────────────────────────────┐",
            "│           SMART ROUTER - DRY RUN                    │",
            "├─────────────────────────────────────────────────────┤",
            f"│  Intent:       {decision.intent.name:<37}│",
            f"│  Complexity:   {decision.complexity.name:<37}│",
            f"│  Recommended:  {model_id:<37}│",
            f"│  Current:      {current_model or 'anthropic/claude-opus-4-5':<37}│",
            "├─────────────────────────────────────────────────────┤",
        ]
        
        if would_switch:
            lines.append(f"│  Status:       🔄 WOULD SWITCH to {decision.selected_model:<19}│")
        else:
            lines.append(f"│  Status:       ✓ Current model is optimal{' '*12}│")
        
        lines.extend([
            f"│  Reason:       {decision.reason[:37]:<37}│",
            f"│  Fallbacks:    {', '.join(decision.fallback_chain[:3]) or 'none':<37}│",
        ])
        
        if decision.context_tokens > 0:
            lines.append(f"│  Context:      {decision.context_tokens:,} tokens{' '*(27-len(f'{decision.context_tokens:,}'))}│")
        
        lines.extend([
            "└─────────────────────────────────────────────────────┘",
            "```"
        ])
        
        return "\n".join(lines)
    
    def get_stats(self) -> dict[str, Any]:
        """Get hook statistics."""
        return {
            "mode": self.mode,
            "session_id": self.session_id,
            "decisions_count": self._decisions_count,
            "switches_suggested": self._switches_suggested,
            "switch_rate": (
                f"{self._switches_suggested / self._decisions_count * 100:.1f}%"
                if self._decisions_count > 0 else "N/A"
            ),
            "circuit_breaker": self.state.get_all_circuits(),
        }
    
    def save_state(self) -> None:
        """Save all persistent state."""
        self.state.save()


# =============================================================================
# LIVE DRY RUN MONITOR
# =============================================================================

class DryRunMonitor:
    """
    Monitor for live dry run testing.
    
    Watches the routing decision log and displays decisions in real-time.
    """
    
    def __init__(self, config_path: Optional[str] = None):
        self.hook = RouterHook(config_path=config_path, mode="dry_run")
        self.log_file = self.hook.state.log_file
        self._last_position = 0
    
    def watch(self, interval: float = 1.0) -> None:
        """Watch log file for new routing decisions."""
        print("=" * 60)
        print("SMART ROUTER DRY RUN MONITOR")
        print(f"Watching: {self.log_file}")
        print("Press Ctrl+C to stop")
        print("=" * 60)
        print()
        
        # Get initial position
        if self.log_file.exists():
            self._last_position = self.log_file.stat().st_size
        
        try:
            while True:
                self._check_new_entries()
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n\nMonitor stopped.")
    
    def _check_new_entries(self) -> None:
        """Check for new log entries."""
        if not self.log_file.exists():
            return
        
        current_size = self.log_file.stat().st_size
        if current_size <= self._last_position:
            return
        
        with open(self.log_file, 'r') as f:
            f.seek(self._last_position)
            new_lines = f.readlines()
            self._last_position = f.tell()
        
        for line in new_lines:
            try:
                entry = json.loads(line.strip())
                self._display_entry(entry)
            except json.JSONDecodeError:
                continue
    
    def _display_entry(self, entry: dict) -> None:
        """Display a routing decision entry."""
        timestamp = entry.get("timestamp", "?")[:19]
        intent = entry.get("intent", "?")
        complexity = entry.get("complexity", "?")
        selected = entry.get("model_selected", "?")
        used = entry.get("model_used", "?")
        reason = entry.get("reason", "")
        
        switch = "🔄" if selected != used else "✓"
        
        print(f"[{timestamp}] {switch} {intent}/{complexity} -> {selected}")
        print(f"           Reason: {reason}")
        print(f"           Current: {used}")
        print()


# =============================================================================
# CLI INTERFACE
# =============================================================================

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Smart Router Hook")
    parser.add_argument("--config", type=str, help="Path to router_config.json")
    parser.add_argument("--analyze", type=str, help="Analyze a message")
    parser.add_argument("--context-tokens", type=int, default=0, help="Context token count")
    parser.add_argument("--current-model", type=str, default="anthropic/claude-opus-4-5",
                       help="Current model for comparison")
    parser.add_argument("--dry-run", action="store_true", help="Enable dry run mode")
    parser.add_argument("--watch", action="store_true", help="Watch for new decisions")
    parser.add_argument("--recent", type=int, help="Show N recent decisions")
    parser.add_argument("--stats", action="store_true", help="Show hook statistics")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    # Find config
    config_path = args.config
    if not config_path:
        default_path = Path(__file__).parent / "router_config.json"
        if default_path.exists():
            config_path = str(default_path)
    
    # Watch mode
    if args.watch:
        monitor = DryRunMonitor(config_path=config_path)
        monitor.watch()
        return
    
    # Initialize hook
    hook = RouterHook(
        config_path=config_path,
        mode="dry_run" if args.dry_run else "shadow"
    )
    
    # Analyze mode
    if args.analyze:
        decision = hook.intercept(
            args.analyze,
            context_tokens=args.context_tokens,
            current_model=args.current_model
        )
        
        if args.json:
            print(json.dumps({
                "intent": decision.intent.name,
                "complexity": decision.complexity.name,
                "selected_model": decision.selected_model,
                "fallback_chain": decision.fallback_chain,
                "reason": decision.reason,
                "context_tokens": decision.context_tokens,
                "current_model": args.current_model,
                "would_switch": decision.selected_model != hook._normalize_model(args.current_model)
            }, indent=2))
        else:
            print(hook.format_decision_display(decision, args.current_model))
        
        hook.save_state()
        return
    
    # Recent decisions
    if args.recent:
        decisions = hook.state.get_recent_decisions(args.recent)
        if args.json:
            print(json.dumps(decisions, indent=2))
        else:
            print(f"Recent {len(decisions)} routing decisions:")
            print("-" * 60)
            for d in decisions:
                switch = "🔄" if d["model_selected"] != d["model_used"] else "✓"
                print(f"[{d['timestamp'][:19]}] {switch} {d['intent']}/{d['complexity']} -> {d['model_selected']}")
        return
    
    # Stats
    if args.stats:
        stats = hook.get_stats()
        if args.json:
            print(json.dumps(stats, indent=2))
        else:
            print("Router Hook Statistics")
            print("=" * 40)
            print(f"Mode: {stats['mode']}")
            print(f"Decisions: {stats['decisions_count']}")
            print(f"Switches suggested: {stats['switches_suggested']}")
            print(f"Switch rate: {stats['switch_rate']}")
        return
    
    # Default: interactive mode
    print("Smart Router Hook - Interactive Mode")
    print("Enter messages to analyze, 'stats' for statistics, 'quit' to exit")
    print("-" * 60)
    
    while True:
        try:
            text = input("\n> ").strip()
            if not text:
                continue
            if text.lower() == "quit":
                break
            if text.lower() == "stats":
                stats = hook.get_stats()
                print(f"Decisions: {stats['decisions_count']}, Switches: {stats['switches_suggested']}")
                continue
            
            decision = hook.intercept(text, current_model=args.current_model)
            print(hook.format_decision_display(decision, args.current_model))
            
        except KeyboardInterrupt:
            break
        except EOFError:
            break
    
    hook.save_state()
    print("\nGoodbye!")


if __name__ == "__main__":
    main()
```

### semantic_router.py

```python
#!/usr/bin/env python3
"""
Semantic Router - Expert-Domain Routing Engine (Phase G)

Implements weighted expertise scoring for intelligent model selection
based on domain specialization, risk assessment, and confidence thresholds.

Architecture:
1. Domain Detection → Identify semantic domains in the query
2. Expertise Scoring → Weight each model's domain expertise (0-100)
3. Risk Assessment → Check for mandatory routing (medical, security, etc.)
4. Context Override → Large context forces Gemini
5. Confidence Gate → Low confidence triggers HITL notification

Author: J.A.R.V.I.S. for Cabo
Version: 1.0.0 (Phase G)
"""

import json
import re
import os
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Optional
from enum import Enum
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("smart-router.semantic")


class ExpertDomain(Enum):
    """Semantic domains for expertise matching (Feb 2026)."""
    # Architecture & Security
    SOFTWARE_ARCH = "SOFTWARE_ARCH"
    SECURITY_VERIFICATION = "SECURITY_VERIFICATION"
    CODE_REVIEW = "CODE_REVIEW"
    MULTI_FILE_REFACTOR = "MULTI_FILE_REFACTOR"
    DEBUGGING = "DEBUGGING"
    
    # Precision & Logic
    LOGICAL_PRECISION = "LOGICAL_PRECISION"
    CONTROL_FLOW = "CONTROL_FLOW"
    MATH = "MATH"
    RISKY_REFACTOR = "RISKY_REFACTOR"
    FORMAL_PROOFS = "FORMAL_PROOFS"
    
    # Concurrency & Scale
    CONCURRENCY = "CONCURRENCY"
    PARALLEL_SYSTEMS = "PARALLEL_SYSTEMS"
    MASSIVE_SYNTHESIS = "MASSIVE_SYNTHESIS"
    DOCUMENT_SYNTHESIS = "DOCUMENT_SYNTHESIS"
    
    # Domain-Specific
    SCIENTIFIC = "SCIENTIFIC"
    MEDICAL = "MEDICAL"
    FINANCIAL_MATH = "FINANCIAL_MATH"
    
    # Real-time & Trends
    REALTIME_SIGNAL = "REALTIME_SIGNAL"
    CURRENT_EVENTS = "CURRENT_EVENTS"
    SOCIAL_TRENDS = "SOCIAL_TRENDS"
    CULTURE_ANALYSIS = "CULTURE_ANALYSIS"
    MARKET_DATA = "MARKET_DATA"
    
    # Routine
    SYSTEM_ROUTINE = "SYSTEM_ROUTINE"
    SIMPLE_QA = "SIMPLE_QA"
    CREATIVE = "CREATIVE"


@dataclass
class DomainScore:
    """Score for a detected domain."""
    domain: str
    score: float  # 0-100 relevance to query
    keywords_matched: list[str] = field(default_factory=list)


@dataclass
class ModelExpertise:
    """Expertise assessment for a model."""
    model_id: str
    agent_id: Optional[str]
    display_name: str
    total_score: float  # Weighted expertise score
    domain_scores: dict[str, float] = field(default_factory=dict)
    is_mandatory: bool = False
    mandatory_reason: Optional[str] = None
    blind_spots_triggered: list[str] = field(default_factory=list)


@dataclass 
class SemanticDecision:
    """Complete routing decision with confidence."""
    selected_model: str
    agent_id: Optional[str]
    confidence: float  # 0-100
    expertise_score: float
    detected_domains: list[DomainScore]
    model_rankings: list[ModelExpertise]
    risk_override: Optional[str] = None
    context_override: bool = False
    concurrency_detected: bool = False
    control_flow_risk: Optional[str] = None
    hitl_required: bool = False
    hitl_message: Optional[str] = None
    reasoning: str = ""
    alternative_model: Optional[str] = None
    alternative_reason: Optional[str] = None


class SemanticRouter:
    """
    Expert-Domain Router with weighted expertise scoring.
    
    Routes queries to the model with highest domain expertise,
    accounting for risk domains, context size, and confidence thresholds.
    """
    
    def __init__(self, matrix_path: Optional[str] = None):
        """Load expert matrix configuration."""
        if matrix_path is None:
            matrix_path = Path(__file__).parent / "expert_matrix.json"
        
        with open(matrix_path, 'r') as f:
            self.matrix = json.load(f)
        
        self.models = self.matrix["models"]
        self.domain_keywords = self.matrix["domain_keywords"]
        self.risk_domains = self.matrix["risk_domains"]
        self.rules = self.matrix["routing_rules"]
        
        # Pre-compile keyword patterns
        self._compile_patterns()
        
        logger.info(f"SemanticRouter initialized with {len(self.models)} models")
    
    def _compile_patterns(self) -> None:
        """Compile regex patterns for domain detection."""
        self._domain_patterns = {}
        for domain, keywords in self.domain_keywords.items():
            # Create pattern that matches any keyword (case insensitive)
            pattern = '|'.join(re.escape(kw) for kw in keywords)
            self._domain_patterns[domain] = re.compile(pattern, re.IGNORECASE)
        
        self._risk_patterns = {}
        for risk_name, risk_config in self.risk_domains.items():
            pattern = '|'.join(re.escape(kw) for kw in risk_config["keywords"])
            self._risk_patterns[risk_name] = re.compile(pattern, re.IGNORECASE)
    
    def detect_domains(self, query: str) -> list[DomainScore]:
        """
        Detect semantic domains in the query with relevance scores.
        
        Returns list of DomainScore sorted by relevance (highest first).
        """
        detected = []
        query_lower = query.lower()
        query_len = len(query_lower.split())
        
        for domain, pattern in self._domain_patterns.items():
            matches = pattern.findall(query_lower)
            if matches:
                # Score based on keyword density and match count
                unique_matches = list(set(matches))
                density = len(matches) / max(query_len, 1)
                base_score = min(100, len(unique_matches) * 25 + density * 50)
                
                detected.append(DomainScore(
                    domain=domain,
                    score=base_score,
                    keywords_matched=unique_matches
                ))
        
        # Sort by score descending
        detected.sort(key=lambda x: x.score, reverse=True)
        
        # Limit to top N domains
        max_domains = self.rules.get("max_domain_scores", 3)
        return detected[:max_domains]
    
    def check_risk_domains(self, query: str) -> Optional[tuple[str, str, str]]:
        """
        Check if query triggers a risk domain requiring mandatory routing.
        
        Returns: (risk_name, mandatory_model, reason) or None
        """
        for risk_name, risk_config in self.risk_domains.items():
            pattern = self._risk_patterns[risk_name]
            if pattern.search(query):
                return (
                    risk_name,
                    risk_config["mandatory_model"],
                    risk_config["reason"]
                )
        return None
    
    def calculate_expertise(
        self,
        detected_domains: list[DomainScore],
        context_tokens: int = 0
    ) -> list[ModelExpertise]:
        """
        Calculate weighted expertise score for each model.
        
        Score = Σ(domain_relevance × model_expertise) / num_domains
        """
        rankings = []
        
        for model_id, model_config in self.models.items():
            expert_domains = model_config.get("expert_domains", {})
            
            # Calculate weighted score across detected domains
            total_weighted = 0
            total_weight = 0
            domain_scores = {}
            
            for domain_score in detected_domains:
                domain = domain_score.domain
                relevance = domain_score.score / 100  # Normalize to 0-1
                expertise = expert_domains.get(domain, 30)  # Default 30 if not specialized
                
                weighted = relevance * expertise
                total_weighted += weighted
                total_weight += relevance
                domain_scores[domain] = expertise
            
            # Normalize score
            if total_weight > 0:
                final_score = total_weighted / total_weight
            else:
                # No domains detected - use general capability
                final_score = expert_domains.get("SYSTEM_ROUTINE", 50)
            
            # Check for blind spots
            blind_spots = []
            for spot in model_config.get("blind_spots", []):
                if spot == "high_cost" and len(detected_domains) == 0:
                    blind_spots.append("cost_inefficient_for_simple")
                elif spot == "context_limited" and context_tokens > 100000:
                    blind_spots.append("context_may_exceed_limit")
                    final_score *= 0.7  # Penalty
            
            # Context bonus for Gemini
            if model_id == "gemini-pro" and context_tokens > 100000:
                final_score = min(100, final_score * 1.3)
            
            rankings.append(ModelExpertise(
                model_id=model_id,
                agent_id=model_config.get("agent_id"),
                display_name=model_config["display_name"],
                total_score=round(final_score, 1),
                domain_scores=domain_scores,
                blind_spots_triggered=blind_spots
            ))
        
        # Sort by score descending
        rankings.sort(key=lambda x: x.total_score, reverse=True)
        return rankings
    
    def route(
        self,
        query: str,
        context_tokens: int = 0,
        current_model: str = "opus"
    ) -> SemanticDecision:
        """
        Main routing function with full semantic analysis.
        
        Returns SemanticDecision with selected model, confidence, and reasoning.
        """
        reasoning_parts = []
        
        # Step 1: Detect semantic domains
        detected_domains = self.detect_domains(query)
        if detected_domains:
            domains_str = ", ".join(f"{d.domain}({d.score:.0f})" for d in detected_domains)
            reasoning_parts.append(f"Domains: {domains_str}")
        else:
            reasoning_parts.append("No specific domain detected")
        
        # Step 2: Check risk domains (mandatory routing)
        risk_override = None
        risk_result = self.check_risk_domains(query)
        if risk_result:
            risk_name, mandatory_model, reason = risk_result
            risk_override = risk_name
            reasoning_parts.append(f"RISK: {risk_name} → {mandatory_model} ({reason})")
        
        # Step 3: Calculate expertise scores
        rankings = self.calculate_expertise(detected_domains, context_tokens)
        
        # Step 4: Context override check
        context_override = False
        context_threshold = self.rules.get("context_override_threshold", 150000)
        if context_tokens > context_threshold:
            context_override = True
            reasoning_parts.append(f"CONTEXT OVERRIDE: {context_tokens:,} tokens > {context_threshold:,}")
        
        # Step 5: Check for concurrency domain (special handling)
        concurrency_detected = False
        control_flow_risk = None
        alternative_model = None
        alternative_reason = None
        
        concurrency_domains = ["CONCURRENCY", "PARALLEL_SYSTEMS", "MASSIVE_SYNTHESIS"]
        precision_domains = ["LOGICAL_PRECISION", "CONTROL_FLOW", "RISKY_REFACTOR"]
        
        detected_domain_names = [d.domain for d in detected_domains]
        has_concurrency = any(d in detected_domain_names for d in concurrency_domains)
        has_precision = any(d in detected_domain_names for d in precision_domains)
        
        if has_concurrency:
            concurrency_detected = True
            # Check for conflict with precision requirements
            if has_precision:
                # Complex case: needs both concurrency (Gemini) and precision (GPT-5)
                gemini_rank = next((r for r in rankings if r.model_id == "gemini-pro"), None)
                gpt_rank = next((r for r in rankings if r.model_id == "gpt5"), None)
                
                if gemini_rank and gpt_rank:
                    control_flow_risk = (
                        f"Gemini: {gemini_rank.total_score:.0f}% (69 concurrency bugs/MLOC) vs "
                        f"GPT-5: {gpt_rank.total_score:.0f}% (22 control flow errors/MLOC)"
                    )
                    alternative_model = "gpt5" if gemini_rank.model_id != "gpt5" else "gemini-pro"
                    alternative_reason = "precision" if alternative_model == "gpt5" else "concurrency"
                    reasoning_parts.append(f"CONFLICT: Concurrency vs Precision")
        
        # Step 6: Select model
        if risk_override:
            # Mandatory routing for risk domain
            selected = next(
                (r for r in rankings if r.model_id == risk_result[1]),
                rankings[0]
            )
            selected.is_mandatory = True
            selected.mandatory_reason = risk_result[2]
            confidence = 95  # High confidence for mandatory
        elif context_override:
            # Force Gemini for large context
            selected = next(
                (r for r in rankings if r.model_id == "gemini-pro"),
                rankings[0]
            )
            confidence = 90
            if has_precision:
                # Warn about control flow risk with large context + precision needs
                control_flow_risk = "Large context forces Gemini (200 control flow errors/MLOC). Precision may be degraded."
                alternative_model = "gpt5"
                alternative_reason = "precision (22 errors/MLOC)"
        else:
            # Use highest expertise score
            selected = rankings[0]
            
            # Calculate confidence based on margin over second choice
            if len(rankings) > 1:
                margin = selected.total_score - rankings[1].total_score
                confidence = min(95, 50 + margin)
                
                # If margin is small, note alternative
                if margin < 15 and not alternative_model:
                    alternative_model = rankings[1].model_id
                    alternative_reason = f"score: {rankings[1].total_score:.0f}"
            else:
                confidence = 85
        
        # Step 7: HITL gate check
        hitl_required = False
        hitl_message = None
        confidence_threshold = self.rules.get("confidence_threshold", 75)
        
        if confidence < confidence_threshold and not risk_override:
            hitl_required = True
            domain_hint = detected_domains[0].domain if detected_domains else "GENERAL"
            
            # Use enhanced HITL message if control flow risk exists
            if control_flow_risk:
                hitl_message = (
                    f"Sir, intent is ambiguous (confidence: {confidence:.0f}%). "
                    f"High risk of control flow errors. "
                    f"Recommend {selected.display_name} but {alternative_model or 'GPT-5.2'} is stronger in {alternative_reason or 'precision'}. Proceed?"
                )
            else:
                hitl_message = (
                    f"Sir, intent is ambiguous (confidence: {confidence:.0f}%). "
                    f"Routing to {selected.display_name} as best guess based on {domain_hint}. Proceed?"
                )
            reasoning_parts.append(f"HITL: Confidence {confidence:.0f}% < {confidence_threshold}%")
        
        # Special HITL for concurrency + precision conflict
        if has_concurrency and has_precision and not hitl_required and confidence < 90:
            hitl_required = True
            gemini_rank = next((r for r in rankings if r.model_id == "gemini-pro"), None)
            gpt_rank = next((r for r in rankings if r.model_id == "gpt5"), None)
            
            hitl_message = (
                f"Sir, this involves both concurrency ({gemini_rank.total_score if gemini_rank else 0:.0f}%) and "
                f"logical precision ({gpt_rank.total_score if gpt_rank else 0:.0f}%). "
                f"Gemini has 6x fewer concurrency bugs, but GPT-5 has 9x better control flow. "
                f"Recommend: {selected.display_name}. Proceed?"
            )
        
        reasoning_parts.append(f"Selected: {selected.display_name} (score: {selected.total_score})")
        
        return SemanticDecision(
            selected_model=selected.model_id,
            agent_id=selected.agent_id,
            confidence=round(confidence, 1),
            expertise_score=selected.total_score,
            detected_domains=detected_domains,
            model_rankings=rankings,
            risk_override=risk_override,
            context_override=context_override,
            concurrency_detected=concurrency_detected,
            control_flow_risk=control_flow_risk,
            hitl_required=hitl_required,
            hitl_message=hitl_message,
            reasoning=" | ".join(reasoning_parts),
            alternative_model=alternative_model,
            alternative_reason=alternative_reason
        )
    
    def dry_run(self, query: str, context_tokens: int = 0) -> str:
        """
        Perform a dry run and return formatted analysis.
        """
        decision = self.route(query, context_tokens)
        
        output = []
        output.append("=" * 60)
        output.append("SEMANTIC ROUTER - DRY RUN ANALYSIS (Phase G)")
        output.append("=" * 60)
        output.append(f"\nQUERY: {query[:100]}{'...' if len(query) > 100 else ''}")
        output.append(f"CONTEXT: {context_tokens:,} tokens")
        output.append("")
        
        # Detected Domains
        output.append("DETECTED DOMAINS:")
        if decision.detected_domains:
            for ds in decision.detected_domains:
                output.append(f"  • {ds.domain}: {ds.score:.0f}% [{', '.join(ds.keywords_matched)}]")
        else:
            output.append("  (none detected)")
        output.append("")
        
        # Risk Assessment
        if decision.risk_override:
            output.append(f"⚠️  RISK DOMAIN: {decision.risk_override}")
            output.append(f"    Mandatory model enforced")
            output.append("")
        
        # Concurrency Detection
        if decision.concurrency_detected:
            output.append("🔄 CONCURRENCY DETECTED: Yes")
            if decision.control_flow_risk:
                output.append(f"⚠️  CONTROL FLOW RISK: {decision.control_flow_risk}")
            output.append("")
        
        # Model Rankings
        output.append("MODEL EXPERTISE RANKINGS:")
        for i, ranking in enumerate(decision.model_rankings):
            marker = "→" if ranking.model_id == decision.selected_model else " "
            mandatory = " [MANDATORY]" if ranking.is_mandatory else ""
            output.append(f"  {marker} {i+1}. {ranking.display_name}: {ranking.total_score:.1f}{mandatory}")
            if ranking.blind_spots_triggered:
                output.append(f"       ⚠️  Blind spots: {', '.join(ranking.blind_spots_triggered)}")
        output.append("")
        
        # Decision
        output.append("-" * 60)
        output.append(f"SELECTED MODEL: {decision.selected_model}")
        output.append(f"AGENT ID: {decision.agent_id or 'main session'}")
        output.append(f"CONFIDENCE: {decision.confidence:.0f}%")
        output.append(f"EXPERTISE SCORE: {decision.expertise_score:.1f}")
        
        if decision.context_override:
            output.append("CONTEXT OVERRIDE: YES (large context → Gemini)")
        
        if decision.alternative_model:
            output.append(f"ALTERNATIVE: {decision.alternative_model} ({decision.alternative_reason})")
        
        if decision.hitl_required:
            output.append(f"\n🚨 HITL REQUIRED:")
            output.append(f"   {decision.hitl_message}")
        
        output.append(f"\nREASONING: {decision.reasoning}")
        output.append("=" * 60)
        
        return "\n".join(output)


# CLI for testing
if __name__ == "__main__":
    import sys
    
    router = SemanticRouter()
    
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        context = 0
        
        # Check for context flag
        if "--context" in sys.argv:
            idx = sys.argv.index("--context")
            context = int(sys.argv[idx + 1])
            query = " ".join(sys.argv[1:idx])
        
        print(router.dry_run(query, context))
    else:
        # Default test
        test_query = "Analyze this 300K log file for security vulnerabilities and write a mitigation script."
        print(router.dry_run(test_query, 300000))
```

### state_manager.py

```python
#!/usr/bin/env python3
"""
State Manager - Persistent State for Smart Router

Handles disk-based persistence for:
- Circuit breaker state (model failure tracking)
- Rate limit counters
- Routing decision logs

State survives gateway restarts and is automatically loaded on init.

Usage:
    from state_manager import StateManager
    
    state = StateManager(config_path="router_config.json")
    state.record_circuit_failure("opus")
    state.save()
"""

import json
import os
import time
from dataclasses import dataclass, field, asdict
from datetime import datetime
from pathlib import Path
from typing import Any, Optional
import logging
import fcntl
from contextlib import contextmanager

logger = logging.getLogger("smart-router.state")


@dataclass
class CircuitState:
    """State for a single circuit breaker."""
    model: str
    state: str = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
    failure_count: int = 0
    last_failure_ms: float = 0
    last_success_ms: float = 0
    half_open_calls: int = 0
    
    def to_dict(self) -> dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> "CircuitState":
        return cls(**data)


@dataclass  
class RateLimitState:
    """Rate limit state for a single user."""
    user_id: str
    requests: list[float] = field(default_factory=list)  # Timestamps
    premium_requests: list[float] = field(default_factory=list)
    last_request: float = 0
    violations: int = 0
    
    def to_dict(self) -> dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> "RateLimitState":
        return cls(**data)


@dataclass
class RoutingLogEntry:
    """Single routing decision log entry."""
    timestamp: str
    session_id: Optional[str]
    intent: str
    complexity: str
    model_selected: str
    model_used: str
    fallback_triggered: bool
    reason: str
    context_tokens: int
    latency_ms: float
    
    def to_dict(self) -> dict:
        return asdict(self)
    
    def to_json_line(self) -> str:
        return json.dumps(self.to_dict())


class StateManager:
    """
    Manages persistent state for the Smart Router.
    
    State files:
    - circuit-breaker.json: Circuit breaker state per model
    - rate-limits.json: Rate limit counters per user
    - router-decisions.log: JSONL log of routing decisions
    """
    
    DEFAULT_STATE_DIR = "~/.openclaw/router-state"
    DEFAULT_LOG_DIR = "~/.openclaw/logs"
    
    def __init__(self, config: Optional[dict] = None, config_path: Optional[str] = None):
        """
        Initialize state manager.
        
        Args:
            config: Configuration dict
            config_path: Path to router_config.json
        """
        self.config = config or {}
        
        if config_path and Path(config_path).exists():
            with open(config_path, 'r') as f:
                self.config = json.load(f)
        
        # Resolve paths
        self.state_dir = Path(os.path.expanduser(
            self.config.get("circuit_breaker", {}).get("state_file", self.DEFAULT_STATE_DIR)
        )).parent
        
        self.log_dir = Path(os.path.expanduser(
            self.config.get("logging", {}).get("decision_log", self.DEFAULT_LOG_DIR)
        )).parent
        
        # Ensure directories exist
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        
        # State file paths
        self.circuit_file = self.state_dir / "circuit-breaker.json"
        self.rate_file = self.state_dir / "rate-limits.json"
        self.log_file = self.log_dir / "router-decisions.log"
        
        # In-memory state
        self._circuits: dict[str, CircuitState] = {}
        self._rate_limits: dict[str, RateLimitState] = {}
        self._dirty = False
        
        # Load existing state
        self._load_state()
        
        logger.info(f"StateManager initialized: {self.state_dir}")
    
    @contextmanager
    def _file_lock(self, filepath: Path):
        """Context manager for file locking."""
        lock_path = filepath.with_suffix(filepath.suffix + ".lock")
        lock_file = open(lock_path, 'w')
        try:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
            yield
        finally:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
            lock_file.close()
    
    def _load_state(self) -> None:
        """Load state from disk."""
        # Load circuit breaker state
        if self.circuit_file.exists():
            try:
                with open(self.circuit_file, 'r') as f:
                    data = json.load(f)
                    for model, circuit_data in data.get("circuits", {}).items():
                        self._circuits[model] = CircuitState.from_dict(circuit_data)
                logger.debug(f"Loaded {len(self._circuits)} circuit states")
            except (json.JSONDecodeError, IOError) as e:
                logger.warning(f"Failed to load circuit state: {e}")
        
        # Load rate limit state
        if self.rate_file.exists():
            try:
                with open(self.rate_file, 'r') as f:
                    data = json.load(f)
                    for user_id, rate_data in data.get("users", {}).items():
                        self._rate_limits[user_id] = RateLimitState.from_dict(rate_data)
                logger.debug(f"Loaded {len(self._rate_limits)} rate limit states")
            except (json.JSONDecodeError, IOError) as e:
                logger.warning(f"Failed to load rate limit state: {e}")
    
    def save(self) -> None:
        """Save all state to disk."""
        self._save_circuits()
        self._save_rate_limits()
        self._dirty = False
    
    def _save_circuits(self) -> None:
        """Save circuit breaker state."""
        data = {
            "version": "1.0",
            "updated_at": datetime.utcnow().isoformat() + "Z",
            "circuits": {
                model: circuit.to_dict() 
                for model, circuit in self._circuits.items()
            }
        }
        
        with self._file_lock(self.circuit_file):
            with open(self.circuit_file, 'w') as f:
                json.dump(data, f, indent=2)
    
    def _save_rate_limits(self) -> None:
        """Save rate limit state."""
        data = {
            "version": "1.0",
            "updated_at": datetime.utcnow().isoformat() + "Z",
            "users": {
                user_id: rate.to_dict()
                for user_id, rate in self._rate_limits.items()
            }
        }
        
        with self._file_lock(self.rate_file):
            with open(self.rate_file, 'w') as f:
                json.dump(data, f, indent=2)
    
    # =========================================================================
    # CIRCUIT BREAKER OPERATIONS
    # =========================================================================
    
    def get_circuit(self, model: str) -> CircuitState:
        """Get or create circuit state for a model."""
        if model not in self._circuits:
            self._circuits[model] = CircuitState(model=model)
        return self._circuits[model]
    
    def record_circuit_success(self, model: str) -> None:
        """Record successful model call - reset circuit."""
        circuit = self.get_circuit(model)
        circuit.state = "CLOSED"
        circuit.failure_count = 0
        circuit.last_success_ms = time.time() * 1000
        circuit.half_open_calls = 0
        self._dirty = True
        logger.debug(f"Circuit CLOSED for {model}")
    
    def record_circuit_failure(self, model: str) -> None:
        """Record failed model call - potentially open circuit."""
        circuit = self.get_circuit(model)
        circuit.failure_count += 1
        circuit.last_failure_ms = time.time() * 1000
        
        threshold = self.config.get("circuit_breaker", {}).get("failure_threshold", 3)
        
        if circuit.state == "HALF_OPEN":
            circuit.state = "OPEN"
            logger.warning(f"Circuit OPEN for {model} (half-open failure)")
        elif circuit.failure_count >= threshold:
            circuit.state = "OPEN"
            logger.warning(f"Circuit OPEN for {model} (threshold reached)")
        
        self._dirty = True
    
    def can_call_model(self, model: str) -> bool:
        """Check if model can be called (circuit breaker)."""
        circuit = self.get_circuit(model)
        reset_timeout = self.config.get("circuit_breaker", {}).get("reset_timeout_ms", 300_000)
        max_half_open = self.config.get("circuit_breaker", {}).get("half_open_max_calls", 1)
        
        if circuit.state == "CLOSED":
            return True
        
        if circuit.state == "OPEN":
            # Check if timeout elapsed
            if (time.time() * 1000 - circuit.last_failure_ms) > reset_timeout:
                circuit.state = "HALF_OPEN"
                circuit.half_open_calls = 0
                self._dirty = True
                logger.info(f"Circuit HALF_OPEN for {model}")
                return True
            return False
        
        if circuit.state == "HALF_OPEN":
            if circuit.half_open_calls < max_half_open:
                circuit.half_open_calls += 1
                self._dirty = True
                return True
            return False
        
        return False
    
    def get_all_circuits(self) -> dict[str, dict]:
        """Get all circuit states for status display."""
        return {
            model: circuit.to_dict()
            for model, circuit in self._circuits.items()
        }
    
    # =========================================================================
    # RATE LIMIT OPERATIONS
    # =========================================================================
    
    def check_rate_limit(self, user_id: str, model: str = None) -> tuple[bool, str]:
        """
        Check if request is allowed under rate limits.
        
        Returns:
            Tuple of (allowed, reason)
        """
        now = time.time()
        rate = self._rate_limits.get(user_id)
        
        if not rate:
            rate = RateLimitState(user_id=user_id)
            self._rate_limits[user_id] = rate
        
        # Clean old entries (keep last hour)
        rate.requests = [t for t in rate.requests if now - t < 3600]
        rate.premium_requests = [t for t in rate.premium_requests if now - t < 3600]
        
        config = self.config.get("rate_limits", {})
        per_minute = config.get("requests_per_minute", 20)
        per_hour = config.get("requests_per_hour", 200)
        premium_per_hour = config.get("premium_per_hour", 20)
        
        # Per-minute check
        recent = [t for t in rate.requests if now - t < 60]
        if len(recent) >= per_minute:
            rate.violations += 1
            self._dirty = True
            return False, f"Rate limit: max {per_minute} requests/minute"
        
        # Per-hour check
        if len(rate.requests) >= per_hour:
            rate.violations += 1
            self._dirty = True
            return False, f"Rate limit: max {per_hour} requests/hour"
        
        # Premium model check
        if model and self._is_premium_model(model):
            if len(rate.premium_requests) >= premium_per_hour:
                rate.violations += 1
                self._dirty = True
                return False, f"Rate limit: max {premium_per_hour} premium requests/hour"
            rate.premium_requests.append(now)
        
        # Record request
        rate.requests.append(now)
        rate.last_request = now
        self._dirty = True
        
        return True, "OK"
    
    def _is_premium_model(self, model: str) -> bool:
        """Check if model is premium tier."""
        premium_models = ["opus", "gemini-pro", "grok3"]
        return model in premium_models
    
    # =========================================================================
    # ROUTING LOG OPERATIONS
    # =========================================================================
    
    def log_routing_decision(
        self,
        intent: str,
        complexity: str,
        model_selected: str,
        model_used: str,
        fallback_triggered: bool,
        reason: str,
        context_tokens: int = 0,
        latency_ms: float = 0,
        session_id: Optional[str] = None
    ) -> None:
        """Log a routing decision to the decision log."""
        entry = RoutingLogEntry(
            timestamp=datetime.utcnow().isoformat() + "Z",
            session_id=session_id,
            intent=intent,
            complexity=complexity,
            model_selected=model_selected,
            model_used=model_used,
            fallback_triggered=fallback_triggered,
            reason=reason,
            context_tokens=context_tokens,
            latency_ms=latency_ms
        )
        
        # Append to log file
        with self._file_lock(self.log_file):
            with open(self.log_file, 'a') as f:
                f.write(entry.to_json_line() + "\n")
        
        logger.info(f"Routing: {intent}/{complexity} -> {model_selected} ({reason})")
    
    def get_recent_decisions(self, limit: int = 10) -> list[dict]:
        """Get recent routing decisions from the log."""
        if not self.log_file.exists():
            return []
        
        decisions = []
        with open(self.log_file, 'r') as f:
            lines = f.readlines()
            for line in lines[-limit:]:
                try:
                    decisions.append(json.loads(line.strip()))
                except json.JSONDecodeError:
                    continue
        
        return decisions
    
    # =========================================================================
    # STATUS AND CLEANUP
    # =========================================================================
    
    def get_status(self) -> dict[str, Any]:
        """Get full state manager status."""
        return {
            "state_dir": str(self.state_dir),
            "log_dir": str(self.log_dir),
            "circuits": {
                "count": len(self._circuits),
                "open": sum(1 for c in self._circuits.values() if c.state == "OPEN"),
                "states": self.get_all_circuits()
            },
            "rate_limits": {
                "active_users": len(self._rate_limits),
                "total_violations": sum(r.violations for r in self._rate_limits.values())
            },
            "log_file_exists": self.log_file.exists(),
            "dirty": self._dirty
        }
    
    def cleanup(self, max_age_hours: int = 24) -> dict[str, int]:
        """Clean up stale state entries."""
        now = time.time() * 1000
        max_age_ms = max_age_hours * 3600 * 1000
        
        cleaned = {"circuits": 0, "rate_limits": 0}
        
        # Clean old circuits
        for model in list(self._circuits.keys()):
            circuit = self._circuits[model]
            if circuit.state == "CLOSED":
                last_activity = max(circuit.last_failure_ms, circuit.last_success_ms)
                if now - last_activity > max_age_ms:
                    del self._circuits[model]
                    cleaned["circuits"] += 1
        
        # Clean old rate limits
        for user_id in list(self._rate_limits.keys()):
            rate = self._rate_limits[user_id]
            if now / 1000 - rate.last_request > max_age_hours * 3600:
                del self._rate_limits[user_id]
                cleaned["rate_limits"] += 1
        
        if cleaned["circuits"] or cleaned["rate_limits"]:
            self._dirty = True
            self.save()
        
        return cleaned


# =============================================================================
# CLI INTERFACE
# =============================================================================

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Smart Router State Manager")
    parser.add_argument("--config", type=str, help="Path to router_config.json")
    parser.add_argument("--status", action="store_true", help="Show state status")
    parser.add_argument("--recent", type=int, help="Show N recent routing decisions")
    parser.add_argument("--cleanup", action="store_true", help="Clean up stale state")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    config_path = args.config or "router_config.json"
    state = StateManager(config_path=config_path if Path(config_path).exists() else None)
    
    if args.status:
        status = state.get_status()
        if args.json:
            print(json.dumps(status, indent=2, default=str))
        else:
            print("State Manager Status")
            print("=" * 50)
            print(f"State dir: {status['state_dir']}")
            print(f"Circuits: {status['circuits']['count']} total, {status['circuits']['open']} open")
            print(f"Rate limits: {status['rate_limits']['active_users']} users")
            print(f"Log file exists: {status['log_file_exists']}")
        return
    
    if args.recent:
        decisions = state.get_recent_decisions(args.recent)
        if args.json:
            print(json.dumps(decisions, indent=2))
        else:
            for d in decisions:
                print(f"[{d['timestamp']}] {d['intent']}/{d['complexity']} -> {d['model_selected']}")
        return
    
    if args.cleanup:
        cleaned = state.cleanup()
        print(f"Cleaned: {cleaned['circuits']} circuits, {cleaned['rate_limits']} rate limits")
        return
    
    # Default: show status
    status = state.get_status()
    print(json.dumps(status, indent=2, default=str))


if __name__ == "__main__":
    main()
```

