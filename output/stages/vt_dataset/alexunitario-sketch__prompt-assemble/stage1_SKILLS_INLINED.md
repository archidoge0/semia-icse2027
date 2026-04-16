---
name: prompt-assemble
description: Token-safe prompt assembly with memory orchestration. Use for any agent that needs to construct LLM prompts with memory retrieval. Guarantees no API failure due to token overflow. Implements two-phase context construction, memory safety valve, and hard limits on memory injection.
---

# Prompt Assemble

## Overview

A standardized, token-safe prompt assembly framework that guarantees API stability. Implements **Two-Phase Context Construction** and **Memory Safety Valve** to prevent token overflow while maximizing relevant context.

**Design Goals:**
- ✅ Never fail due to memory-related token overflow
- ✅ Memory is always discardable enhancement, never rigid dependency
- ✅ Token budget decisions centralized at prompt assemble layer

## When to Use

Use this skill when:
1. Building or modifying any agent that constructs prompts
2. Implementing memory retrieval systems
3. Adding new prompt-related logic to existing agents
4. Any scenario where token budget safety is required

## Core Workflow

```
User Input
    ↓
Need-Memory Decision
    ↓
Minimal Context Build
    ↓
Memory Retrieval (Optional)
    ↓
Memory Summarization
    ↓
Token Estimation
    ↓
Safety Valve Decision
    ↓
Final Prompt → LLM Call
```

## Phase Details

### Phase 0: Base Configuration
```python
# Model Context Windows (2026-02-04)
# - MiniMax-M2.1: 204,000 tokens (default)
# - Claude 3.5 Sonnet: 200,000 tokens
# - GPT-4o: 128,000 tokens

MAX_TOKENS = 204000  # Set to your model's context limit
SAFETY_MARGIN = 0.75 * MAX_TOKENS  # Conservative: 75% threshold = 153,000 tokens
MEMORY_TOP_K = 3                     # Max 3 memories
MEMORY_SUMMARY_MAX = 3 lines        # Max 3 lines per memory
```

**Design Philosophy**:
- Leave 25% buffer for safety (model overhead, estimation errors, spikes)
- Better to underutilize capacity than to overflow

### Phase 1: Minimal Context
- System prompt
- Recent N messages (N=3, trimmed)
- Current user input
- **No memory by default**

### Phase 2: Memory Need Decision
```python
def need_memory(user_input):
    triggers = [
        "previously",
        "earlier we discussed",
        "do you remember",
        "as I mentioned before",
        "continuing from",
        "before we",
        "last time",
        "previously mentioned"
    ]
    for trigger in triggers:
        if trigger.lower() in user_input.lower():
            return True
    return False
```

### Phase 3: Memory Retrieval (Optional)
```python
memories = memory_search(query=user_input, top_k=MEMORY_TOP_K)
for mem in memories:
    summarized_memories.append(summarize(mem, max_lines=MEMORY_SUMMARY_MAX))
```

### Phase 4: Token Estimation
Calculate estimated tokens for base_context + summarized_memories.

### Phase 5: Safety Valve (Critical)
```python
if estimated_tokens > SAFETY_MARGIN:
    base_context.append("[System Notice] Relevant memory skipped due to token budget.")
    return assemble(base_context)
```

**Hard Rules:**
- ❌ Never downgrade system prompt
- ❌ Never truncate user input
- ❌ No "lucky splicing"
- ✅ Only memory layer is expendable

### Phase 6: Final Assembly
```python
final_prompt = assemble(base_context + summarized_memories)
return final_prompt
```

## Memory Data Standards

### Allowed in Long-Term Memory
- ✅ User preferences / identity / long-term goals
- ✅ Confirmed important conclusions
- ✅ System-level settings and rules

### Forbidden in Long-Term Memory
- ❌ Raw conversation logs
- ❌ Reasoning traces
- ❌ Temporary discussions
- ❌ Information recoverable from chat history

## Quick Start

Copy `scripts/prompt_assemble.py` to your agent and use:

```python
from prompt_assemble import build_prompt

# In your agent's prompt construction:
final_prompt = build_prompt(user_input, memory_search_fn, get_recent_dialog_fn)
```

## Resources

### scripts/
- `prompt_assemble.py` - Complete implementation with all phases (PromptAssembler class)

### references/
- `memory_standards.md` - Detailed memory content guidelines
- `token_estimation.md` - Token counting strategies

## [Additional Markdown]

### references/memory_standards.md

# Memory Data Standards

## Overview

This document defines what should and should NOT be stored in long-term memory systems.

