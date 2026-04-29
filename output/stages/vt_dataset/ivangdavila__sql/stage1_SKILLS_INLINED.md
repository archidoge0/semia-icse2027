---
name: SQL
slug: sql
version: 1.0.1
changelog: "Added SQL Server support, schema design patterns, query patterns (CTEs, window functions), operations guide (backup, monitoring, replication)"
homepage: https://clawic.com/skills/sql
description: Master relational databases with SQL. Schema design, queries, performance, migrations for PostgreSQL, MySQL, SQLite, SQL Server.
metadata: {"clawdbot":{"emoji":"🗄️","requires":{"anyBins":["sqlite3","psql","mysql","sqlcmd"]},"os":["linux","darwin","win32"]}}
---

# SQL

Master relational databases from the command line. Covers SQLite, PostgreSQL, MySQL, and SQL Server with battle-tested patterns for schema design, querying, migrations, and operations.

## When to Use

Working with relational databases—designing schemas, writing queries, building migrations, optimizing performance, or managing backups. Applies to SQLite, PostgreSQL, MySQL, and SQL Server.

## Quick Reference

| Topic | File |
|-------|------|
| Query patterns | `patterns.md` |
| Schema design | `schemas.md` |
| Operations | `operations.md` |

## Core Rules

### 1. Choose the Right Database

| Use Case | Database | Why |
|----------|----------|-----|
| Local/embedded | SQLite | Zero setup, single file |
| General production | PostgreSQL | Best standards, JSONB, extensions |
| Legacy/hosting | MySQL | Wide hosting support |
| Enterprise/.NET | SQL Server | Windows integration |

### 2. Always Parameterize Queries

```python
# ❌ NEVER
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")

# ✅ ALWAYS
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
```

### 3. Index Your Filters

Any column in WHERE, JOIN ON, or ORDER BY on large tables needs an index.

### 4. Use Transactions

```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;
```

### 5. Prefer EXISTS Over IN

```sql
-- ✅ Faster (stops at first match)
SELECT * FROM orders o WHERE EXISTS (
  SELECT 1 FROM users u WHERE u.id = o.user_id AND u.active
);
```

---

## Quick Start

### SQLite

```bash
sqlite3 mydb.sqlite                              # Create/open
sqlite3 mydb.sqlite "SELECT * FROM users;"       # Query
sqlite3 -header -csv mydb.sqlite "SELECT *..." > out.csv
sqlite3 mydb.sqlite "PRAGMA journal_mode=WAL;"   # Better concurrency
```

### PostgreSQL

```bash
psql -h localhost -U myuser -d mydb              # Connect
psql -c "SELECT NOW();" mydb                     # Query
psql -f migration.sql mydb                       # Run file
\dt  \d+ users  \di+                             # List tables/indexes
```

### MySQL

```bash
mysql -h localhost -u root -p mydb               # Connect
mysql -e "SELECT NOW();" mydb                    # Query
```

### SQL Server

```bash
sqlcmd -S localhost -U myuser -d mydb            # Connect
sqlcmd -Q "SELECT GETDATE()"                     # Query
sqlcmd -S localhost -d mydb -E                   # Windows auth
```

---

## Common Traps

### NULL Traps
- `NOT IN (subquery)` returns empty if subquery has NULL → use `NOT EXISTS`
- `NULL = NULL` is NULL, not true → use `IS NULL`
- `COUNT(column)` excludes NULLs, `COUNT(*)` counts all

### Index Killers
- Functions on columns → `WHERE YEAR(date) = 2024` scans full table
- Type conversion → `WHERE varchar_col = 123` skips index
- `LIKE '%term'` can't use index → only `LIKE 'term%'` works
- Composite `(a, b)` won't help filtering only on `b`

### Join Traps
- LEFT JOIN with WHERE on right table becomes INNER JOIN
- Missing JOIN condition = Cartesian product
- Multiple LEFT JOINs can multiply rows

---

## EXPLAIN

