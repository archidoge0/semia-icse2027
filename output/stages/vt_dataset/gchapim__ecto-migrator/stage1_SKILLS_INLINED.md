---
name: ecto-migrator
description: "Generate Ecto migrations from natural language or schema descriptions. Handles tables, columns, indexes, constraints, references, enums, and partitioning. Supports reversible migrations, data migrations, and multi-tenant patterns. Use when creating or modifying database schemas, adding indexes, altering tables, creating enums, or performing data migrations in an Elixir project."
---

# Ecto Migrator

## Generating Migrations

### From Natural Language

Parse the user's description and generate a migration file. Common patterns:

| User Says | Migration Action |
|-----------|-----------------|
| "Create users table with email and name" | `create table(:users)` with columns |
| "Add phone to users" | `alter table(:users), add :phone` |
| "Make email unique on users" | `create unique_index(:users, [:email])` |
| "Add tenant_id to all tables" | Multiple `alter table` with index |
| "Rename status to state on orders" | `rename table(:orders), :status, to: :state` |
| "Remove the legacy_id column from users" | `alter table(:users), remove :legacy_id` |
| "Add a check constraint on orders amount > 0" | `create constraint(:orders, ...)` |

### File Naming

```bash
mix ecto.gen.migration <name>
# Generates: priv/repo/migrations/YYYYMMDDHHMMSS_<name>.exs
```

Name conventions: `create_<table>`, `add_<column>_to_<table>`, `create_<table>_<column>_index`, `alter_<table>_add_<columns>`.

## Migration Template

```elixir
defmodule MyApp.Repo.Migrations.CreateUsers do
  use Ecto.Migration

  def change do
    create table(:users, primary_key: false) do
      add :id, :binary_id, primary_key: true
      add :email, :string, null: false
      add :name, :string, null: false
      add :role, :string, null: false, default: "member"
      add :metadata, :map, default: %{}
      add :tenant_id, :binary_id, null: false

      add :team_id, references(:teams, type: :binary_id, on_delete: :delete_all)

      timestamps(type: :utc_datetime_usec)
    end

    create unique_index(:users, [:tenant_id, :email])
    create index(:users, [:tenant_id])
    create index(:users, [:team_id])
  end
end
```

## Column Types

See [references/column-types.md](references/column-types.md) for complete type mapping and guidance.

Key decisions:
- **IDs**: Use `:binary_id` (UUID) — set `primary_key: false` on table, add `:id` manually.
- **Money**: Use `:integer` (cents) or `:decimal` — never `:float`.
- **Timestamps**: Always `timestamps(type: :utc_datetime_usec)`.
- **Enums**: Use `:string` with app-level `Ecto.Enum` — avoid Postgres enums (hard to migrate).
- **JSON**: Use `:map` (maps to `jsonb`).
- **Arrays**: Use `{:array, :string}` etc.

## Index Strategies

See [references/index-patterns.md](references/index-patterns.md) for detailed index guidance.

### When to Add Indexes

Always index:
- Foreign keys (`_id` columns)
- `tenant_id` (first column in composite indexes)
- Columns used in `WHERE` clauses
- Columns used in `ORDER BY`
- Unique constraints

### Index Types

```elixir
# Standard B-tree
create index(:users, [:tenant_id])

# Unique
create unique_index(:users, [:tenant_id, :email])

# Partial (conditional)
create index(:orders, [:status], where: "status != 'completed'", name: :orders_active_status_idx)

# GIN for JSONB
create index(:events, [:metadata], using: :gin)

# GIN for array columns
create index(:posts, [:tags], using: :gin)

# Composite
create index(:orders, [:tenant_id, :status, :inserted_at])

# Concurrent (no table lock — use in separate migration)
@disable_ddl_transaction true
@disable_migration_lock true

def change do
  create index(:users, [:email], concurrently: true)
end
```

## Constraints

```elixir
# Check constraint
create constraint(:orders, :amount_must_be_positive, check: "amount > 0")

# Exclusion constraint (requires btree_gist extension)
execute "CREATE EXTENSION IF NOT EXISTS btree_gist", ""
create constraint(:reservations, :no_overlapping_bookings,
  exclude: ~s|gist (room_id WITH =, tstzrange(starts_at, ends_at) WITH &&)|
)

# Unique constraint (same as unique_index for most purposes)
create unique_index(:accounts, [:slug])
```

