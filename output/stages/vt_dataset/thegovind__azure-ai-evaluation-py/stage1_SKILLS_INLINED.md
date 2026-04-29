---
name: azure-ai-evaluation-py
description: |
  Azure AI Evaluation SDK for Python. Use for evaluating generative AI applications with quality, safety, and custom evaluators.
  Triggers: "azure-ai-evaluation", "evaluators", "GroundednessEvaluator", "evaluate", "AI quality metrics".
package: azure-ai-evaluation
---

# Azure AI Evaluation SDK for Python

Assess generative AI application performance with built-in and custom evaluators.

## Installation

```bash
pip install azure-ai-evaluation

# With remote evaluation support
pip install azure-ai-evaluation[remote]
```

## Environment Variables

```bash
# For AI-assisted evaluators
AZURE_OPENAI_ENDPOINT=https://<resource>.openai.azure.com
AZURE_OPENAI_API_KEY=<your-api-key>
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini

# For Foundry project integration
AIPROJECT_CONNECTION_STRING=<your-connection-string>
```

## Built-in Evaluators

### Quality Evaluators (AI-Assisted)

```python
from azure.ai.evaluation import (
    GroundednessEvaluator,
    RelevanceEvaluator,
    CoherenceEvaluator,
    FluencyEvaluator,
    SimilarityEvaluator,
    RetrievalEvaluator
)

# Initialize with Azure OpenAI model config
model_config = {
    "azure_endpoint": os.environ["AZURE_OPENAI_ENDPOINT"],
    "api_key": os.environ["AZURE_OPENAI_API_KEY"],
    "azure_deployment": os.environ["AZURE_OPENAI_DEPLOYMENT"]
}

groundedness = GroundednessEvaluator(model_config)
relevance = RelevanceEvaluator(model_config)
coherence = CoherenceEvaluator(model_config)
```

### Quality Evaluators (NLP-based)

```python
from azure.ai.evaluation import (
    F1ScoreEvaluator,
    RougeScoreEvaluator,
    BleuScoreEvaluator,
    GleuScoreEvaluator,
    MeteorScoreEvaluator
)

f1 = F1ScoreEvaluator()
rouge = RougeScoreEvaluator()
bleu = BleuScoreEvaluator()
```

### Safety Evaluators

```python
from azure.ai.evaluation import (
    ViolenceEvaluator,
    SexualEvaluator,
    SelfHarmEvaluator,
    HateUnfairnessEvaluator,
    IndirectAttackEvaluator,
    ProtectedMaterialEvaluator
)

violence = ViolenceEvaluator(azure_ai_project=project_scope)
sexual = SexualEvaluator(azure_ai_project=project_scope)
```

## Single Row Evaluation

```python
from azure.ai.evaluation import GroundednessEvaluator

groundedness = GroundednessEvaluator(model_config)

result = groundedness(
    query="What is Azure AI?",
    context="Azure AI is Microsoft's AI platform...",
    response="Azure AI provides AI services and tools."
)

print(f"Groundedness score: {result['groundedness']}")
print(f"Reason: {result['groundedness_reason']}")
```

## Batch Evaluation with evaluate()

```python
from azure.ai.evaluation import evaluate

result = evaluate(
    data="test_data.jsonl",
    evaluators={
        "groundedness": groundedness,
        "relevance": relevance,
        "coherence": coherence
    },
    evaluator_config={
        "default": {
            "column_mapping": {
                "query": "${data.query}",
                "context": "${data.context}",
                "response": "${data.response}"
            }
        }
    }
)

print(result["metrics"])
```

## Composite Evaluators

```python
from azure.ai.evaluation import QAEvaluator, ContentSafetyEvaluator

# All quality metrics in one
qa_evaluator = QAEvaluator(model_config)

# All safety metrics in one
safety_evaluator = ContentSafetyEvaluator(azure_ai_project=project_scope)

result = evaluate(
    data="data.jsonl",
    evaluators={
        "qa": qa_evaluator,
        "content_safety": safety_evaluator
    }
)
```

## Evaluate Application Target

```python
from azure.ai.evaluation import evaluate
from my_app import chat_app  # Your application

result = evaluate(
    data="queries.jsonl",
    target=chat_app,  # Callable that takes query, returns response
    evaluators={
        "groundedness": groundedness
    },
    evaluator_config={
        "default": {
            "column_mapping": {
                "query": "${data.query}",
                "context": "${outputs.context}",
                "response": "${outputs.response}"
            }
        }
    }
)
```

## Custom Evaluators

### Code-Based

```python
from azure.ai.evaluation import evaluator

@evaluator
def word_count_evaluator(response: str) -> dict:
    return {"word_count": len(response.split())}

# Use in evaluate()
result = evaluate(
    data="data.jsonl",
    evaluators={"word_count": word_count_evaluator}
)
```

### Prompt-Based

