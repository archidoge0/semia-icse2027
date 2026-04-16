---
name: Compress
description: Compress text semantically with iterative validation, anchor checksums, and verified information preservation.
---

## ⚠️ Important Limitations

**This is SEMANTIC compression, not bit-perfect lossless.**
- L1-L2: Verified reconstruction, production-ready
- L3-L4: Experimental, may lose subtle information
- **Never use for:** Medical dosages, legal text, financial figures, safety-critical data

---

## The Validation Loop

```
1. Compress original O → compressed C
2. Extract anchors from O (entities, numbers, dates)
3. Reconstruct C → R (without seeing O)
4. Verify: anchors match + semantic diff
5. If mismatch → refine C with missing info
6. Repeat until validated (max 3 iterations)
```

**Convergence = verified. No convergence after 3 rounds = level too aggressive.**

---

## Quick Reference

| Task | Load |
|------|------|
| Compression levels (L1-L4) | `levels.md` |
| Validation algorithm details | `validation.md` |
| Format-specific strategies | `formats.md` |
| Token budgeting and metrics | `metrics.md` |

---

## Compression Levels

| Level | Ratio | Reliability | Use Case |
|-------|-------|-------------|----------|
| L1 | ~0.8x | ✅ High | Production, human-readable |
| L2 | ~0.5x | ✅ Good | System prompts, repeated use |
| L3 | ~0.3x | ⚠️ Moderate | Experimental, review output |
| L4 | ~0.15x | ⚠️ Low | Research only, expect losses |

---

## Anchor Checksum System

Before compression, extract critical facts:
```
[ANCHORS: 3 people, $42,000, 2024-03-15, "Project Alpha"]
```

Reconstruction MUST reproduce these exactly. If anchors mismatch → compression failed.

---

## Core Rules

1. **Always validate** — Never trust compression without reconstruction test
2. **Use anchors** — Extract numbers, names, dates before compressing
3. **Cap at L2 for production** — L3-L4 are experimental
4. **Report confidence** — Include iteration count and anchor match rate
5. **Independent verification** — Consider different model for reconstruction

---

## Cost-Benefit Reality

Each compression costs 3-4 LLM calls. Break-even calculation:
```
break_even_retrievals = compression_tokens / saved_tokens_per_use
```

**Only cost-effective if:** You'll retrieve the compressed content 6-8+ times.

For one-time use → just use the original text.

---

## Before Compressing

- [ ] Content type is NOT safety-critical
- [ ] Target level chosen (L1-L2 recommended)
- [ ] Anchors identified (numbers, names, dates)
- [ ] ROI makes sense (multiple retrievals expected)

## [Additional Markdown]

### formats.md

# Format-Specific Compression

## Code

**Strategy:** Structure-aware compression

- Remove comments (store separately if needed)
- Shorten variable names with mapping table
- Collapse whitespace
- Use function signatures as anchors
- Preserve import/dependency order

```python
# Original
def calculate_monthly_payment(principal, annual_rate, years):
    monthly_rate = annual_rate / 12
    num_payments = years * 12
    return principal * (monthly_rate * (1 + monthly_rate)**num_payments) / ((1 + monthly_rate)**num_payments - 1)

# L2 Compressed
# MAP: p=principal, r=annual_rate, y=years, mr=monthly_rate, n=num_payments
def calc_mp(p,r,y): mr=r/12; n=y*12; return p*(mr*(1+mr)**n)/((1+mr)**n-1)
```

---

## Markdown/Documentation

**Strategy:** Structural preservation

- Keep headers as anchors
- Compress body text per level
- Preserve code blocks separately
- Tables → compact notation

```markdown
# Original
## Installation
To install the package, run the following command in your terminal:
```bash
npm install mypackage
```

# L2 Compressed
## Installation
Install: `npm i mypackage`
```

---

## System Prompts

**Strategy:** Instruction preservation

- Keep all imperatives intact
- Compress examples aggressively
- Use numbered rules
- Abbreviate repeated patterns

```
# Original (250 tokens)
You are a helpful assistant. When the user asks a question, you should:
1. First, understand what they're asking
2. Then, provide a clear and concise answer
3. If you're not sure, say so rather than making things up
Always be polite and professional.

# L2 Compressed (80 tokens)
Helpful assistant. On questions: 1)understand 2)answer clearly 3)if unsure→say so. Be polite+professional.
```

---

## JSON/Config

**Strategy:** Key preservation

- Shorten keys with mapping
- Remove optional/default values
- Collapse nested structures