## References (Foreign Keys)

```elixir
add :user_id, references(:users, type: :binary_id, on_delete: :delete_all), null: false
add :team_id, references(:teams, type: :binary_id, on_delete: :nilify_all)
add :parent_id, references(:categories, type: :binary_id, on_delete: :nothing)
```

| `on_delete` | Use When |
|-------------|----------|
| `:delete_all` | Child can't exist without parent (memberships, line items) |
| `:nilify_all` | Child should survive parent deletion (optional association) |
| `:nothing` | Handle in application code (default) |
| `:restrict` | Prevent parent deletion if children exist |

## Multi-Tenant Patterns

### Every Table Gets tenant_id

```elixir
def change do
  create table(:items, primary_key: false) do
    add :id, :binary_id, primary_key: true
    add :name, :string, null: false
    add :tenant_id, :binary_id, null: false
    timestamps(type: :utc_datetime_usec)
  end

  # Always composite index with tenant_id first
  create index(:items, [:tenant_id])
  create unique_index(:items, [:tenant_id, :name])
end
```

### Adding tenant_id to Existing Tables

```elixir
def change do
  alter table(:items) do
    add :tenant_id, :binary_id
  end

  # Backfill in a separate data migration, then:
  # alter table(:items) do
  #   modify :tenant_id, :binary_id, null: false
  # end
end
```

## Data Migrations

**Rule: Never mix schema changes and data changes in the same migration.**

### Safe Data Migration Pattern

```elixir
defmodule MyApp.Repo.Migrations.BackfillUserRoles do
  use Ecto.Migration

  # Don't use schema modules — they may change after this migration runs
  def up do
    execute """
    UPDATE users SET role = 'member' WHERE role IS NULL
    """
  end

  def down do
    # Data migrations may not be reversible
    :ok
  end
end
```

### Batched Data Migration (large tables)

```elixir
def up do
  execute """
  UPDATE users SET role = 'member'
  WHERE id IN (
    SELECT id FROM users WHERE role IS NULL LIMIT 10000
  )
  """

  # For very large tables, use a Task or Oban job instead
end
```

## Reversible vs Irreversible

### Reversible (use `change`)

These are auto-reversible:
- `create table` ↔ `drop table`
- `add column` ↔ `remove column`
- `create index` ↔ `drop index`
- `rename` ↔ `rename`

### Irreversible (use `up`/`down`)

Must define both directions:
- `modify` column type — Ecto can't infer the old type
- `execute` raw SQL
- Data backfills
- Dropping columns with data

```elixir
def up do
  alter table(:users) do
    modify :email, :citext, from: :string  # from: helps reversibility
  end
end

def down do
  alter table(:users) do
    modify :email, :string, from: :citext
  end
end
```

### Using `modify` with `from:`

Phoenix 1.7+ supports `from:` for reversible `modify`:

```elixir
def change do
  alter table(:users) do
    modify :email, :citext, null: false, from: {:string, null: true}
  end
end
```

## PostgreSQL Extensions

```elixir
def change do
  execute "CREATE EXTENSION IF NOT EXISTS citext", "DROP EXTENSION IF EXISTS citext"
  execute "CREATE EXTENSION IF NOT EXISTS pgcrypto", "DROP EXTENSION IF EXISTS pgcrypto"
  execute "CREATE EXTENSION IF NOT EXISTS pg_trgm", "DROP EXTENSION IF EXISTS pg_trgm"
end
```

## Enum Types (PostgreSQL native — use sparingly)

Prefer `Ecto.Enum` with `:string` columns. If you must use Postgres enums:

```elixir
def up do
  execute "CREATE TYPE order_status AS ENUM ('pending', 'confirmed', 'shipped', 'delivered')"

  alter table(:orders) do
    add :status, :order_status, null: false, default: "pending"
  end
end

def down do
  alter table(:orders) do
    remove :status
  end

  execute "DROP TYPE order_status"
end
```