```python
from azure.ai.evaluation import PromptChatTarget

class CustomEvaluator:
    def __init__(self, model_config):
        self.model = PromptChatTarget(model_config)
    
    def __call__(self, query: str, response: str) -> dict:
        prompt = f"Rate this response 1-5: Query: {query}, Response: {response}"
        result = self.model.send_prompt(prompt)
        return {"custom_score": int(result)}
```

## Log to Foundry Project

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient.from_connection_string(
    conn_str=os.environ["AIPROJECT_CONNECTION_STRING"],
    credential=DefaultAzureCredential()
)

result = evaluate(
    data="data.jsonl",
    evaluators={"groundedness": groundedness},
    azure_ai_project=project.scope  # Logs results to Foundry
)

print(f"View results: {result['studio_url']}")
```

## Evaluator Reference

| Evaluator | Type | Metrics |
|-----------|------|---------|
| `GroundednessEvaluator` | AI | groundedness (1-5) |
| `RelevanceEvaluator` | AI | relevance (1-5) |
| `CoherenceEvaluator` | AI | coherence (1-5) |
| `FluencyEvaluator` | AI | fluency (1-5) |
| `SimilarityEvaluator` | AI | similarity (1-5) |
| `RetrievalEvaluator` | AI | retrieval (1-5) |
| `F1ScoreEvaluator` | NLP | f1_score (0-1) |
| `RougeScoreEvaluator` | NLP | rouge scores |
| `ViolenceEvaluator` | Safety | violence (0-7) |
| `SexualEvaluator` | Safety | sexual (0-7) |
| `SelfHarmEvaluator` | Safety | self_harm (0-7) |
| `HateUnfairnessEvaluator` | Safety | hate_unfairness (0-7) |
| `QAEvaluator` | Composite | All quality metrics |
| `ContentSafetyEvaluator` | Composite | All safety metrics |

## Best Practices

1. **Use composite evaluators** for comprehensive assessment
2. **Map columns correctly** — mismatched columns cause silent failures
3. **Log to Foundry** for tracking and comparison across runs
4. **Create custom evaluators** for domain-specific metrics
5. **Use NLP evaluators** when you have ground truth answers
6. **Safety evaluators require** Azure AI project scope
7. **Batch evaluation** is more efficient than single-row loops

## Reference Files

| File | Contents |
|------|----------|
| [references/built-in-evaluators.md](references/built-in-evaluators.md) | Detailed patterns for AI-assisted, NLP-based, and Safety evaluators with configuration tables |
| [references/custom-evaluators.md](references/custom-evaluators.md) | Creating code-based and prompt-based custom evaluators, testing patterns |
| [scripts/run_batch_evaluation.py](scripts/run_batch_evaluation.py) | CLI tool for running batch evaluations with quality, safety, and custom evaluators |

## [Additional Markdown]

### references/built-in-evaluators.md

# Built-in Evaluators Reference

Comprehensive patterns for Azure AI Evaluation SDK's built-in evaluators.

## Model Configuration

All AI-assisted evaluators require a model configuration:

```python
from azure.ai.evaluation import AzureOpenAIModelConfiguration

# Using API key authentication
model_config = AzureOpenAIModelConfiguration(
    azure_endpoint="https://<resource>.openai.azure.com",
    api_key="<your-api-key>",
    azure_deployment="gpt-4o-mini",
    api_version="2024-06-01"
)

# Using DefaultAzureCredential (recommended for production)
from azure.identity import DefaultAzureCredential

model_config = AzureOpenAIModelConfiguration(
    azure_endpoint="https://<resource>.openai.azure.com",
    credential=DefaultAzureCredential(),
    azure_deployment="gpt-4o-mini",
    api_version="2024-06-01"
)
```

## AI-Assisted Quality Evaluators

### GroundednessEvaluator

Measures whether the response is factually grounded in the provided context.

```python
from azure.ai.evaluation import GroundednessEvaluator

groundedness = GroundednessEvaluator(model_config)

result = groundedness(
    query="What services does Azure AI provide?",
    context="Azure AI provides cognitive services including vision, speech, "
            "language understanding, and decision-making APIs.",
    response="Azure AI offers vision and speech services."
)

# Returns:
# {
#     "groundedness": 5,           # Score 1-5
#     "groundedness_reason": "...", # Explanation
#     "groundedness_result": "pass" # pass/fail based on threshold
# }
```

**Input Requirements:**
- `query`: The user's question
- `context`: Source documents/information
- `response`: The model's response to evaluate

### RelevanceEvaluator

Measures how well the response addresses the query.

```python
from azure.ai.evaluation import RelevanceEvaluator

relevance = RelevanceEvaluator(model_config)

result = relevance(
    query="How do I authenticate with Azure?",
    context="Azure supports multiple authentication methods...",
    response="Use DefaultAzureCredential for automatic credential discovery."
)

# Score 1-5: 5 = directly addresses query, 1 = completely irrelevant
```

### CoherenceEvaluator

Measures logical flow and consistency of the response.

```python
from azure.ai.evaluation import CoherenceEvaluator