```sql
-- PostgreSQL
EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM orders WHERE user_id = 5;

-- SQLite
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 5;
```

**Red flags:**
- `Seq Scan` on large tables → needs index
- `Rows Removed by Filter` high → index doesn't cover filter
- Actual vs estimated rows differ → run `ANALYZE tablename;`

---

## Index Strategy

```sql
-- Composite index (equality first, range last)
CREATE INDEX idx_orders ON orders(user_id, status);

-- Covering index (avoids table lookup)
CREATE INDEX idx_orders ON orders(user_id) INCLUDE (total);

-- Partial index (smaller, faster)
CREATE INDEX idx_pending ON orders(user_id) WHERE status = 'pending';
```

---

## Portability

| Feature | PostgreSQL | MySQL | SQLite | SQL Server |
|---------|------------|-------|--------|------------|
| LIMIT | LIMIT n | LIMIT n | LIMIT n | TOP n |
| UPSERT | ON CONFLICT | ON DUPLICATE KEY | ON CONFLICT | MERGE |
| Boolean | true/false | 1/0 | 1/0 | 1/0 |
| Concat | \|\| | CONCAT() | \|\| | + |

---

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `prisma` — Node.js ORM
- `sqlite` — SQLite-specific patterns
- `analytics` — data analysis queries

## Feedback

- If useful: `clawhub star sql`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### operations.md

# Operations — SQL

## Migrations

### File Convention

```
migrations/
├── 001_create_users.sql
├── 002_create_orders.sql
├── 003_add_users_phone.sql
├── 004_add_orders_index.sql
```

### Migration Tracking Table

```sql
CREATE TABLE IF NOT EXISTS schema_migrations (
    version TEXT PRIMARY KEY,
    applied_at TIMESTAMPTZ DEFAULT NOW()
);
```

### Migration Script

For production, use established tools:
- **PostgreSQL**: golang-migrate, Flyway, sqitch
- **MySQL**: Flyway, Liquibase
- **SQLite**: golang-migrate, custom scripts
- **Any**: Alembic (Python), Prisma Migrate, TypeORM

These tools handle edge cases (transactions, rollbacks, concurrent runs) that simple scripts miss.

### Safe Schema Changes

```sql
-- Add column (safe, allows NULL)
ALTER TABLE users ADD COLUMN phone TEXT;

-- Add NOT NULL column (requires default or backfill)
ALTER TABLE users ADD COLUMN status TEXT NOT NULL DEFAULT 'active';

-- Add index concurrently (PostgreSQL, doesn't block writes)
CREATE INDEX CONCURRENTLY idx_users_email ON users(email);

-- Drop column (careful, data loss)
ALTER TABLE users DROP COLUMN deprecated_field;

-- Rename table (update code first)
ALTER TABLE old_name RENAME TO new_name;
```

---

## Backup & Restore

### PostgreSQL

```bash
# Full dump (custom format, compressed)
pg_dump -Fc -h localhost -U myuser mydb > backup.dump

# Specific tables
pg_dump -Fc -t users -t orders mydb > partial.dump

# Schema only (no data)
pg_dump -Fc --schema-only mydb > schema.dump

# Restore (drop existing objects)
pg_restore -h localhost -U myuser -d mydb --clean --if-exists backup.dump

# Restore to different database
createdb newdb
pg_restore -d newdb backup.dump

# Plain SQL dump (portable)
pg_dump mydb > backup.sql
psql newdb < backup.sql

# Copy table to CSV
psql -c "\copy (SELECT * FROM users) TO 'users.csv' CSV HEADER"
```

### SQLite

```bash
# Backup (use .backup for consistency during writes)
sqlite3 mydb.sqlite ".backup backup.sqlite"

# Dump to SQL
sqlite3 mydb.sqlite .dump > backup.sql

# Restore
sqlite3 newdb.sqlite < backup.sql

# Vacuum (reclaim space, defragment)
sqlite3 mydb.sqlite "VACUUM;"
```