**Warning:** Adding values to Postgres enums requires `ALTER TYPE ... ADD VALUE` which cannot run inside a transaction. Prefer `:string` + `Ecto.Enum`.

## Checklist

- [ ] Primary key: `primary_key: false` + `add :id, :binary_id, primary_key: true`
- [ ] `null: false` on required columns
- [ ] `timestamps(type: :utc_datetime_usec)`
- [ ] Foreign keys with appropriate `on_delete`
- [ ] Index on every foreign key column
- [ ] `tenant_id` indexed (composite with lookup fields)
- [ ] Unique constraints where needed
- [ ] Concurrent indexes in separate migration with `@disable_ddl_transaction true`
- [ ] Data migrations in separate files from schema migrations

## [Additional Markdown]

### references/column-types.md

# Column Types Reference

## Type Mapping: Ecto → PostgreSQL

| Ecto Type | PostgreSQL | Use When |
|-----------|-----------|----------|
| `:string` | `varchar(255)` | Short text: names, emails, slugs, enum values |
| `:text` | `text` | Long text: descriptions, body content, notes |
| `:integer` | `integer` (32-bit) | Counts, small numbers, money in cents |
| `:bigint` | `bigint` (64-bit) | External IDs, large counters, Snowflake IDs |
| `:float` | `double precision` | Scientific data. **Never for money.** |
| `:decimal` | `numeric` | Money, precise decimals. Specify precision/scale. |
| `:boolean` | `boolean` | True/false flags |
| `:binary_id` | `uuid` | Primary keys, foreign keys |
| `:binary` | `bytea` | Raw binary data, file content |
| `:map` | `jsonb` | Schemaless JSON, metadata, settings |
| `{:map, inner}` | `jsonb` | Typed map values |
| `{:array, :string}` | `varchar[]` | Tags, categories, small lists |
| `{:array, :integer}` | `integer[]` | ID lists, numeric arrays |
| `:date` | `date` | Calendar dates (no time) |
| `:time` | `time` | Time of day (no date) |
| `:utc_datetime` | `timestamptz` | Timestamps (second precision) |
| `:utc_datetime_usec` | `timestamptz` | Timestamps (microsecond precision) — **preferred** |
| `:naive_datetime` | `timestamp` | **Avoid** — no timezone info |
| `Ecto.Enum` | `varchar` | Enumerated values (validated in app) |

## Special PostgreSQL Types

| PostgreSQL Type | Ecto Migration Syntax | Use When |
|----------------|----------------------|----------|
| `citext` | `:citext` | Case-insensitive text (emails, usernames). Requires `citext` extension. |
| `inet` | `:inet` | IP addresses |
| `macaddr` | `:macaddr` | MAC addresses |
| `tstzrange` | Custom Ecto type | Time ranges (booking systems) |
| `tsvector` | `:tsvector` | Full-text search |
| `point` | Custom Ecto type | Geographic coordinates |

## Column Options

```elixir
add :email, :string, null: false                        # Required
add :role, :string, null: false, default: "member"      # With default
add :amount, :decimal, precision: 12, scale: 2          # Money
add :count, :integer, default: 0                        # Counter
add :metadata, :map, default: %{}                       # Empty JSON
add :tags, {:array, :string}, default: []               # Empty array
add :score, :float                                      # Nullable by default
add :name, :string, size: 100                           # Custom varchar length
```

## Decision Guide

### IDs

- **Internal PKs/FKs**: `:binary_id` (UUID v4). Set `primary_key: false` on table.
- **External IDs** (Stripe, GitHub): `:string` — they're opaque strings.
- **Snowflake/Twitter IDs**: `:bigint` — they overflow 32-bit integers.
- **Sequential display IDs**: `:integer` or `:bigserial` — human-readable.

### Money

- **Preferred**: `:integer` storing cents/smallest unit. `1099` = $10.99.
- **Alternative**: `:decimal` with `precision: 12, scale: 2`.
- **Never**: `:float` — floating point rounding errors.

```elixir
add :amount_cents, :integer, null: false, default: 0
# OR
add :amount, :decimal, precision: 12, scale: 2, null: false
```

### Text