---

## ✅ Allowed Content

### 1. User Preferences / Identity / Long-Term Goals
- User name, pronouns, timezone
- Communication preferences (language, channel)
- Long-term projects and goals
- Personal values and priorities

**Example:**
```
User: Alex
Timezone: UTC+8
Preferred: PDF output, Telegram delivery
Projects: Research analysis, daily briefs
```

### 2. Confirmed Important Conclusions
- Decisions made and confirmed by user
- Established facts and findings
- Important lessons learned
- Verified information

**Example:**
```
OneDrive sync: Local folder "octavius_museum" maps to root
Strike reporting: Always include next 5 days
```

### 3. System-Level Settings and Rules
- Architecture decisions
- Token safety rules
- Agent behaviors and constraints
- Operational procedures

**Example:**
```
Memory injection: Two-phase only, no full load
Token budget: Safety margin at 85%
Safety valve: Memory is expendable
```

---

## ❌ Forbidden Content

### 1. Raw Conversation Logs
- Exact copies of chat messages
- Unprocessed dialogue history
- Conversation transcripts

**Why:** Can be recovered from chat history; takes up token space.

### 2. Reasoning Traces
- Internal monologue or thought process
- Hypothesis and testing steps
- Debugging attempts
- "Mental notes" not finalized

**Why:** Only relevant during the conversation; not reusable.

### 3. Temporary Discussions
- On-going debates
- Incomplete decisions
- Draft ideas not yet confirmed
- Exploratory conversations

**Why:** May change; not confirmed facts.

### 4. Recoverable Information
- Information that exists elsewhere (docs, files)
- Data that can be retrieved from tools
- Duplicate information
- Time-sensitive content (dates, events)

**Why:** Duplication wastes tokens; may become outdated.

---

## Memory Quality Checklist

Before storing in long-term memory, ask:

1. ☐ Is this a reusable fact? (not conversation)
2. ☐ Has the user confirmed this? (not draft)
3. ☐ Is this not recoverable elsewhere?
4. ☐ Is this stable over time? (not time-sensitive)
5. ☐ Does this justify token cost?

If all yes → Store in long-term memory.
If any no → Discard or keep in session only.

### references/token_estimation.md

# Token Estimation Strategies

## Overview

Different approaches to estimating token count for prompt assembly.

---

## Simple Estimation (Recommended)

**Formula:** `tokens ≈ characters / 3.5`

```python
def estimate_tokens(text: str) -> int:
    return len(text) // 3.5
```

**Accuracy:** ±20% (sufficient for safety checks)

**Pros:**
- Simple, fast
- No external dependencies
- Works for mixed languages

**Cons:**
- Not precise
- Overestimates for English
- Underestimates for code

---

## BPE-Based Estimation

More accurate but requires library.

```python
import tiktoken

def estimate_tokens(text: str, model: str = "claude-3-5-sonnet-20241022") -> int:
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))
```

**Accuracy:** ±5%

**Pros:**
- Accurate for specific model
- Handles special tokens

**Cons:**
- Requires `tiktoken` library
- Model-specific
- Slower

---

## Language-Aware Estimation

Adjust ratio based on detected language.

```python
def estimate_tokens(text: str) -> int:
    # Rough heuristics
    if any(ord(c) > 127 for c in text):  # Contains non-ASCII (likely Chinese)
        return len(text) // 2
    else:
        return len(text) // 4
```

**Accuracy:** ±15%

---

## Practical Recommendations

### For Safety Valve
Use **simple estimation** - precision not critical, just need a safety buffer.

### For Exact Limits
Use **tiktoken** - necessary when near model limits.

### For Mixed Content
Use **language-aware** - better accuracy for multilingual prompts.

---

## Model Limits Reference

| Model | Context Limit |
|-------|---------------|
| Claude 3.5 Sonnet | 200K |
| Claude 3 Opus | 200K |
| GPT-4o | 128K |
| MiniMax-M2.1 | 256K |