### MySQL

```bash
# Full dump
mysqldump -h localhost -u root -p mydb > backup.sql

# Specific tables
mysqldump -h localhost -u root -p mydb users orders > partial.sql

# Restore
mysql -h localhost -u root -p mydb < backup.sql

# Dump all databases
mysqldump --all-databases > all_databases.sql
```

### SQL Server

```bash
# Backup
sqlcmd -S localhost -U sa -Q "BACKUP DATABASE mydb TO DISK='backup.bak'"

# Restore
sqlcmd -S localhost -U sa -Q "RESTORE DATABASE mydb FROM DISK='backup.bak'"
```

---

## Maintenance

### PostgreSQL

```sql
-- Update statistics (helps query planner)
ANALYZE users;
ANALYZE;  -- all tables

-- Reclaim space from deleted rows
VACUUM users;
VACUUM FULL users;  -- more aggressive, locks table

-- Reindex (after bulk deletes or major changes)
REINDEX INDEX idx_users_email;
REINDEX TABLE users;

-- Check table sizes
SELECT relname, pg_size_pretty(pg_total_relation_size(relid))
FROM pg_stat_user_tables
ORDER BY pg_total_relation_size(relid) DESC;

-- Check index sizes
SELECT indexname, pg_size_pretty(pg_relation_size(indexrelid))
FROM pg_stat_user_indexes
ORDER BY pg_relation_size(indexrelid) DESC;

-- Kill long-running queries
SELECT pg_terminate_backend(pid) 
FROM pg_stat_activity 
WHERE state = 'active' AND query_start < NOW() - INTERVAL '1 hour';
```

### SQLite

```sql
-- Reclaim space
VACUUM;

-- Integrity check
PRAGMA integrity_check;

-- Check database size
SELECT page_count * page_size AS size FROM pragma_page_count(), pragma_page_size();
```

### MySQL

```sql
-- Optimize table (reclaims space)
OPTIMIZE TABLE users;

-- Analyze (update statistics)
ANALYZE TABLE users;

-- Check table
CHECK TABLE users;

-- Show table sizes
SELECT table_name, ROUND(data_length/1024/1024, 2) AS size_mb
FROM information_schema.tables
WHERE table_schema = 'mydb'
ORDER BY data_length DESC;
```

---

## Monitoring

### PostgreSQL

```sql
-- Active connections
SELECT count(*) FROM pg_stat_activity;

-- Current queries
SELECT pid, query_start, state, query 
FROM pg_stat_activity 
WHERE state != 'idle';

-- Long-running queries
SELECT pid, NOW() - query_start AS duration, query
FROM pg_stat_activity
WHERE state = 'active' AND query_start < NOW() - INTERVAL '1 minute';

-- Lock waits
SELECT blocked_locks.pid AS blocked_pid,
       blocking_locks.pid AS blocking_pid,
       blocked_activity.query AS blocked_query
FROM pg_locks blocked_locks
JOIN pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
JOIN pg_locks blocking_locks ON blocking_locks.locktype = blocked_locks.locktype
    AND blocking_locks.database = blocked_locks.database
    AND blocking_locks.relation = blocked_locks.relation
    AND blocking_locks.pid != blocked_locks.pid
JOIN pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
WHERE NOT blocked_locks.granted;

-- Cache hit ratio (should be > 99%)
SELECT sum(blks_hit)*100/sum(blks_hit+blks_read) AS cache_hit_ratio
FROM pg_stat_database;

-- Index usage
SELECT relname, seq_scan, idx_scan,
       ROUND(idx_scan::numeric / (seq_scan + idx_scan) * 100, 2) AS idx_pct
FROM pg_stat_user_tables
WHERE seq_scan + idx_scan > 0
ORDER BY seq_scan DESC;
```

### MySQL

```sql
-- Current processes
SHOW PROCESSLIST;

-- InnoDB status
SHOW ENGINE INNODB STATUS;

-- Slow query log
SET GLOBAL slow_query_log = 'ON';
SET GLOBAL long_query_time = 1;
```