- `:string` (varchar 255) — emails, names, slugs, short identifiers.
- `:text` — markdown content, descriptions, HTML, anything potentially long.
- `:citext` — case-insensitive lookups (email, username). Needs extension.

### Dates & Times

- `:utc_datetime_usec` — **always use this** for timestamps. Microsecond precision, timezone aware.
- `:date` — birthdays, expiry dates, calendar events (date only).
- `:time` — recurring times ("daily at 09:00").
- **Never** `:naive_datetime` — loses timezone context.

### JSON (`:map`)

Good for:
- User preferences/settings
- Metadata/tags
- Flexible schema attributes
- API response caching

Bad for:
- Data you need to query frequently (use proper columns)
- Data with strict schema requirements (use embedded schemas + columns)

When using `:map`, consider adding a GIN index for queries:

```elixir
add :metadata, :map, default: %{}
create index(:events, [:metadata], using: :gin)
```

### Arrays

Good for:
- Tags: `{:array, :string}`
- Small ID lists: `{:array, :binary_id}`
- Feature flags: `{:array, :string}`

Bad for:
- Large lists (>100 items) — use a join table instead
- Frequently updated lists — arrays rewrite the whole value

### Boolean

- Use for binary flags: `is_active`, `email_verified`, `archived`.
- Always set `null: false` with a `default`:

```elixir
add :is_active, :boolean, null: false, default: true
add :archived, :boolean, null: false, default: false
```

### Enums

**Prefer `:string` + `Ecto.Enum`** over PostgreSQL native enums:

```elixir
# Migration
add :status, :string, null: false, default: "pending"

# Schema
field :status, Ecto.Enum, values: [:pending, :active, :suspended, :deleted]
```