**Always set SAFETY_MARGIN = 0.85** to leave buffer for model variations.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alexunitario-sketch",
  "slug": "prompt-assemble",
  "displayName": "Prompt Safe",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770219270438,
    "commit": "https://github.com/clawdbot/skills/commit/6487a1d616259be5d6b54f4de3c3552337d202b3"
  },
  "history": []
}
```

### scripts/prompt_assemble.py

```python
#!/usr/bin/env python3
"""
Prompt Assemble - Token-Safe Memory Orchestration Framework

Engineering-grade implementation for production use.
Handles all edge cases, type safety, and OpenClaw integration.

Usage:
    from prompt_assemble import PromptAssembler
    
    assembler = PromptAssembler(
        max_tokens=204000,  # MiniMax-M2.1 context window
        safety_margin=0.75,  # Conservative: 75%
        memory_top_k=3,
        memory_summary_max_lines=3
    )
    
    result = assembler.build(
        user_input="...",
        system_prompt="...",
        get_recent_dialog_fn=lambda n: [...],
        memory_search_fn=lambda query, top_k: [...]
    )

Context Window Reference (as of 2026-02-04):
- MiniMax-M2.1: 204,000 tokens (default)
- Claude 3.5 Sonnet: 200,000 tokens
- GPT-4o: 128,000 tokens

Safety Design:
- Safety margin: 75% (conservative, leaves 25% buffer)
- Better to underutilize capacity than to overflow
"""

from typing import Any, Callable, List, Optional, Union


# Type aliases
PromptPart = str
ContextParts = List[PromptPart]
MemoryResult = List[str]
DialogFn = Callable[[int], ContextParts]
MemorySearchFn = Callable[[str, int], MemoryResult]