---

## Connection Pooling

### PgBouncer (PostgreSQL)

```ini
# pgbouncer.ini
[databases]
mydb = host=localhost dbname=mydb

[pgbouncer]
listen_addr = 0.0.0.0
listen_port = 6432
auth_type = md5
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 20
```

### Application-level

Most database libraries support connection pooling. Configure:
- `max_connections`: Total pool size
- `min_idle`: Minimum idle connections
- `max_lifetime`: Time before connection is recycled
- `connection_timeout`: Time to wait for connection

---

## Replication (PostgreSQL)

### Streaming Replication Setup

```bash
# On primary: postgresql.conf
wal_level = replica
max_wal_senders = 5
wal_keep_size = 1GB

# On primary: pg_hba.conf
host replication replicator replica_ip/32 md5

# On replica
pg_basebackup -h primary_ip -U replicator -D /var/lib/postgresql/data -P -R
```

### Check Replication Lag

```sql
-- On primary
SELECT client_addr, state, sent_lsn, write_lsn, flush_lsn, replay_lsn
FROM pg_stat_replication;

-- On replica
SELECT NOW() - pg_last_xact_replay_timestamp() AS replication_lag;
```

### patterns.md

# Query Patterns — SQL

## Pagination

### Offset-based (simple but slow for large offsets)

```sql
SELECT * FROM posts ORDER BY created_at DESC LIMIT 20 OFFSET 100;
```

### Keyset pagination (efficient for any page)

```sql
-- First page
SELECT * FROM posts ORDER BY created_at DESC, id DESC LIMIT 20;

-- Next page (using last row's values)
SELECT * FROM posts 
WHERE (created_at, id) < ('2026-01-15 10:00:00', 12345)
ORDER BY created_at DESC, id DESC LIMIT 20;
```

---

## Deduplication

### Keep first occurrence

```sql
-- PostgreSQL: DISTINCT ON
SELECT DISTINCT ON (user_id) * FROM orders ORDER BY user_id, created_at;

-- Standard SQL
DELETE FROM orders a
USING orders b
WHERE a.id < b.id AND a.email = b.email;

-- Find duplicates
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;
```

---

## Conditional Aggregation

```sql
SELECT 
    COUNT(*) AS total,
    COUNT(*) FILTER (WHERE status = 'paid') AS paid,
    COUNT(*) FILTER (WHERE status = 'pending') AS pending,
    SUM(total) FILTER (WHERE status = 'paid') AS revenue
FROM orders;

-- MySQL syntax (no FILTER)
SELECT 
    COUNT(*) AS total,
    SUM(CASE WHEN status = 'paid' THEN 1 ELSE 0 END) AS paid,
    SUM(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) AS pending
FROM orders;
```

---

## Gap Analysis (Missing IDs)

```sql
WITH all_ids AS (
    SELECT generate_series(1, (SELECT MAX(id) FROM products)) AS id
)
SELECT a.id FROM all_ids a
LEFT JOIN products p ON a.id = p.id
WHERE p.id IS NULL;
```

---

## Running Totals and Differences

```sql
-- Cumulative sum
SELECT date, amount,
       SUM(amount) OVER (ORDER BY date) AS running_total
FROM transactions;

-- Day-over-day change
SELECT date, amount,
       amount - LAG(amount) OVER (ORDER BY date) AS change
FROM daily_metrics;

-- Percentage of total
SELECT category, amount,
       ROUND(amount * 100.0 / SUM(amount) OVER (), 2) AS pct
FROM category_totals;
```

---

## Pivoting Data

### PostgreSQL (crosstab)

```sql
CREATE EXTENSION IF NOT EXISTS tablefunc;

SELECT * FROM crosstab(
    'SELECT month, category, total FROM sales ORDER BY 1, 2',
    'SELECT DISTINCT category FROM sales ORDER BY 1'
) AS ct(month TEXT, electronics NUMERIC, clothing NUMERIC, food NUMERIC);
```