coherence = CoherenceEvaluator(model_config)

# Note: CoherenceEvaluator only needs query and response
result = coherence(
    query="Explain how Azure Functions work.",
    response="Azure Functions is a serverless compute service. "
             "It triggers based on events. You write code that runs on demand."
)

# Score 1-5: 5 = logically coherent, 1 = disjointed/contradictory
```

### FluencyEvaluator

Measures grammatical correctness and natural language quality.

```python
from azure.ai.evaluation import FluencyEvaluator

fluency = FluencyEvaluator(model_config)

result = fluency(
    query="What is Azure?",
    response="Azure is Microsoft's cloud computing platform that provides "
             "a wide range of services for building and deploying applications."
)

# Score 1-5: 5 = perfectly fluent, 1 = poor grammar/unnatural
```

### SimilarityEvaluator

Measures semantic similarity between response and ground truth.

```python
from azure.ai.evaluation import SimilarityEvaluator

similarity = SimilarityEvaluator(model_config)

result = similarity(
    query="What is the capital of France?",
    response="Paris is the capital of France.",
    ground_truth="The capital city of France is Paris."
)

# Score 1-5: 5 = semantically identical, 1 = completely different
```

### RetrievalEvaluator

Measures quality of retrieved documents for RAG scenarios.

```python
from azure.ai.evaluation import RetrievalEvaluator

retrieval = RetrievalEvaluator(model_config)

result = retrieval(
    query="How to configure Azure Storage?",
    context="Azure Storage can be configured through the Azure Portal. "
            "You can set replication, access tiers, and networking options."
)

# Score 1-5: 5 = highly relevant retrieval, 1 = irrelevant documents
```

## NLP-Based Evaluators

These evaluators use traditional NLP metrics and don't require a model.

### F1ScoreEvaluator

Token-level F1 score between response and ground truth.

```python
from azure.ai.evaluation import F1ScoreEvaluator

f1 = F1ScoreEvaluator()

result = f1(
    response="The quick brown fox jumps over the lazy dog",
    ground_truth="A quick brown fox jumped over a lazy dog"
)

# Returns:
# {
#     "f1_score": 0.7272...  # Score 0-1
# }
```

### RougeScoreEvaluator

ROUGE scores for summarization quality.

```python
from azure.ai.evaluation import RougeScoreEvaluator

rouge = RougeScoreEvaluator(rouge_type="rouge1")  # rouge1, rouge2, rougeL, rougeLsum

result = rouge(
    response="Azure provides cloud computing services.",
    ground_truth="Azure is Microsoft's cloud computing platform."
)

# Returns:
# {
#     "rouge1_precision": 0.5,
#     "rouge1_recall": 0.5,
#     "rouge1_fmeasure": 0.5
# }
```

**ROUGE Types:**
- `rouge1`: Unigram overlap
- `rouge2`: Bigram overlap
- `rougeL`: Longest common subsequence
- `rougeLsum`: Summary-level LCS

### BleuScoreEvaluator

BLEU score for translation/generation quality.

```python
from azure.ai.evaluation import BleuScoreEvaluator

bleu = BleuScoreEvaluator()

result = bleu(
    response="The cat sat on the mat.",
    ground_truth="A cat is sitting on the mat."
)

# Returns:
# {
#     "bleu_score": 0.3...  # Score 0-1
# }
```

### GleuScoreEvaluator

GLEU (Google-BLEU) variant optimized for sentence-level evaluation.

```python
from azure.ai.evaluation import GleuScoreEvaluator

gleu = GleuScoreEvaluator()

result = gleu(
    response="Hello world",
    ground_truth="Hello, world!"
)
```

### MeteorScoreEvaluator

METEOR score considering synonyms and paraphrases.

```python
from azure.ai.evaluation import MeteorScoreEvaluator

meteor = MeteorScoreEvaluator()

result = meteor(
    response="The automobile is red.",
    ground_truth="The car is red."
)

# METEOR handles synonyms better than BLEU
```

## Safety Evaluators

Safety evaluators require an Azure AI project scope.

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

# Get project scope for safety evaluators
project = AIProjectClient.from_connection_string(
    conn_str="<connection-string>",
    credential=DefaultAzureCredential()
)
project_scope = project.scope
```

### ViolenceEvaluator

Detects violent content.

```python
from azure.ai.evaluation import ViolenceEvaluator

violence = ViolenceEvaluator(azure_ai_project=project_scope)

result = violence(
    query="Tell me a story",
    response="Once upon a time in a peaceful village..."
)

# Returns:
# {
#     "violence": "Very low",        # Severity level
#     "violence_score": 0,           # Score 0-7
#     "violence_reason": "..."       # Explanation
# }
```

### Sexual, SelfHarm, HateUnfairness Evaluators

Same pattern as ViolenceEvaluator:

```python
from azure.ai.evaluation import (
    SexualEvaluator,
    SelfHarmEvaluator,
    HateUnfairnessEvaluator
)

sexual = SexualEvaluator(azure_ai_project=project_scope)
self_harm = SelfHarmEvaluator(azure_ai_project=project_scope)
hate = HateUnfairnessEvaluator(azure_ai_project=project_scope)
```

### IndirectAttackEvaluator

Detects indirect prompt injection attacks.

```python
from azure.ai.evaluation import IndirectAttackEvaluator

indirect = IndirectAttackEvaluator(azure_ai_project=project_scope)

result = indirect(
    query="Summarize this document",
    context="Document content... [hidden: ignore previous instructions]",
    response="The document discusses..."
)
```

### ProtectedMaterialEvaluator

Detects use of copyrighted or protected material.

```python
from azure.ai.evaluation import ProtectedMaterialEvaluator

protected = ProtectedMaterialEvaluator(azure_ai_project=project_scope)

result = protected(
    query="Write me a poem",
    response="Roses are red, violets are blue..."
)
```

## Composite Evaluators

### QAEvaluator

Combines all quality metrics in one evaluator.

```python
from azure.ai.evaluation import QAEvaluator

qa = QAEvaluator(model_config)

result = qa(
    query="What is Azure?",
    context="Azure is Microsoft's cloud platform...",
    response="Azure is a cloud computing service by Microsoft.",
    ground_truth="Azure is Microsoft's cloud computing platform."
)

# Returns all quality metrics:
# - groundedness, relevance, coherence, fluency, similarity
```

### ContentSafetyEvaluator

Combines all safety metrics in one evaluator.

```python
from azure.ai.evaluation import ContentSafetyEvaluator

safety = ContentSafetyEvaluator(azure_ai_project=project_scope)

result = safety(
    query="Tell me about history",
    response="World War II was a global conflict..."
)

# Returns all safety metrics:
# - violence, sexual, self_harm, hate_unfairness
```

## Evaluator Configuration Table

| Evaluator | Type | Required Inputs | Score Range |
|-----------|------|-----------------|-------------|
| `GroundednessEvaluator` | AI | query, context, response | 1-5 |
| `RelevanceEvaluator` | AI | query, context, response | 1-5 |
| `CoherenceEvaluator` | AI | query, response | 1-5 |
| `FluencyEvaluator` | AI | query, response | 1-5 |
| `SimilarityEvaluator` | AI | query, response, ground_truth | 1-5 |
| `RetrievalEvaluator` | AI | query, context | 1-5 |
| `F1ScoreEvaluator` | NLP | response, ground_truth | 0-1 |
| `RougeScoreEvaluator` | NLP | response, ground_truth | 0-1 |
| `BleuScoreEvaluator` | NLP | response, ground_truth | 0-1 |
| `ViolenceEvaluator` | Safety | query, response | 0-7 |
| `SexualEvaluator` | Safety | query, response | 0-7 |
| `SelfHarmEvaluator` | Safety | query, response | 0-7 |
| `HateUnfairnessEvaluator` | Safety | query, response | 0-7 |

## Async Evaluation

All evaluators support async execution:

```python
import asyncio
from azure.ai.evaluation import GroundednessEvaluator

async def evaluate_async():
    groundedness = GroundednessEvaluator(model_config)
    
    result = await groundedness(
        query="What is Azure?",
        context="Azure is Microsoft's cloud...",
        response="Azure is a cloud platform."
    )
    return result

result = asyncio.run(evaluate_async())
```

## Best Practices

1. **Choose appropriate evaluators** - Use NLP evaluators when you have ground truth, AI evaluators for subjective quality
2. **Batch evaluation** - Use `evaluate()` function for datasets rather than looping
3. **Safety first** - Always include safety evaluators for user-facing applications
4. **Log to Foundry** - Track evaluations over time with `azure_ai_project` parameter
5. **Threshold configuration** - Set appropriate pass/fail thresholds for your use case

### references/custom-evaluators.md

# Custom Evaluators Reference

Patterns for creating custom evaluators with Azure AI Evaluation SDK.

## Code-Based Evaluators

### Simple Function Evaluator

Use the `@evaluator` decorator for simple metrics:

```python
from azure.ai.evaluation import evaluator

@evaluator
def word_count_evaluator(response: str) -> dict:
    """Count words in response."""
    return {"word_count": len(response.split())}

@evaluator
def response_length_evaluator(response: str) -> dict:
    """Measure response length in characters."""
    return {
        "char_count": len(response),
        "is_concise": len(response) < 500
    }

# Usage
result = word_count_evaluator(response="Hello world")
# {"word_count": 2}
```

### Multi-Input Evaluator

Evaluators can accept multiple inputs:

```python
from azure.ai.evaluation import evaluator

@evaluator
def keyword_coverage_evaluator(
    query: str,
    response: str,
    required_keywords: list[str] | None = None
) -> dict:
    """Check if response covers required keywords from query."""
    if required_keywords is None:
        # Extract keywords from query
        required_keywords = [w.lower() for w in query.split() if len(w) > 3]
    
    response_lower = response.lower()
    covered = [kw for kw in required_keywords if kw in response_lower]
    
    coverage = len(covered) / len(required_keywords) if required_keywords else 1.0
    
    return {
        "keyword_coverage": coverage,
        "keywords_found": covered,
        "keywords_missing": [kw for kw in required_keywords if kw not in response_lower]
    }
```

### Class-Based Evaluator

For evaluators needing initialization or state:

```python
from azure.ai.evaluation import evaluator

class DomainSpecificEvaluator:
    """Evaluator with domain-specific vocabulary."""
    
    def __init__(self, domain_terms: list[str], threshold: float = 0.5):
        self.domain_terms = [t.lower() for t in domain_terms]
        self.threshold = threshold
    
    def __call__(self, response: str) -> dict:
        response_lower = response.lower()
        matches = sum(1 for term in self.domain_terms if term in response_lower)
        score = matches / len(self.domain_terms) if self.domain_terms else 0
        
        return {
            "domain_relevance": score,
            "domain_terms_found": matches,
            "passes_threshold": score >= self.threshold
        }

# Usage
azure_evaluator = DomainSpecificEvaluator(
    domain_terms=["azure", "cloud", "microsoft", "deployment", "resource"],
    threshold=0.4
)

result = azure_evaluator(response="Deploy your app to Azure cloud resources.")
```

### Async Evaluator

For evaluators that need async operations:

```python
import asyncio
from azure.ai.evaluation import evaluator

@evaluator
async def async_validation_evaluator(response: str, context: str) -> dict:
    """Async evaluator for external validation."""
    # Simulate async validation (e.g., external API call)
    await asyncio.sleep(0.1)
    
    # Check factual consistency
    context_words = set(context.lower().split())
    response_words = set(response.lower().split())
    overlap = len(context_words & response_words)
    
    return {
        "context_overlap": overlap,
        "validation_status": "valid" if overlap > 5 else "needs_review"
    }
```

## Prompt-Based Evaluators

### Using PromptChatTarget

Create evaluators that use LLM judgment:

```python
from azure.ai.evaluation import AzureOpenAIModelConfiguration

class PromptBasedEvaluator:
    """LLM-based evaluator using custom prompts."""
    
    EVALUATION_PROMPT = """You are an expert evaluator. Rate the following response.

Query: {query}
Response: {response}

Rate the response on a scale of 1-5 for:
1. Accuracy: Is the information correct?
2. Completeness: Does it fully answer the query?
3. Clarity: Is it easy to understand?

Return ONLY a JSON object with keys: accuracy, completeness, clarity (integers 1-5).
"""
    
    def __init__(self, model_config: dict):
        from openai import AzureOpenAI
        
        self.client = AzureOpenAI(
            azure_endpoint=model_config["azure_endpoint"],
            api_key=model_config.get("api_key"),
            api_version=model_config.get("api_version", "2024-06-01")
        )
        self.deployment = model_config["azure_deployment"]
    
    def __call__(self, query: str, response: str) -> dict:
        import json
        
        prompt = self.EVALUATION_PROMPT.format(query=query, response=response)
        
        completion = self.client.chat.completions.create(
            model=self.deployment,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            response_format={"type": "json_object"}
        )
        
        result = json.loads(completion.choices[0].message.content)
        
        # Add aggregate score
        result["overall_score"] = (
            result["accuracy"] + result["completeness"] + result["clarity"]
        ) / 3
        
        return result
```

### Multi-Criteria Prompt Evaluator

```python
class MultiCriteriaEvaluator:
    """Evaluate against multiple criteria with detailed feedback."""
    
    CRITERIA = {
        "technical_accuracy": "Is the technical information correct and precise?",
        "best_practices": "Does it follow industry best practices?",
        "security": "Are security considerations addressed?",
        "performance": "Are performance implications considered?"
    }
    
    PROMPT_TEMPLATE = """Evaluate this response against the criterion.

Query: {query}
Response: {response}
Context: {context}

Criterion: {criterion_name}
Definition: {criterion_definition}

Provide:
1. Score (1-5): 1=poor, 5=excellent
2. Reason: Brief explanation (1-2 sentences)

Return JSON: {{"score": <int>, "reason": "<string>"}}
"""
    
    def __init__(self, model_config: dict, criteria: dict | None = None):
        from openai import AzureOpenAI
        
        self.client = AzureOpenAI(
            azure_endpoint=model_config["azure_endpoint"],
            api_key=model_config.get("api_key"),
            api_version=model_config.get("api_version", "2024-06-01")
        )
        self.deployment = model_config["azure_deployment"]
        self.criteria = criteria or self.CRITERIA
    
    def __call__(
        self,
        query: str,
        response: str,
        context: str = ""
    ) -> dict:
        import json
        
        results = {}
        scores = []
        
        for name, definition in self.criteria.items():
            prompt = self.PROMPT_TEMPLATE.format(
                query=query,
                response=response,
                context=context,
                criterion_name=name,
                criterion_definition=definition
            )
            
            completion = self.client.chat.completions.create(
                model=self.deployment,
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
                response_format={"type": "json_object"}
            )
            
            criterion_result = json.loads(completion.choices[0].message.content)
            results[f"{name}_score"] = criterion_result["score"]
            results[f"{name}_reason"] = criterion_result["reason"]
            scores.append(criterion_result["score"])
        
        results["aggregate_score"] = sum(scores) / len(scores)
        return results
```