```json
// Original
{
  "configuration": {
    "database": {
      "host": "localhost",
      "port": 5432,
      "username": "admin"
    }
  }
}

// L3 Compressed + MAP
// MAP: cfg=configuration, db=database, h=host, p=port, u=username
{"cfg":{"db":{"h":"localhost","p":5432,"u":"admin"}}}
```

---

## Conversation History

**Strategy:** Turn-based compression

- Speaker tags: `U:` (user), `A:` (assistant)
- Collapse pleasantries
- Keep decisions and facts
- Remove filler turns

```
# Original
User: Hi there! How are you doing today?
Assistant: Hello! I'm doing well, thank you for asking. How can I help you today?
User: I need help with my Python code. I'm getting an error.
Assistant: I'd be happy to help! What error are you seeing?
User: It says "IndexError: list index out of range"

# L2 Compressed
U: help w/ Python err
A: what error?
U: IndexError: list index out of range
```

---

## Format Detection

Auto-detect and apply appropriate strategy:

| Pattern | Format |
|---------|--------|
| `def `, `function `, `class ` | Code |
| `# `, `## `, `- ` | Markdown |
| `{` + `"` | JSON |
| `User:`, `Human:`, `Assistant:` | Conversation |
| Imperatives, rules | System prompt |

### levels.md

# Compression Levels

## L1: Light (~0.8x ratio)

**Human-readable, minimal changes.**

Techniques:
- Remove filler words ("basically", "actually", "in order to")
- Normalize whitespace
- Collapse redundant phrasing
- Remove obvious context ("as mentioned above")

Example:
```
Original: "In order to successfully complete the task, you will basically need to..."
L1: "To complete the task, you need to..."
```

---

## L2: Moderate (~0.5x ratio)

**Abbreviations and shortcuts, still scannable by humans.**

Techniques:
- Common abbreviations (usr, req, resp, cfg, fn, var)
- Pronoun chains (replace repeated nouns)
- Implicit context (remove when recoverable)
- Numbered references instead of repeating

Example:
```
Original: "The user sends a request to the server. The server processes the request and returns a response to the user."
L2: "Usr→srv req. Srv processes, returns resp→usr."
```

---

## L3: Dense (~0.3x ratio)

**Structured notation, AI-preferred but humans can decode with effort.**

Techniques:
- Relationship notation: `A→B`, `X∈Y`, `P⊃Q`
- Entity codes: `[E1]=User`, `[E2]=Server`
- Compressed templates: `{action}({agent},{target},{result})`
- Remove all redundancy

Example:
```
Original: Full API documentation with examples
L3: "EP:/users POST{name,email}→201{id,created} | GET{id}→200{user} | ERR:400invalid,404notfound"
```

---

## L4: Maximum (~0.15x ratio)

**Pure semantic encoding, requires LLM to decode. Not human-readable.**

Techniques:
- Entity-relationship graphs
- Semantic triples
- Domain-specific micro-languages
- Reference tables + indices

Example:
```
Original: Multi-page technical specification
L4: "§[1:cfg,2:api,3:err] E{U,S,D,R} R{U→S:auth,S→D:qry,D→R:fmt} F{1.2.a,1.2.b,2.1.c}"
```

**Warning:** L4 requires decompression prompt. Store separately.

---

## Choosing a Level

| Scenario | Level |
|----------|-------|
| Team docs (humans will read) | L1 |
| System prompts (repeated use) | L2 |
| Context injection (fit more in) | L3 |
| Long-term storage (max savings) | L4 |
| Unknown future use | L2 (safe default) |

### metrics.md

# Metrics and Token Budgeting

## Measuring Compression

### Primary Metrics

| Metric | Formula | Target |
|--------|---------|--------|
| Compression ratio | `len(compressed) / len(original)` | Depends on level |
| Token reduction | `original_tokens - compressed_tokens` | Higher = better |
| Validation score | `matched_facts / total_facts` | Must be 1.0 |
| Iterations needed | Count of refine loops | ≤3 |

### Expected Ratios by Level

| Level | Token Ratio | Character Ratio |
|-------|-------------|-----------------|
| L1 | 0.75-0.85 | 0.70-0.80 |
| L2 | 0.45-0.55 | 0.40-0.50 |
| L3 | 0.25-0.35 | 0.20-0.30 |
| L4 | 0.10-0.20 | 0.08-0.15 |

---

## Fit to Budget

When you need to fit content into a token limit:

```
function fit_to_budget(content, max_tokens):
    current_tokens = count_tokens(content)
    
    if current_tokens <= max_tokens:
        return content  # Already fits
    
    # Calculate required ratio
    required_ratio = max_tokens / current_tokens
    
    # Select appropriate level
    if required_ratio > 0.75: level = L1
    elif required_ratio > 0.45: level = L2
    elif required_ratio > 0.25: level = L3
    else: level = L4
    
    compressed = compress_lossless(content, level)
    
    if count_tokens(compressed) > max_tokens:
        # Need to chunk or escalate
        return chunk_and_compress(content, max_tokens)
    
    return compressed
```

---

## Cost Estimation

For API cost planning:

```
Monthly savings = (original_tokens - compressed_tokens) × requests_per_month × cost_per_token

Example:
- System prompt: 2000 tokens → 800 tokens (L2)
- Savings per request: 1200 tokens
- 10,000 requests/month at $0.01/1K tokens
- Monthly savings: 1200 × 10,000 × $0.00001 = $120
```

---

## Compression Report Template

```
═══════════════════════════════════════
COMPRESSION REPORT
═══════════════════════════════════════

Input
  Type: [code/markdown/prompt/json/conversation]
  Tokens: [X]
  Characters: [Y]

Output
  Level: [L1/L2/L3/L4]
  Tokens: [X']
  Characters: [Y']

Performance
  Token ratio: [X'/X] ([%] reduction)
  Iterations: [N]
  Validation: [PASS/FAIL]

Preservation Check
  ✓ Entities: [N/N]
  ✓ Numbers: [N/N]
  ✓ Relationships: [N/N]
  ✓ Logic flow: [intact/modified]

[If applicable]
Mapping table stored: [location]
Decompression prompt: [included/separate]
═══════════════════════════════════════
```

---

## Incremental Compression

For versioned content:

```
v1: Full compression → store as base
v2: Compress only delta from v1
v3: Compress only delta from v2
...

Reconstruction: base + delta1 + delta2 + ...
```

Storage savings: ~70% vs independent compression

---

## Quality Thresholds

| Metric | Minimum | Warning | Fail |
|--------|---------|---------|------|
| Validation score | 1.0 | <1.0 | <0.95 |
| Iterations | ≤3 | 4 | ≥5 |
| Entity match | 100% | <100% | <95% |
| Number match | 100% | <100% | <100% |

### validation.md

# Validation Algorithm

## The Core Loop

```
function compress_lossless(original, target_level):
    compressed = compress(original, target_level)
    
    for iteration in 1..MAX_ITERATIONS:
        reconstructed = decompress(compressed)  # No access to original
        diff = semantic_diff(original, reconstructed)
        
        if diff.is_empty():
            return compressed  # Success: lossless
        
        # Refine: add missing information
        compressed = refine(compressed, diff.missing)
    
    # Failed to converge
    if target_level > L1:
        return compress_lossless(original, target_level - 1)
    else:
        return original  # Cannot compress losslessly
```

---

## Semantic Diff

Not just string comparison. Check:

### Must Match 100%
- Named entities (people, places, products)
- Numbers and measurements
- Dates and times
- Relationships between entities
- Causal chains (A causes B)
- Conditions and constraints

### Allowed to Differ
- Word choice (synonyms OK)
- Sentence structure
- Formatting
- Filler words

---

## Diff Commands

```bash
# Quick check: character diff
diff <(echo "$original") <(echo "$reconstructed")

# Semantic check: extract key facts
extract_entities "$original" > /tmp/orig_ents
extract_entities "$reconstructed" > /tmp/recon_ents
diff /tmp/orig_ents /tmp/recon_ents
```

---

## Refinement Strategy

When diff shows missing info:

1. **Identify gap type**
   - Missing entity → Add to entity table
   - Missing relationship → Add to relation graph
   - Missing detail → Expand abbreviated section

2. **Targeted addition**
   - Don't recompress everything
   - Inject only the missing piece
   - Re-validate just that section

3. **Format preservation**
   - Keep same compression notation
   - Maintain consistency with existing compressed text

---

## Convergence Metrics

| Iterations | Assessment |
|------------|------------|
| 1 | Excellent compression prompt |
| 2 | Normal |
| 3 | Borderline, consider lower level |
| >3 | Level too aggressive, auto-downgrade |

---

## Validation Report

After successful compression, output:

```
Compression Report
==================
Original: 4,521 tokens
Compressed: 1,806 tokens
Ratio: 0.40 (L2)
Iterations: 2
Validation: PASS

Entities preserved: 47/47 ✓
Numbers preserved: 12/12 ✓
Relationships preserved: 23/23 ✓
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "compress",
  "displayName": "Compress",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770943255635,
    "commit": "https://github.com/openclaw/skills/commit/f25eb978668a534cf022a85b50667dc3b345c3b2"
  },
  "history": []
}
```