### Standard SQL (CASE)

```sql
SELECT month,
       SUM(CASE WHEN category = 'electronics' THEN total END) AS electronics,
       SUM(CASE WHEN category = 'clothing' THEN total END) AS clothing,
       SUM(CASE WHEN category = 'food' THEN total END) AS food
FROM sales
GROUP BY month;
```

---

## Unpivoting Data

```sql
-- PostgreSQL
SELECT id, key, value
FROM metrics,
LATERAL (VALUES 
    ('metric_a', metric_a),
    ('metric_b', metric_b),
    ('metric_c', metric_c)
) AS t(key, value);

-- SQL Server
SELECT id, metric_name, metric_value
FROM metrics
UNPIVOT (metric_value FOR metric_name IN (metric_a, metric_b, metric_c)) AS u;
```

---

## Hierarchical Data

### Adjacency List (simple)

```sql
CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    parent_id INTEGER REFERENCES categories(id)
);

-- Get all ancestors
WITH RECURSIVE ancestors AS (
    SELECT * FROM categories WHERE id = 5
    UNION ALL
    SELECT c.* FROM categories c
    JOIN ancestors a ON c.id = a.parent_id
)
SELECT * FROM ancestors;

-- Get all descendants
WITH RECURSIVE descendants AS (
    SELECT * FROM categories WHERE id = 1
    UNION ALL
    SELECT c.* FROM categories c
    JOIN descendants d ON c.parent_id = d.id
)
SELECT * FROM descendants;
```

### Materialized Path (faster reads)

```sql
CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    path TEXT NOT NULL  -- e.g., '1/3/7/15'
);

-- All descendants of category 3
SELECT * FROM categories WHERE path LIKE '1/3/%';

-- All ancestors of category 15
SELECT * FROM categories 
WHERE '1/3/7/15' LIKE path || '/%' OR id = ANY(string_to_array('1/3/7/15', '/')::int[]);
```

---

## Temporal Queries

### Date ranges that overlap

```sql
SELECT * FROM bookings
WHERE daterange(start_date, end_date, '[]') && daterange('2026-01-01', '2026-01-31', '[]');
```

### Date series generation

```sql
-- PostgreSQL
SELECT generate_series('2026-01-01'::date, '2026-12-31'::date, '1 day')::date AS date;

-- Fill missing dates
SELECT d.date, COALESCE(s.revenue, 0) AS revenue
FROM generate_series('2026-01-01'::date, '2026-01-31'::date, '1 day') AS d(date)
LEFT JOIN daily_sales s ON s.date = d.date;
```

---

## Sampling

```sql
-- PostgreSQL: truly random sample (slow)
SELECT * FROM large_table ORDER BY random() LIMIT 100;

-- PostgreSQL: block-level sampling (fast, approximate)
SELECT * FROM large_table TABLESAMPLE SYSTEM(1);  -- ~1% of rows

-- MySQL
SELECT * FROM large_table ORDER BY RAND() LIMIT 100;
```

---

## Locking

```sql
-- Row-level lock (prevent concurrent updates)
SELECT * FROM inventory WHERE product_id = 5 FOR UPDATE;

-- Skip locked rows (for job queues)
SELECT * FROM jobs WHERE status = 'pending' 
ORDER BY created_at LIMIT 1 FOR UPDATE SKIP LOCKED;
```

---

## Bulk Operations

```sql
-- Bulk insert
INSERT INTO users (email, name) VALUES
    ('a@example.com', 'Alice'),
    ('b@example.com', 'Bob'),
    ('c@example.com', 'Carol');

-- Bulk upsert (PostgreSQL)
INSERT INTO users (email, name) VALUES
    ('a@example.com', 'Alice Updated'),
    ('d@example.com', 'Dave')
ON CONFLICT (email) DO UPDATE SET name = EXCLUDED.name;

-- Bulk delete with subquery
DELETE FROM orders WHERE user_id IN (
    SELECT id FROM users WHERE deleted_at IS NOT NULL
);
```

