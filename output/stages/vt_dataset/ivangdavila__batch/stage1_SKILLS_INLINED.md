---
name: Batch
description: Process multiple items with progress tracking, checkpointing, and failure recovery.
---

## Before Starting

1. **Dry run:** Test with 2-3 items first
2. **Count:** "Processing 47 items, ~2 min estimated"
3. **Confirm destructive ops:** "This will delete 200 files. Proceed?"

## During Processing

- **Progress every 10 items:** "23/47 complete (49%)"
- **Checkpoint every 10-50 items:** Save state to resume if interrupted
- **On error:** Log it, continue with rest (don't abort entire batch)

## After Completion

Always report:
```
✅ 44 succeeded
❌ 3 failed (saved to failed.json for retry)
```

## Error Handling

| Error | Action |
|-------|--------|
| Timeout, rate limit | Retry 3x with backoff (1s, 2s, 4s) |
| Bad format, missing data | Skip, log, continue |
| Auth failed, disk full | Abort entire batch |

Check `strategies.md` for parallel vs sequential decision matrix.
Check `errors.md` for retry logic and rollback patterns.

---

**Related:** For delegating to sub-agents, see `delegate`.

## [Additional Markdown]

### errors.md

# Batch Error Handling

## Retry Logic

```python
def process_with_retry(item, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            return process(item)
        except RetryableError as e:
            if attempt < max_attempts - 1:
                delay = 2 ** attempt  # 1s, 2s, 4s
                log(f"Retry {attempt+1}/{max_attempts} in {delay}s: {e}")
                sleep(delay)
            else:
                raise MaxRetriesExceeded(item, e)
```

## Error Categories

| Type | Examples | Action |
|------|----------|--------|
| **Retryable** | Timeout, 429, 503, network | Retry with backoff |
| **Skippable** | Bad format, missing field | Log, skip, continue |
| **Fatal** | Auth failed, disk full | Abort entire batch |

## Partial Failure Recovery

After batch with failures:

```
Failed items saved to: /tmp/batch_failures.json

Options:
1. Retry failed only: batch retry /tmp/batch_failures.json
2. Manual fix + retry: edit failures, then retry
3. Accept partial: merge successful results, document gaps
```

## Common Issues

| Problem | Cause | Prevention |
|---------|-------|------------|
| All items fail | Wrong config, auth | Dry run first |
| Random failures | Rate limits | Add throttling |
| Slow processing | Sequential when could parallel | Check dependencies |
| Memory crash | Too many items in memory | Use streaming/chunking |
| Lost progress | No checkpointing | Checkpoint every 10-50 items |

## Rollback

For destructive operations (delete, modify):

```
1. Before batch: snapshot current state
2. During: log each change with undo info
3. On abort: offer rollback

Example undo log:
{"action": "rename", "from": "a.txt", "to": "b.txt", "undo": "rename b.txt a.txt"}
{"action": "delete", "path": "c.txt", "backup": "/tmp/backup/c.txt"}
```

## Alerting

For long batches (>10 min):
- Send progress update every 5 min
- Alert immediately on >10% failure rate
- Final summary when complete

### strategies.md

# Batch Strategies

## Decision Matrix

| Items | Dependencies | Rate Limits | Strategy |
|-------|--------------|-------------|----------|
| <10 | Any | Any | Sequential |
| 10-100 | None | None | Parallel (5 workers) |
| 10-100 | None | Yes | Sequential + throttle |
| 10-100 | Yes | Any | Sequential |
| >100 | None | None | Chunked parallel |
| >100 | Any | Any | Chunked sequential |

## Sequential

```
for item in items:
    process(item)
    report_progress()
```

**Use when:**
- Order matters (item N depends on N-1)
- Rate limits exist (API calls)
- Need clear progress visibility
- Debugging/first run

## Parallel

```
workers = 5
queue = items
results = parallel_map(process, queue, workers)
```

**Use when:**
- Items fully independent
- I/O bound (network, disk)
- Speed critical
- No rate limits

**Limits:**
- Max 5 concurrent sub-agents (avoid overload)
- Max 10 concurrent API calls (respect rate limits)

## Chunked

```
chunk_size = 50
for chunk in split(items, chunk_size):
    process_parallel(chunk)
    save_checkpoint()
    report_progress()
```

**Use when:**
- >100 items
- Need checkpointing
- Memory constraints
- Mix of speed and safety

## Throttling

For rate-limited APIs:
```
requests_per_minute = 60
delay = 60 / requests_per_minute  # 1 second

for item in items:
    process(item)
    sleep(delay)
```

## Checkpointing

Save state every N items:
```json
{
  "batch_id": "abc123",
  "total": 200,
  "processed": 50,
  "last_item_id": "item_50",
  "results_path": "/tmp/batch_abc123_partial.json",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

To resume: read checkpoint, skip processed, continue from last_item_id.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "batch",
  "displayName": "Batch",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770835885068,
    "commit": "https://github.com/openclaw/skills/commit/66a6591f98c524ac082f20de6fed790b227be34f"
  },
  "history": []
}
```

