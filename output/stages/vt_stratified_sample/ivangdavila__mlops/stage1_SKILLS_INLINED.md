---
name: MLOps
slug: mlops
version: 1.0.0
description: "Deploy ML models to production with pipelines, monitoring, serving, and reproducibility best practices."
metadata: {"clawdbot":{"emoji":"🤖","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File | Key Trap |
|-------|------|----------|
| CI/CD and DAGs | `pipelines.md` | Coupling training/inference deps |
| Model serving | `serving.md` | Cold start with large models |
| Drift and alerts | `monitoring.md` | Only technical metrics |
| Versioning | `reproducibility.md` | Not versioning preprocessing |
| GPU infrastructure | `gpu.md` | GPU request = full device |

## Critical Traps

**Training-Serving Skew:**
- Preprocessing in notebook ≠ preprocessing in service → silent bugs
- Pandas in notebook → memory leaks in production (use native types)
- Feature store values at training time ≠ serving time without proper joins

**GPU Memory:**
- `requests.nvidia.com/gpu: 1` reserves ENTIRE GPU, not partial memory
- MIG/MPS sharing has real limitations (not plug-and-play)
- OOM on GPU kills pod with no useful logs

**Model Versioning ≠ Code Versioning:**
- Model artifacts need separate versioning (MLflow, W&B, DVC)
- Training data version + preprocessing version + code version = reproducibility
- Rollback requires keeping old model versions deployable

**Drift Detection Timing:**
- Retraining trigger isn't just "drift > threshold" → cost/benefit matters
- Delayed ground truth makes concept drift detection lag weeks
- Upstream data pipeline changes cause drift without model issues

## Scope

This skill ONLY covers:
- CI/CD pipelines for models
- Model serving and scaling
- Monitoring and drift detection
- Reproducibility practices
- GPU infrastructure patterns

Does NOT cover: ML algorithms, feature engineering, hyperparameter tuning.

## [Additional Markdown]

### gpu.md

# GPU Infrastructure

## Kubernetes GPU Scheduling

**Basic setup:**
- nvidia-device-plugin or gpu-operator
- Node selectors + tolerations for GPU nodes
- ResourceQuotas per namespace

**Request = entire GPU:**
```yaml
resources:
  limits:
    nvidia.com/gpu: 1  # This reserves the WHOLE GPU
```

❌ You cannot request 0.5 GPU natively
❌ Memory-based requests don't exist in standard K8s

## GPU Sharing Options

| Method | Pros | Cons |
|--------|------|------|
| MPS (Multi-Process Service) | Time-slicing | Complex setup, not all workloads |
| MIG (Multi-Instance GPU) | Hardware isolation | A100 only, fixed partitions |
| vGPU | Enterprise support | $$$ licensing |
| Sequential jobs | Simple | No real concurrency |

**Reality check:** GPU sharing is harder than agents suggest.

## Common Traps

**Memory management:**
- GPU OOM kills pod silently (no useful logs)
- Memory fragmentation in long-running training
- CUDA_VISIBLE_DEVICES needed for isolation

**Cost traps:**
- Egress for TB datasets > compute cost
- Checkpoint storage adds up (hundreds of GB per run)
- GPU-to-GPU networking (InfiniBand vs Ethernet) matters for multi-node

**Scaling:**
- Spot/preemptible viable for training (checkpoint often)
- "Turn off when not using" ignores warm-up time
- HPA doesn't scale fractionally on GPU

## Multi-Node Training

**Networking matters:**
- InfiniBand >> Ethernet for gradient sync
- NVLink for intra-node, but cross-node is bottleneck
- Consider data parallelism before model parallelism

## Pragmatic Advice

- Don't use Kubernetes until you need it
- A single node with `docker compose` + GPUs is often enough
- Data scientists will bypass complex infra (design for that)

### monitoring.md

# Drift Detection and Monitoring

## Types of Drift

| Type | What Changes | Detection | Delay |
|------|--------------|-----------|-------|
| Data drift | Input distribution | PSI, KS-test | Immediate |
| Concept drift | Input→Output relationship | Accuracy drop | Needs labels |
| Prediction drift | Output distribution | Distribution stats | Immediate |
| Feature importance drift | Feature weights | SHAP/importance | Needs analysis |

## Alert Thresholds

**Tiered alerting:**
- Warning: 5% metric drop → Slack notification
- Critical: 15% drop → On-call page
- Emergency: 25%+ drop → Auto-rollback + incident

**Correlate with external events:**
- New deployment
- Data pipeline change
- Upstream service modification
- Seasonal patterns

## Observability Gaps

**What agents typically miss:**
- ❌ Only monitors latency/uptime, ignores model metrics
- ❌ No correlation between degradation and data pipeline changes
- ❌ Logs predictions but no samples for debugging
- ❌ Ignores fairness/bias monitoring in production

**What to monitor:**
- Prediction distribution (histogram over time)
- Feature value ranges
- Null/missing value rates
- Inference latency percentiles (p50, p95, p99)
- Model confidence distribution

## Retraining Triggers

**Not just "drift > X":**
- Consider retraining cost (compute, validation time)
- Data freshness requirements
- Business impact of current performance
- Dependencies: if model A retrains, does model B need to?

**Retraining requires:**
- Human validation before production deploy
- Rollback plan ready
- Shadow testing period

### pipelines.md

# CI/CD and DAG Pipelines

## Training Pipelines

**Separate training and inference dependencies:**
- Training needs dev tools, more RAM, different base image
- Inference needs minimal deps, optimized runtime
- ❌ Common mistake: single `requirements.txt` for both

**DAG structure (Airflow, Dagster, Kubeflow):**
```
data_validation → preprocess → train → evaluate → register
                                            ↓
                               validation_failed → alert
```

**Validation gates before registry:**
- Metrics above threshold (accuracy, F1, etc.)
- Model size within limits
- Inference latency test passes
- No data leakage detected

## CI/CD for Models

**GitHub Actions pattern:**
```yaml
on:
  push:
    paths: ['models/**', 'training/**']
jobs:
  train:
    - Validate data schema
    - Run training (with cache)
    - Compare metrics vs baseline
    - Register if improved
```

**Promotion flow:**
- Dev → Staging → Shadow → Canary → Production
- Each stage has its own validation
- Rollback plan before each promotion

## Common Traps

- ❌ Retraining daily without cost analysis (GPUs aren't free)
- ❌ No artifact caching → 4 hour builds that could be 20 min
- ❌ Coupling data ETL with model training DAG
- ❌ Assuming MLflow for everything (evaluate BentoML, Seldon for serving)
- ❌ Kubeflow YAML that works in docs but fails with real CRD versions

### reproducibility.md

# Reproducibility and Versioning

## What to Version (ALL of these)

| Artifact | Tool | Trap |
|----------|------|------|
| Code | Git | Only versioning code isn't enough |
| Training data | DVC, LakeFS | Git LFS doesn't scale for TB |
| Preprocessing | Same as code | Often forgotten → training-serving skew |
| Model artifacts | MLflow, W&B | Separate from code versioning |
| Environment | `requirements.txt` pinned | Conda dump is too verbose |

## Data Versioning Traps

- ❌ Assuming data fits in Git → use DVC for large datasets
- ❌ Not versioning preprocessing logic separately
- ❌ Only versioning raw data, not derived features
- ❌ `.gitignore` excluding artifacts you need to track

## Experiment Tracking

**What to log:**
- All hyperparameters (including implicit ones like schedulers)
- Metrics per epoch, not just final
- Data version used
- Random seeds
- Environment/dependency versions

**What agents miss:**
- ❌ Only final metrics, no intermediate
- ❌ Implicit hyperparameters (augmentation, LR schedule)
- ❌ Remote artifact store config (defaults to local)
- ❌ Which data version was used

## Environment Reproducibility

```bash
# Good: pinned versions
pip freeze > requirements.txt

# Better: separate dev/prod
requirements-train.txt  # Dev tools, notebooks
requirements-serve.txt  # Minimal inference deps

# Validate reproducibility
python validate_model.py --compare-outputs
```

## Determinism Checklist

- [ ] Random seeds set (numpy, torch, random)
- [ ] Dependency versions pinned
- [ ] Data loading order deterministic
- [ ] GPU operations deterministic (where possible)
- [ ] Same output from saved model checkpoint

### serving.md

# Model Serving at Scale

## Cold Start Problem

**Large models (1B+ params):**
- Loading weights = 30-60 seconds
- Solutions: preloading, model caching, keep-warm pods
- Serverless is problematic for large models

**Warm-up before traffic:**
- Run dummy predictions before marking pod ready
- Use `readinessProbe` that actually tests inference
- ❌ Common mistake: health check only checks HTTP, not model loaded

## Batch vs Real-Time

| Aspect | Batch | Real-Time |
|--------|-------|-----------|
| Latency target | Minutes | <100ms |
| Throughput | High (vectorized) | Per-request |
| Scaling | Job-based | HPA/replicas |
| Failure mode | Retry job | Graceful degradation |

**Don't use batch architecture for real-time or vice versa.**

## Scaling Traps

**HPA with GPUs doesn't work well:**
- Can't scale fractionally (0.5 GPU)
- GPU utilization metric often wrong
- Solution: scale on request queue depth instead

**Triton/TorchServe production configs differ from defaults:**
- Dynamic batching needs tuning
- Model warmup is critical
- Concurrent model execution limits

## Graceful Degradation

When model fails, what's the fallback?
- Return cached result
- Use simpler rule-based system
- Return "unable to predict" with retry

❌ Never return 500 without a degradation path
❌ Never assume the model is always available


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "mlops",
  "displayName": "MLOps",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771185302027,
    "commit": "https://github.com/openclaw/skills/commit/7972c3aba5a5539fb38d38cfbdd6a2d10b8e0c5a"
  },
  "history": []
}
```