### schemas.md

# Schema Design Patterns — SQL

## Multi-tenancy

### Shared Tables (simple, one database)

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    tenant_id INTEGER NOT NULL REFERENCES tenants(id),
    email TEXT NOT NULL,
    UNIQUE (tenant_id, email)
);

-- Always filter by tenant
CREATE INDEX idx_users_tenant ON users(tenant_id);
```

### Separate Schemas (PostgreSQL)

```sql
CREATE SCHEMA tenant_acme;
SET search_path TO tenant_acme;
CREATE TABLE users (...);

-- Switch tenant
SET search_path TO tenant_bigcorp;
```

---

## Soft Deletes

```sql
CREATE TABLE posts (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    deleted_at TIMESTAMPTZ  -- NULL = not deleted
);

-- Default view excludes deleted
CREATE VIEW active_posts AS
SELECT * FROM posts WHERE deleted_at IS NULL;

-- Partial index for active records only
CREATE INDEX idx_posts_active ON posts(id) WHERE deleted_at IS NULL;
```

---

## Audit Logging

```sql
CREATE TABLE audit_log (
    id SERIAL PRIMARY KEY,
    table_name TEXT NOT NULL,
    record_id INTEGER NOT NULL,
    action TEXT NOT NULL,  -- INSERT, UPDATE, DELETE
    old_data JSONB,
    new_data JSONB,
    changed_by INTEGER REFERENCES users(id),
    changed_at TIMESTAMPTZ DEFAULT NOW()
);

-- Trigger for automatic logging (PostgreSQL)
CREATE OR REPLACE FUNCTION audit_trigger()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO audit_log (table_name, record_id, action, old_data, new_data)
    VALUES (TG_TABLE_NAME, COALESCE(NEW.id, OLD.id), TG_OP, 
            to_jsonb(OLD), to_jsonb(NEW));
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER users_audit
AFTER INSERT OR UPDATE OR DELETE ON users
FOR EACH ROW EXECUTE FUNCTION audit_trigger();
```

---

## Polymorphic Associations

### Single Table (simple queries, sparse columns)

```sql
CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    body TEXT NOT NULL,
    commentable_type TEXT NOT NULL,  -- 'Post', 'Photo', 'Video'
    commentable_id INTEGER NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_comments_poly ON comments(commentable_type, commentable_id);
```

### Separate FKs (strict integrity)

```sql
CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    body TEXT NOT NULL,
    post_id INTEGER REFERENCES posts(id),
    photo_id INTEGER REFERENCES photos(id),
    CHECK (
        (post_id IS NOT NULL)::int + 
        (photo_id IS NOT NULL)::int = 1
    )
);
```

---

## Tags/Labels

### Junction Table (standard M:N)

```sql
CREATE TABLE tags (
    id SERIAL PRIMARY KEY,
    name TEXT UNIQUE NOT NULL
);

CREATE TABLE post_tags (
    post_id INTEGER REFERENCES posts(id) ON DELETE CASCADE,
    tag_id INTEGER REFERENCES tags(id) ON DELETE CASCADE,
    PRIMARY KEY (post_id, tag_id)
);

-- Find posts with all specified tags
SELECT p.* FROM posts p
JOIN post_tags pt ON pt.post_id = p.id
JOIN tags t ON t.id = pt.tag_id
WHERE t.name IN ('sql', 'tutorial')
GROUP BY p.id
HAVING COUNT(DISTINCT t.name) = 2;
```

### Array Column (PostgreSQL, simpler)

```sql
CREATE TABLE posts (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    tags TEXT[] DEFAULT '{}'
);

CREATE INDEX idx_posts_tags ON posts USING GIN(tags);

-- Find posts with tag
SELECT * FROM posts WHERE 'sql' = ANY(tags);