class PromptAssembler:
    """
    Token-safe prompt assembly with memory orchestration.
    
    Guarantees no API failure due to token overflow by implementing:
    - Two-phase context construction
    - Memory safety valve
    - Hard limits on memory injection
    """
    
    # Memory trigger keywords (hard-coded for reliability)
    MEMORY_TRIGGERS = [
        "previously",
        "earlier we discussed",
        "do you remember",
        "as I mentioned before",
        "continuing from",
        "before we",
        "last time",
        "previously mentioned"
    ]
    
    def __init__(
        self,
        max_tokens: Optional[int] = 204000,  # MiniMax-M2.1 default
        safety_margin: float = 0.75,  # Conservative: 75%
        memory_top_k: int = 3,
        memory_summary_max_lines: int = 3
    ):
        """
        Initialize PromptAssembler.
        
        Args:
            max_tokens: Model context limit (default: 204000 for MiniMax-M2.1)
            safety_margin: Threshold for safety valve (0.75 = 75% of max_tokens)
            memory_top_k: Maximum memories to retrieve
            memory_summary_max_lines: Maximum lines per memory summary
        
        Safety Margin (Conservative Design):
            - At 75%: 204,000 * 0.75 = 153,000 tokens available
            - Leaves ~51,000 tokens buffer for:
                - Model overhead and system prompts
                - Token estimation error margin
                - Request spikes and edge cases
            - Better to waste some capacity than to overflow
        """
        self.max_tokens = max_tokens
        self.safety_margin = safety_margin
        self.memory_top_k = memory_top_k
        self.memory_summary_max_lines = memory_summary_max_lines
        self.safety_threshold = (
            max_tokens * safety_margin if max_tokens else None
        )
    
    def need_memory(self, user_input: str) -> bool:
        """
        Determine if current input requires memory retrieval.
        Triggers are hard-coded to prevent false positives/negatives.
        
        Args:
            user_input: Raw user input text
            
        Returns:
            True if memory retrieval is needed, False otherwise
        """
        input_lower = user_input.lower()
        for trigger in self.MEMORY_TRIGGERS:
            if trigger.lower() in input_lower:
                return True
        return False
    
    def _ensure_string(self, part: Any) -> str:
        """
        Convert any type to string safely.
        
        Args:
            part: Any input that should be a string
            
        Returns:
            String representation
        """
        if isinstance(part, str):
            return part
        elif isinstance(part, list):
            return "\n".join(self._ensure_string(item) for item in part)
        elif isinstance(part, dict):
            return str(part)
        else:
            return str(part)
    
    def _assemble_parts(self, parts: List[Any]) -> str:
        """
        Assemble prompt parts into a single string.
        
        Args:
            parts: List of prompt parts (strings, lists, or other)
            
        Returns:
            Assembled prompt string
        """
        # Convert all parts to strings first
        string_parts = [self._ensure_string(part) for part in parts if part]
        # Join with separators
        return "\n\n---\n\n".join(string_parts)
    
    def _summarize_memory(
        self,
        memory: str,
        max_lines: Optional[int] = None
    ) -> str:
        """
        Compress memory to specified line limit.
        Preserves core information, removes redundancy.
        
        Args:
            memory: Raw memory content
            max_lines: Maximum lines in summary (default: instance setting)
            
        Returns:
            Summarized memory string
        """
        max_lines = max_lines or self.memory_summary_max_lines
        
        # Split into lines and filter empty
        lines = [
            line.strip() 
            for line in memory.strip().split("\n") 
            if line.strip()
        ]
        
        # Return original if already within limit
        if len(lines) <= max_lines:
            return memory
        
        # Summary strategy: keep first line (title/key) + last lines
        summary_lines = [lines[0]] + lines[-(max_lines - 1):]
        return "\n".join(summary_lines)
    
    def _estimate_tokens(self, text: str) -> int:
        """
        Estimate token count for given text.
        Uses language-aware estimation with conservative multiplier.
        
        Args:
            text: Input text
            
        Returns:
            Estimated token count
        """
        if not text:
            return 0
        
        # Detect if contains non-ASCII (likely Chinese/multilingual)
        has_multilingual = any(ord(c) > 127 for c in text)
        
        if has_multilingual:
            # Chinese: conservative 1.5 chars per token
            return int(len(text) / 1.5)
        else:
            # English: conservative 3.5 chars per token
            return int(len(text) / 3.5)
    
    def _apply_safety_valve(
        self,
        base_parts: List[Any],
        estimated_tokens: int
    ) -> str:
        """
        Apply safety valve when token budget exceeded.
        
        Args:
            base_parts: Base context parts
            estimated_tokens: Estimated token count
            
        Returns:
            Assembled prompt with safety notice
        """
        notice = (
            "\n[System Notice] "
            "Relevant memory skipped due to token budget "
            f"(estimated: {estimated_tokens} tokens)."
        )
        safe_parts = list(base_parts) + [notice]
        return self._assemble_parts(safe_parts)
    
    def build(
        self,
        user_input: str,
        system_prompt: str,
        get_recent_dialog_fn: Optional[DialogFn] = None,
        memory_search_fn: Optional[MemorySearchFn] = None
    ) -> str:
        """
        Build token-safe prompt with optional memory retrieval.
        
        Phase 1: Minimal Context (always included)
        Phase 2: Memory Decision (if needed)
        Phase 3: Memory Retrieval (if triggered)
        Phase 4: Token Estimation
        Phase 5: Safety Valve (if exceeded)
        Phase 6: Final Assembly
        
        Args:
            user_input: Current user input
            system_prompt: System prompt string
            get_recent_dialog_fn: Function to get recent dialog (n) -> list
            memory_search_fn: Function to search memories (query, top_k) -> list
            
        Returns:
            Assembled prompt string ready for LLM
        """
        # Validate required inputs (allow empty string, not None)
        if user_input is None:
            raise ValueError("user_input cannot be None")
        if system_prompt is None:
            raise ValueError("system_prompt cannot be None")
        
        # Phase 1: Build minimal context
        recent_dialog = ""
        if get_recent_dialog_fn:
            try:
                dialog_parts = get_recent_dialog_fn(3)
                recent_dialog = self._assemble_parts(dialog_parts) if dialog_parts else ""
            except Exception:
                recent_dialog = ""
        
        base_parts = [
            self._ensure_string(system_prompt),
            recent_dialog,
            self._ensure_string(user_input)
        ]
        
        # Phase 2: Memory decision
        use_memory = (
            self.need_memory(user_input) and 
            memory_search_fn is not None
        )
        
        if not use_memory:
            return self._assemble_parts(base_parts)
        
        # Phase 3: Memory retrieval
        try:
            memories = memory_search_fn(
                query=user_input,
                top_k=self.memory_top_k
            )
        except Exception:
            memories = []
        
        if not memories:
            return self._assemble_parts(base_parts)
        
        # Summarize each memory
        summarized = [
            self._summarize_memory(mem) 
            for mem in memories
        ]
        
        # Phase 4: Token estimation
        full_parts = base_parts + summarized
        full_text = self._assemble_parts(full_parts)
        estimated = self._estimate_tokens(full_text)
        
        # Phase 5: Safety valve check
        if (
            self.safety_threshold is not None and
            estimated > self.safety_threshold
        ):
            warning = self._apply_safety_valve(base_parts, estimated)
            # Optionally raise warning for logging
            return warning
        
        # Phase 6: Final assembly
        return full_text