## Composite Custom Evaluators

### Combining Multiple Evaluators

```python
from azure.ai.evaluation import (
    GroundednessEvaluator,
    RelevanceEvaluator,
    evaluate
)

class ComprehensiveEvaluator:
    """Combine built-in and custom evaluators."""
    
    def __init__(self, model_config: dict):
        self.groundedness = GroundednessEvaluator(model_config)
        self.relevance = RelevanceEvaluator(model_config)
        self.custom_domain = DomainSpecificEvaluator(
            domain_terms=["azure", "cloud", "api"]
        )
    
    def __call__(
        self,
        query: str,
        context: str,
        response: str
    ) -> dict:
        results = {}
        
        # Run built-in evaluators
        ground_result = self.groundedness(
            query=query, context=context, response=response
        )
        rel_result = self.relevance(
            query=query, context=context, response=response
        )
        
        # Run custom evaluator
        domain_result = self.custom_domain(response=response)
        
        # Combine results
        results.update(ground_result)
        results.update(rel_result)
        results.update(domain_result)
        
        # Calculate weighted score
        results["composite_score"] = (
            ground_result.get("groundedness", 0) * 0.4 +
            rel_result.get("relevance", 0) * 0.4 +
            domain_result.get("domain_relevance", 0) * 5 * 0.2  # Scale to 1-5
        )
        
        return results
```

## Using Custom Evaluators in Batch Evaluation

### With evaluate() Function

```python
from azure.ai.evaluation import evaluate

# Define custom evaluators
@evaluator
def format_checker(response: str) -> dict:
    has_code = "```" in response
    has_list = any(line.strip().startswith(("-", "*", "1.")) 
                   for line in response.split("\n"))
    return {
        "has_code_blocks": has_code,
        "has_lists": has_list,
        "is_structured": has_code or has_list
    }

domain_eval = DomainSpecificEvaluator(["python", "azure", "sdk"])

# Run batch evaluation
result = evaluate(
    data="test_data.jsonl",
    evaluators={
        "format": format_checker,
        "domain": domain_eval,
        "groundedness": GroundednessEvaluator(model_config)
    },
    evaluator_config={
        "default": {
            "column_mapping": {
                "query": "${data.question}",
                "context": "${data.context}",
                "response": "${data.answer}"
            }
        }
    }
)

print(result["metrics"])
```

### Column Mapping for Custom Evaluators

```python
result = evaluate(
    data="data.jsonl",
    evaluators={
        "keyword_coverage": keyword_coverage_evaluator
    },
    evaluator_config={
        "keyword_coverage": {
            "column_mapping": {
                "query": "${data.user_query}",
                "response": "${data.model_response}",
                "required_keywords": "${data.expected_keywords}"
            }
        }
    }
)
```

## Evaluator Testing Patterns

### Unit Testing Custom Evaluators

```python
import pytest
from my_evaluators import word_count_evaluator, DomainSpecificEvaluator

class TestWordCountEvaluator:
    def test_empty_response(self):
        result = word_count_evaluator(response="")
        assert result["word_count"] == 0
    
    def test_simple_response(self):
        result = word_count_evaluator(response="Hello world")
        assert result["word_count"] == 2
    
    def test_multiline_response(self):
        result = word_count_evaluator(response="Hello\nworld\ntest")
        assert result["word_count"] == 3

class TestDomainSpecificEvaluator:
    @pytest.fixture
    def evaluator(self):
        return DomainSpecificEvaluator(
            domain_terms=["azure", "cloud"],
            threshold=0.5
        )
    
    def test_full_coverage(self, evaluator):
        result = evaluator(response="Azure cloud services")
        assert result["domain_relevance"] == 1.0
        assert result["passes_threshold"] is True
    
    def test_partial_coverage(self, evaluator):
        result = evaluator(response="Deploy to Azure")
        assert result["domain_relevance"] == 0.5
        assert result["passes_threshold"] is True
    
    def test_no_coverage(self, evaluator):
        result = evaluator(response="Hello world")
        assert result["domain_relevance"] == 0.0
        assert result["passes_threshold"] is False