-- Find posts with all tags
SELECT * FROM posts WHERE tags @> ARRAY['sql', 'tutorial'];
```

---

## State Machines

```sql
CREATE TYPE order_status AS ENUM ('draft', 'pending', 'paid', 'shipped', 'delivered', 'cancelled');

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    status order_status NOT NULL DEFAULT 'draft'
);

-- Status history for auditing
CREATE TABLE order_status_history (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    from_status order_status,
    to_status order_status NOT NULL,
    changed_at TIMESTAMPTZ DEFAULT NOW()
);
```

---

## Full-Text Search

### PostgreSQL

```sql
-- Add search vector column
ALTER TABLE posts ADD COLUMN search_vector tsvector;

-- Populate and index
UPDATE posts SET search_vector = to_tsvector('english', title || ' ' || body);
CREATE INDEX idx_posts_search ON posts USING GIN(search_vector);

-- Search
SELECT * FROM posts WHERE search_vector @@ to_tsquery('english', 'database & performance');

-- Auto-update trigger
CREATE TRIGGER posts_search_update
BEFORE INSERT OR UPDATE ON posts
FOR EACH ROW EXECUTE FUNCTION 
    tsvector_update_trigger(search_vector, 'pg_catalog.english', title, body);
```

### SQLite (FTS5)

```sql
CREATE VIRTUAL TABLE posts_fts USING fts5(title, body, content=posts, content_rowid=id);

-- Search
SELECT * FROM posts_fts WHERE posts_fts MATCH 'database performance';
```

---

## Versioning (Keep History)

```sql
CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    version INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE document_versions (
    id SERIAL PRIMARY KEY,
    document_id INTEGER REFERENCES documents(id),
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    version INTEGER NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Save version before update
CREATE OR REPLACE FUNCTION save_document_version()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO document_versions (document_id, title, body, version)
    VALUES (OLD.id, OLD.title, OLD.body, OLD.version);
    NEW.version = OLD.version + 1;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER documents_version
BEFORE UPDATE ON documents
FOR EACH ROW EXECUTE FUNCTION save_document_version();
```

---

## Settings/Config (Key-Value)

### Simple Table

```sql
CREATE TABLE settings (
    key TEXT PRIMARY KEY,
    value JSONB NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Get setting
SELECT value->>'theme' FROM settings WHERE key = 'user_prefs';

-- Upsert setting
INSERT INTO settings (key, value) VALUES ('user_prefs', '{"theme": "dark"}')
ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value, updated_at = NOW();
```

### Per-User Settings

```sql
CREATE TABLE user_settings (
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    key TEXT NOT NULL,
    value JSONB NOT NULL,
    PRIMARY KEY (user_id, key)
);
```

---

## Time-Series Data

```sql
-- Partitioning by month (PostgreSQL 10+)
CREATE TABLE metrics (
    id SERIAL,
    recorded_at TIMESTAMPTZ NOT NULL,
    metric_name TEXT NOT NULL,
    value NUMERIC NOT NULL
) PARTITION BY RANGE (recorded_at);

CREATE TABLE metrics_2026_01 PARTITION OF metrics
FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');

CREATE TABLE metrics_2026_02 PARTITION OF metrics
FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');

-- Automatic partition creation with pg_partman extension
```

---

## Counting (Exact vs Approximate)

```sql
-- Exact count (slow on large tables)
SELECT COUNT(*) FROM large_table;

-- Approximate count (PostgreSQL, instant)
SELECT reltuples::bigint AS estimate 
FROM pg_class WHERE relname = 'large_table';

-- Cached count (maintain manually)
CREATE TABLE table_counts (
    table_name TEXT PRIMARY KEY,
    row_count BIGINT NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "sql",
  "displayName": "SQL",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771586427721,
    "commit": "https://github.com/openclaw/skills/commit/d887a76ae620c2c8d88ae41eb67938b39c5eb5b2"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770676879325,
      "commit": "https://github.com/openclaw/skills/commit/3825285e51edcf96421f83f55e4ebaecdde66948"
    }
  ]
}
```