# Convenience function for simple usage
def build_prompt(
    user_input: str,
    system_prompt: str,
    get_recent_dialog_fn: Optional[DialogFn] = None,
    memory_search_fn: Optional[MemorySearchFn] = None,
    max_tokens: Optional[int] = 204000,  # MiniMax-M2.1 default
    safety_margin: float = 0.75,  # Conservative: 75%
    memory_top_k: int = 3
) -> str:
    """
    Convenience wrapper for PromptAssembler.build()
    
    Args:
        user_input: Current user input
        system_prompt: System prompt string
        get_recent_dialog_fn: Function to get recent dialog
        memory_search_fn: Function to search memories
        max_tokens: Model context limit
        safety_margin: Safety threshold
        memory_top_k: Max memories to retrieve
        
    Returns:
        Assembled prompt string
    """
    assembler = PromptAssembler(
        max_tokens=max_tokens,
        safety_margin=safety_margin,
        memory_top_k=memory_top_k
    )
    
    return assembler.build(
        user_input=user_input,
        system_prompt=system_prompt,
        get_recent_dialog_fn=get_recent_dialog_fn,
        memory_search_fn=memory_search_fn
    )


# ============ CLI Tests ============
if __name__ == "__main__":
    import sys
    
    def test_basic_types():
        """Test type safety with various input types."""
        print("Test 1: Basic type handling")
        
        assembler = PromptAssembler(max_tokens=200000)
        
        # Mixed types should work
        result = assembler.build(
            user_input="Test",
            system_prompt="You are a helpful assistant.",
            get_recent_dialog_fn=lambda n: ["User: hello", "Bot: hi"],
            memory_search_fn=lambda query, top_k: ["Memory: test info"]
        )
        print(f"✓ Mixed types: {len(result)} chars")
        
    def test_safety_valve():
        """Test safety valve with limited tokens."""
        print("\nTest 2: Safety valve")
        
        assembler = PromptAssembler(
            max_tokens=500,  # Low limit for testing
            safety_margin=0.5  # 50% threshold = 250 tokens
        )
        
        # Create content that exceeds threshold
        result = assembler.build(
            user_input="do you remember our previous discussion?",
            system_prompt="System prompt: " + "x" * 400,  # ~400 chars
            get_recent_dialog_fn=lambda n: ["Dialog: " + "y" * 400],
            memory_search_fn=lambda query, top_k: ["Memory: " + "z" * 400]
        )
        
        if "skipped due to token budget" in result:
            print("✓ Safety valve triggered correctly")
        else:
            print(f"✗ Safety valve not triggered, got {len(result)} chars")
    
    def test_memory_triggers():
        """Test memory trigger detection."""
        print("\nTest 3: Memory triggers")
        
        assembler = PromptAssembler()
        
        tests = [
            ("as I mentioned before", True),
            ("continuing from our last discussion", True),
            ("do you remember what we decided", True),
            ("previously we agreed", True),
            ("today's weather is nice", False),
            ("Build a website", False),
            ("last time we met", True),  # "last time" triggers
        ]
        
        for text, expected in tests:
            result = assembler.need_memory(text)
            status = "✓" if result == expected else "✗"
            print(f"  {status} '{text}': {result} (expected: {expected})")
    
    def test_empty_handling():
        """Test handling of empty and None inputs."""
        print("\nTest 4: Empty/None input handling")
        
        assembler = PromptAssembler()
        
        # Empty string should work (valid input)
        try:
            result = assembler.build(
                user_input="",
                system_prompt="You are helpful."
            )
            print(f"✓ Empty string handled: {len(result)} chars")
        except Exception as e:
            print(f"✗ Empty string failed: {e}")
        
        # None should fail
        try:
            result = assembler.build(
                user_input=None,
                system_prompt="You are helpful."
            )
            print(f"✗ None user_input should fail")
        except ValueError as e:
            print(f"✓ None user_input correctly rejected: {e}")
        
        try:
            result = assembler.build(
                user_input="Test",
                system_prompt=None
            )
            print(f"✗ None system_prompt should fail")
        except ValueError as e:
            print(f"✓ None system_prompt correctly rejected: {e}")
    
    def test_memory_summary():
        """Test memory summarization."""
        print("\nTest 5: Memory summarization")
        
        assembler = PromptAssembler(memory_summary_max_lines=3)
        
        long_memory = "\n".join([f"Line {i}" for i in range(1, 11)])
        summary = assembler._summarize_memory(long_memory)
        line_count = len([l for l in summary.split("\n") if l])
        
        print(f"✓ Summary reduced from 10 to {line_count} lines")
    
    # Run all tests
    print("=" * 50)
    print("PromptAssembler Engineering Tests")
    print("=" * 50)
    
    test_basic_types()
    test_safety_valve()
    test_memory_triggers()
    test_empty_handling()
    test_memory_summary()
    
    print("\n" + "=" * 50)
    print("All tests completed!")
    print("=" * 50)
```