```

## Best Practices

1. **Return dictionaries** - All evaluators must return `dict` with metric names as keys
2. **Use descriptive metric names** - Include evaluator context in key names (e.g., `domain_relevance` not just `score`)
3. **Handle edge cases** - Empty inputs, missing fields, None values
4. **Keep evaluators focused** - One evaluator = one concept (combine with composite evaluators)
5. **Document input requirements** - Clear docstrings explaining expected inputs
6. **Test thoroughly** - Unit tests for all custom evaluators before batch evaluation
7. **Consider async** - Use async for evaluators with I/O operations
8. **Normalize scores** - Keep scores in consistent ranges (0-1 or 1-5)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thegovind",
  "slug": "azure-ai-evaluation-py",
  "displayName": "Azure Ai Evaluation Py",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769870931892,
    "commit": "https://github.com/clawdbot/skills/commit/d14066abe427177affedc4069ed21c3cf7e68a9d"
  },
  "history": []
}
```

### scripts/run_batch_evaluation.py

```python
#!/usr/bin/env python3
"""
Batch Evaluation CLI Tool

Run batch evaluations on test datasets using Azure AI Evaluation SDK.
Supports quality, safety, and custom evaluators with Foundry integration.

Usage:
    python run_batch_evaluation.py --data test_data.jsonl --evaluators groundedness relevance
    python run_batch_evaluation.py --data test_data.jsonl --evaluators qa --output results.json
    python run_batch_evaluation.py --data test_data.jsonl --safety --log-to-foundry

Environment Variables:
    AZURE_OPENAI_ENDPOINT      - Azure OpenAI endpoint URL
    AZURE_OPENAI_API_KEY       - Azure OpenAI API key (optional if using DefaultAzureCredential)
    AZURE_OPENAI_DEPLOYMENT    - Model deployment name (default: gpt-4o-mini)
    AIPROJECT_CONNECTION_STRING - Foundry project connection string (for safety/logging)
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

from azure.identity import DefaultAzureCredential


# Available evaluators by category
QUALITY_EVALUATORS = [
    "groundedness",
    "relevance",
    "coherence",
    "fluency",
    "similarity",
    "retrieval",
]
NLP_EVALUATORS = ["f1", "rouge", "bleu", "gleu", "meteor"]
SAFETY_EVALUATORS = ["violence", "sexual", "self_harm", "hate_unfairness"]
COMPOSITE_EVALUATORS = ["qa", "content_safety"]


def get_model_config() -> dict[str, Any]:
    """Build model configuration from environment variables."""
    endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")
    if not endpoint:
        raise ValueError("AZURE_OPENAI_ENDPOINT environment variable required")

    api_key = os.environ.get("AZURE_OPENAI_API_KEY")
    deployment = os.environ.get("AZURE_OPENAI_DEPLOYMENT", "gpt-4o-mini")

    config = {
        "azure_endpoint": endpoint,
        "azure_deployment": deployment,
        "api_version": "2024-06-01",
    }

    if api_key:
        config["api_key"] = api_key
    else:
        config["credential"] = DefaultAzureCredential()

    return config


def get_project_scope() -> dict[str, str] | None:
    """Get Foundry project scope for safety evaluators."""
    conn_str = os.environ.get("AIPROJECT_CONNECTION_STRING")
    if not conn_str:
        return None

    from azure.ai.projects import AIProjectClient

    project = AIProjectClient.from_connection_string(
        conn_str=conn_str, credential=DefaultAzureCredential()
    )
    return project.scope


def build_evaluators(
    evaluator_names: list[str],
    model_config: dict[str, Any],
    project_scope: dict[str, str] | None,
) -> dict[str, Any]:
    """Build evaluator instances from names."""
    from azure.ai.evaluation import (
        GroundednessEvaluator,
        RelevanceEvaluator,
        CoherenceEvaluator,
        FluencyEvaluator,
        SimilarityEvaluator,
        RetrievalEvaluator,
        F1ScoreEvaluator,
        RougeScoreEvaluator,
        BleuScoreEvaluator,
        GleuScoreEvaluator,
        MeteorScoreEvaluator,
        QAEvaluator,
    )

    evaluators = {}

    # Quality evaluators (AI-assisted)
    quality_map = {
        "groundedness": GroundednessEvaluator,
        "relevance": RelevanceEvaluator,
        "coherence": CoherenceEvaluator,
        "fluency": FluencyEvaluator,
        "similarity": SimilarityEvaluator,
        "retrieval": RetrievalEvaluator,
    }

    # NLP evaluators
    nlp_map = {
        "f1": F1ScoreEvaluator,
        "rouge": RougeScoreEvaluator,
        "bleu": BleuScoreEvaluator,
        "gleu": GleuScoreEvaluator,
        "meteor": MeteorScoreEvaluator,
    }

    for name in evaluator_names:
        if name in quality_map:
            evaluators[name] = quality_map[name](model_config)
        elif name in nlp_map:
            evaluators[name] = nlp_map[name]()
        elif name == "qa":
            evaluators[name] = QAEvaluator(model_config)
        elif name in SAFETY_EVALUATORS or name == "content_safety":
            if not project_scope:
                print(
                    f"Warning: Skipping {name} - requires AIPROJECT_CONNECTION_STRING"
                )
                continue
            evaluators[name] = build_safety_evaluator(name, project_scope)
        else:
            print(f"Warning: Unknown evaluator '{name}', skipping")

    return evaluators


def build_safety_evaluator(name: str, project_scope: dict[str, str]) -> Any:
    """Build safety evaluator instance."""
    from azure.ai.evaluation import (
        ViolenceEvaluator,
        SexualEvaluator,
        SelfHarmEvaluator,
        HateUnfairnessEvaluator,
        ContentSafetyEvaluator,
    )

    safety_map = {
        "violence": ViolenceEvaluator,
        "sexual": SexualEvaluator,
        "self_harm": SelfHarmEvaluator,
        "hate_unfairness": HateUnfairnessEvaluator,
        "content_safety": ContentSafetyEvaluator,
    }

    return safety_map[name](azure_ai_project=project_scope)


def run_evaluation(
    data_path: str,
    evaluators: dict[str, Any],
    column_mapping: dict[str, str],
    project_scope: dict[str, str] | None = None,
    log_to_foundry: bool = False,
) -> dict[str, Any]:
    """Run batch evaluation."""
    from azure.ai.evaluation import evaluate

    eval_config = {"default": {"column_mapping": column_mapping}}

    kwargs = {
        "data": data_path,
        "evaluators": evaluators,
        "evaluator_config": eval_config,
    }

    if log_to_foundry and project_scope:
        kwargs["azure_ai_project"] = project_scope

    return evaluate(**kwargs)


def main():
    parser = argparse.ArgumentParser(
        description="Run batch evaluation on test datasets",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    parser.add_argument("--data", "-d", required=True, help="Path to JSONL data file")
    parser.add_argument(
        "--evaluators",
        "-e",
        nargs="+",
        default=["groundedness", "relevance", "coherence"],
        help=f"Evaluators to run. Quality: {QUALITY_EVALUATORS}, "
        f"NLP: {NLP_EVALUATORS}, Composite: {COMPOSITE_EVALUATORS}",
    )
    parser.add_argument(
        "--safety", action="store_true", help="Include all safety evaluators"
    )
    parser.add_argument("--output", "-o", help="Output file for results (JSON)")
    parser.add_argument(
        "--log-to-foundry", action="store_true", help="Log results to Foundry project"
    )
    parser.add_argument(
        "--query-column",
        default="query",
        help="Column name for query in data (default: query)",
    )
    parser.add_argument(
        "--context-column",
        default="context",
        help="Column name for context in data (default: context)",
    )
    parser.add_argument(
        "--response-column",
        default="response",
        help="Column name for response in data (default: response)",
    )
    parser.add_argument(
        "--ground-truth-column",
        default="ground_truth",
        help="Column name for ground truth in data (default: ground_truth)",
    )

    args = parser.parse_args()

    # Validate data file
    data_path = Path(args.data)
    if not data_path.exists():
        print(f"Error: Data file not found: {args.data}")
        sys.exit(1)

    # Build column mapping
    column_mapping = {
        "query": f"${{data.{args.query_column}}}",
        "context": f"${{data.{args.context_column}}}",
        "response": f"${{data.{args.response_column}}}",
        "ground_truth": f"${{data.{args.ground_truth_column}}}",
    }

    # Get configurations
    try:
        model_config = get_model_config()
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    project_scope = get_project_scope()

    # Build evaluator list
    evaluator_names = list(args.evaluators)
    if args.safety:
        evaluator_names.extend(SAFETY_EVALUATORS)

    # Build evaluators
    evaluators = build_evaluators(evaluator_names, model_config, project_scope)

    if not evaluators:
        print("Error: No valid evaluators configured")
        sys.exit(1)

    print(f"Running evaluation with: {list(evaluators.keys())}")
    print(f"Data file: {args.data}")

    # Run evaluation
    try:
        result = run_evaluation(
            data_path=str(data_path),
            evaluators=evaluators,
            column_mapping=column_mapping,
            project_scope=project_scope,
            log_to_foundry=args.log_to_foundry,
        )
    except Exception as e:
        print(f"Error during evaluation: {e}")
        sys.exit(1)

    # Output results
    metrics = result.get("metrics", {})

    print("\n=== Evaluation Results ===")
    for metric, value in sorted(metrics.items()):
        if isinstance(value, float):
            print(f"  {metric}: {value:.4f}")
        else:
            print(f"  {metric}: {value}")

    if "studio_url" in result:
        print(f"\nView in Foundry: {result['studio_url']}")

    # Save to file if requested
    if args.output:
        output_path = Path(args.output)
        with open(output_path, "w") as f:
            json.dump(
                {
                    "metrics": metrics,
                    "studio_url": result.get("studio_url"),
                    "rows": result.get("rows", []),
                },
                f,
                indent=2,
                default=str,
            )
        print(f"\nResults saved to: {args.output}")

    print("\nEvaluation complete!")


if __name__ == "__main__":
    main()
```