PostgreSQL enums are hard to modify (can't remove values, adding values requires special handling). String columns are flexible and `Ecto.Enum` provides validation.

### references/index-patterns.md

# Index Patterns Reference

## B-tree (Default)

The default index type. Efficient for equality and range queries.

```elixir
# Single column
create index(:users, [:email])

# Composite — column order matters: put high-cardinality / most-filtered first
create index(:orders, [:tenant_id, :status, :inserted_at])

# Descending (for ORDER BY ... DESC queries)
create index(:events, ["inserted_at DESC NULLS LAST"])
```

### When to Use B-tree

- Equality: `WHERE email = ?`
- Range: `WHERE inserted_at > ?`
- Sorting: `ORDER BY inserted_at DESC`
- Prefix of composite: `WHERE tenant_id = ? AND status = ?` (uses first N columns)

### Composite Index Column Order

The leftmost columns must appear in the query's WHERE/ORDER for the index to be used.

```
Index: (tenant_id, status, inserted_at)

✅ WHERE tenant_id = ?
✅ WHERE tenant_id = ? AND status = ?
✅ WHERE tenant_id = ? AND status = ? ORDER BY inserted_at
❌ WHERE status = ?                    (skips tenant_id)
❌ WHERE inserted_at > ?               (skips both)
```

**Rule of thumb:** Most selective column first, but respect query patterns.

## Unique Index

Enforces uniqueness at the database level. Always prefer over application-level checks.

```elixir
# Single column
create unique_index(:users, [:email])

# Composite (unique within scope)
create unique_index(:users, [:tenant_id, :email])

# With name
create unique_index(:accounts, [:slug], name: :accounts_slug_unique)
```

### Partial Unique Index

Unique constraint only on a subset of rows:

```elixir
# Only one active subscription per user
create unique_index(:subscriptions, [:user_id],
  where: "status = 'active'",
  name: :subscriptions_one_active_per_user
)

# Unique email only for non-deleted users
create unique_index(:users, [:email],
  where: "deleted_at IS NULL",
  name: :users_email_active_unique
)
```

## Partial Index

Index only rows matching a condition. Smaller and faster than full indexes.

```elixir
# Index only unprocessed jobs
create index(:jobs, [:priority, :inserted_at],
  where: "status = 'pending'",
  name: :jobs_pending_priority
)

# Index only non-null values
create index(:users, [:phone],
  where: "phone IS NOT NULL",
  name: :users_phone_not_null
)

# Index recent orders only
create index(:orders, [:status],
  where: "inserted_at > '2024-01-01'",
  name: :orders_recent_status
)
```

## GIN Index

Generalized Inverted Index. For containment queries on JSONB, arrays, and full-text search.

```elixir
# JSONB — query: WHERE metadata @> '{"key": "value"}'
create index(:events, [:metadata], using: :gin)

# Array — query: WHERE 'tag' = ANY(tags)
create index(:posts, [:tags], using: :gin)

# Full-text search (tsvector column)
create index(:articles, [:search_vector], using: :gin)

# JSONB path ops (smaller, only supports @> operator)
execute """
CREATE INDEX events_metadata_gin ON events USING gin (metadata jsonb_path_ops)
"""
```

### When to Use GIN

- JSONB containment: `@>`, `?`, `?|`, `?&`
- Array containment: `@>`, `<@`, `&&`
- Full-text search: `@@`

### GIN vs GiST for JSONB

| Feature | GIN | GiST |
|---------|-----|------|
| Query speed | Faster | Slower |
| Insert speed | Slower | Faster |
| Size | Larger | Smaller |
| Best for | Read-heavy, containment | Write-heavy, range |

## Concurrent Index Creation

For large tables in production — avoids table locks.

**Must be in its own migration with DDL transactions disabled.**

```elixir
defmodule MyApp.Repo.Migrations.IndexUsersEmailConcurrently do
  use Ecto.Migration

  @disable_ddl_transaction true
  @disable_migration_lock true

  def change do
    create index(:users, [:email], concurrently: true)
  end
end
```

**Rules:**
- One index per migration (if it fails, you can retry just that one).
- `@disable_ddl_transaction true` — required for CONCURRENTLY.
- `@disable_migration_lock true` — prevents migration lock conflicts.
- Cannot be inside a transaction block.

## Foreign Key Index

Always index foreign key columns. Postgres does NOT auto-index FKs.

```elixir
add :team_id, references(:teams, type: :binary_id, on_delete: :delete_all), null: false

# Always add this:
create index(:users, [:team_id])
```

Without this index, DELETE on the parent table scans the entire child table.

## Multi-Tenant Indexes

Always make `tenant_id` the first column in composite indexes:

```elixir
# Good — tenant_id first
create index(:orders, [:tenant_id, :status])
create unique_index(:users, [:tenant_id, :email])
create index(:events, [:tenant_id, :inserted_at])

# Bad — tenant_id not first (index won't be used for tenant queries)
create index(:orders, [:status, :tenant_id])
```

## Expression Index

Index on a computed expression:

```elixir
# Case-insensitive email lookup
execute """
CREATE INDEX users_email_lower ON users (lower(email))
""", """
DROP INDEX users_email_lower
"""

# Date truncation for grouping
execute """
CREATE INDEX events_date ON events (date_trunc('day', inserted_at))
""", """
DROP INDEX events_date
"""

# JSONB nested field
execute """
CREATE INDEX events_type ON events ((metadata->>'type'))
""", """
DROP INDEX events_type
"""
```

## Index Sizing Guidelines

| Table Size | Index Strategy |
|-----------|----------------|
| < 10K rows | Only unique + FK indexes |
| 10K–1M rows | Add indexes for common queries |
| 1M–100M rows | Partial indexes, expression indexes, analyze query plans |
| > 100M rows | Partitioning, partial indexes, consider covering indexes |

## Checking Index Usage

```sql
-- Unused indexes
SELECT schemaname, relname, indexrelname, idx_scan
FROM pg_stat_user_indexes
WHERE idx_scan = 0 AND indexrelname NOT LIKE '%_pkey';

-- Index sizes
SELECT indexname, pg_size_pretty(pg_relation_size(indexname::regclass))
FROM pg_indexes WHERE tablename = 'your_table';

-- Query plan check
EXPLAIN ANALYZE SELECT * FROM users WHERE tenant_id = 'xxx' AND email = 'yyy';
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gchapim",
  "slug": "ecto-migrator",
  "displayName": "Ecto Migrator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770104996437,
    "commit": "https://github.com/clawdbot/skills/commit/f830d4786122212c44cd16672a83ba814e661333"
  },
  "history": []
}
```

