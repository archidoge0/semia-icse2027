---
name: MySQL
slug: mysql
version: 1.0.1
description: Write correct MySQL queries with proper character sets, indexing, transactions, and production patterns.
metadata: {"clawdbot":{"emoji":"🐬","requires":{"bins":["mysql"]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Index design deep dive | `indexes.md` |
| Transactions and locking | `transactions.md` |
| Query optimization | `queries.md` |
| Production config | `production.md` |

## Character Set Traps

- `utf8` is broken—only 3 bytes, can't store emoji; always use `utf8mb4`
- `utf8mb4_unicode_ci` for case-insensitive sorting; `utf8mb4_bin` for exact byte comparison
- Collation mismatch in JOINs kills performance—ensure consistent collation across tables
- Connection charset must match: `SET NAMES utf8mb4` or connection string parameter
- Index on utf8mb4 column larger—may hit index size limits; consider prefix index

## Index Differences from PostgreSQL

- No partial indexes—can't `WHERE active = true` in index definition
- No expression indexes until MySQL 8.0.13—must use generated columns before that
- TEXT/BLOB needs prefix length: `INDEX (description(100))`—without length, error
- No INCLUDE for covering—add columns to index itself: `INDEX (a, b, c)` to cover c
- Foreign keys auto-indexed only in InnoDB—verify engine before assuming

## UPSERT Patterns

- `INSERT ... ON DUPLICATE KEY UPDATE`—not standard SQL; needs unique key conflict
- `LAST_INSERT_ID()` for auto-increment—no RETURNING clause like PostgreSQL
- `REPLACE INTO` deletes then inserts—changes auto-increment ID, triggers DELETE cascade
- Check affected rows: 1 = inserted, 2 = updated (counter-intuitive)

## Locking Traps

- `SELECT ... FOR UPDATE` locks rows—but gap locks may lock more than expected
- InnoDB uses next-key locking—prevents phantom reads but can cause deadlocks
- Lock wait timeout default 50s—`innodb_lock_wait_timeout` for adjustment
- `FOR UPDATE SKIP LOCKED` exists in MySQL 8+—queue pattern
- InnoDB default isolation is REPEATABLE READ, not READ COMMITTED like PostgreSQL
- Deadlocks are expected—code must catch and retry, not just fail

## GROUP BY Strictness

- `sql_mode` includes `ONLY_FULL_GROUP_BY` by default in MySQL 5.7+
- Non-aggregated columns must be in GROUP BY—unlike old MySQL permissive mode
- `ANY_VALUE(column)` to silence error when you know values are same
- Check sql_mode on legacy databases—may behave differently

## InnoDB vs MyISAM

- Always use InnoDB—transactions, row locking, foreign keys, crash recovery
- MyISAM still default for some system tables—don't use for application data
- Check engine: `SHOW TABLE STATUS`—convert with `ALTER TABLE ... ENGINE=InnoDB`
- Mixed engines in JOINs work but lose transaction guarantees

## Query Quirks

- `LIMIT offset, count` different order than PostgreSQL's `LIMIT count OFFSET offset`
- `!=` and `<>` both work; prefer `<>` for SQL standard
- No transactional DDL—`ALTER TABLE` commits immediately, can't rollback
- Boolean is `TINYINT(1)`—`TRUE`/`FALSE` are just 1/0
- `IFNULL(a, b)` instead of `COALESCE` for two args—though COALESCE works

## Connection Management

- `wait_timeout` kills idle connections—default 8 hours; pooler may not notice
- `max_connections` default 151—often too low; each uses memory
- Connection pools: don't exceed max_connections across all app instances
- `SHOW PROCESSLIST` to see active connections—kill long-running with `KILL <id>`

## Replication Awareness

- Statement-based replication can break with non-deterministic functions—UUID(), NOW()
- Row-based replication safer but more bandwidth—default in MySQL 8
- Read replicas have lag—check `Seconds_Behind_Master` before relying on replica reads
- Don't write to replica—usually read-only but verify

## Performance

- `EXPLAIN ANALYZE` only in MySQL 8.0.18+—older versions just EXPLAIN without actual times
- Query cache removed in MySQL 8—don't rely on it; cache at application level
- `OPTIMIZE TABLE` for fragmented tables—locks table; use pt-online-schema-change for big tables
- `innodb_buffer_pool_size`—set to 70-80% of RAM for dedicated DB server

## [Additional Markdown]

### indexes.md

# MySQL Index Design

## B-Tree Indexes
- Default index type
- Good for equality and range queries
- Leftmost prefix rule applies

## Covering Indexes
- Include all columns needed
- Avoids table lookup

### production.md

# Production Configuration

## Buffer Pool

`innodb_buffer_pool_size` is the single most important setting. For dedicated DB server: 70-80% of RAM.

Too small = constant disk reads. Too large = OS swapping, which is worse.

## Connections

`max_connections` default is 151. Calculate what you need:
```
(app_servers × pool_size) + monitoring + buffer
```

Each connection uses memory. Don't set to 10000 "just in case".

`wait_timeout` (default 8 hours) kills idle connections—connection poolers may not notice the disconnect until next query.

## Slow Query Log

Enable it. Always.

```ini
slow_query_log = ON
long_query_time = 0.5  # Default 10s is way too high
log_queries_not_using_indexes = ON
```

Use `pt-query-digest` to analyze. It groups similar queries and ranks by total time.

## Schema Changes on Large Tables

`ALTER TABLE` rebuilds the table. On a 100GB table, this takes hours and locks writes.

Solutions:
- `pt-online-schema-change` (Percona)
- `gh-ost` (GitHub)
- MySQL 8.0 instant DDL (for some changes only)

Test on production-size copy first.

## Backups

`mysqldump` locks tables by default. Use `--single-transaction` for InnoDB to get consistent snapshot without locking.

Binary logs enable point-in-time recovery. Enable them:
```ini
log_bin = ON
expire_logs_days = 7
```

Test your restores. A backup you can't restore is not a backup.

## Replication Lag

Check `Seconds_Behind_Master` but don't trust it completely. It can show 0 while actually behind (if IO thread is behind but SQL thread caught up to what it has).

For critical reads after write, read from primary.

### queries.md

# Query Optimization

## EXPLAIN First

Never ship a query without checking EXPLAIN. Key columns:
- `type`: ALL = full scan (bad), range = index range (ok), ref = index lookup (good), const = single row (best)
- `rows`: estimated rows examined—multiply across joins
- `Extra`: "Using filesort" = sorting without index, "Using temporary" = temp table

## EXPLAIN ANALYZE

Only in MySQL 8.0.18+. Shows actual execution time, not just estimates. Use it.

## Pagination That Scales

`LIMIT 10000, 10` still reads 10010 rows then throws away 10000. Offset pagination breaks at scale.

Cursor pagination:
```sql
WHERE id > :last_seen_id ORDER BY id LIMIT 10
```
Reads exactly 10 rows. Works at any depth.

## COUNT(*) on InnoDB

There's no magic row counter. `SELECT COUNT(*) FROM big_table` scans the entire table or an index.

For dashboards, pre-aggregate counts. For "is there any?", use `SELECT 1 ... LIMIT 1`.

## JOINs

MySQL uses nested loop joins. The smaller table should drive the join—optimizer usually gets this right.

Implicit vs explicit JOIN: Always use `JOIN ... ON`, never comma joins with WHERE. Same result, explicit is clearer and less error-prone.

## Subqueries vs JOINs

Modern MySQL (5.6+) optimizes both well. Use what's clearer. But know that correlated subqueries run once per outer row—can be slow.

`EXISTS` stops at first match, often faster than `IN` with large result sets.

## Date Ranges

```sql
-- Bad: function prevents index
WHERE DATE(created_at) = '2024-01-15'

-- Good: range uses index
WHERE created_at >= '2024-01-15' AND created_at < '2024-01-16'
```

### transactions.md

# MySQL Transactions

## Isolation Levels
- READ UNCOMMITTED
- READ COMMITTED
- REPEATABLE READ (default)
- SERIALIZABLE


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "mysql",
  "displayName": "MySQL",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771068544596,
    "commit": "https://github.com/openclaw/skills/commit/6b29d6b205de73a0ac6482287d1936b10efa882c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770689345961,
      "commit": "https://github.com/openclaw/skills/commit/7a96ea43b7fc46b0a8757aaab8893ceb948675ec"
    }
  ]
}
```

