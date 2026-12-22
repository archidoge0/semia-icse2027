---
name: elixir-dev
description: "Elixir/Phoenix development companion. Run and interpret mix test, mix credo, mix dialyzer, mix format. Generate modules following OTP conventions: contexts, schemas, GenServers, supervisors, tasks. Debug compilation errors and warnings. Help with Ecto migrations, queries, changesets, and associations. Use for any Elixir or Phoenix development task including writing modules, fixing tests, refactoring code, or understanding OTP patterns."
---

# Elixir Dev

## Running Mix Commands

See [references/mix-commands.md](references/mix-commands.md) for full command reference.

### Test

```bash
# Run all tests
mix test

# Specific file or line
mix test test/my_app/accounts_test.exs:42

# By tag
mix test --only integration

# Failed only (requires --failed flag from prior run)
mix test --failed

# With coverage
mix test --cover
```

**Interpreting failures:**
- `** (MatchError)` — Pattern match failed; check return value shape.
- `** (Ecto.NoResultsError)` — `Repo.get!` with non-existent ID; use `Repo.get` or seed data.
- `** (DBConnection.OwnershipError)` — Missing `async: true` or sandbox setup.
- `no function clause matching` — Wrong arity or unexpected arg type.

### Credo

```bash
mix credo --strict
mix credo suggest --format json
mix credo explain MyApp.Module  # Explain issues for specific module
```

**Common Credo fixes:**
- `Credo.Check.Readability.ModuleDoc` — Add `@moduledoc`.
- `Credo.Check.Refactor.CyclomaticComplexity` — Extract helper functions.
- `Credo.Check.Design.TagTODO` — Address or remove TODO comments.

### Dialyzer

```bash
mix dialyzer
mix dialyzer --format short
```

**Common Dialyzer warnings:**
- `The pattern can never match` — Dead code or wrong type in pattern.
- `Function has no local return` — Crashes on all paths; check internal calls.
- `The call will never return` — Calling a function that always raises.
- Fix: Add `@spec` annotations; use `@dialyzer {:nowarn_function, func: arity}` as last resort.

### Format

```bash
mix format
mix format --check-formatted  # CI mode — exit 1 if unformatted
```

## Module Generation

Always include `@moduledoc`, `@doc`, and `@spec` on public functions.

### Context Module

```elixir
defmodule MyApp.Notifications do
  @moduledoc """
  Manages notification delivery and preferences.
  """
  import Ecto.Query
  alias MyApp.Repo
  alias MyApp.Notifications.Notification

  @doc "List notifications for a user, most recent first."
  @spec list_notifications(String.t(), keyword()) :: [Notification.t()]
  def list_notifications(user_id, opts \\ []) do
    limit = Keyword.get(opts, :limit, 50)

    Notification
    |> where(user_id: ^user_id)
    |> order_by(desc: :inserted_at)
    |> limit(^limit)
    |> Repo.all()
  end
end
```

### Schema Module

```elixir
defmodule MyApp.Notifications.Notification do
  @moduledoc """
  Schema for push/email/sms notifications.
  """
  use Ecto.Schema
  import Ecto.Changeset

  @type t :: %__MODULE__{}

  @primary_key {:id, :binary_id, autogenerate: true}
  @foreign_key_type :binary_id
  @timestamps_opts [type: :utc_datetime_usec]

  schema "notifications" do
    field :channel, Ecto.Enum, values: [:push, :email, :sms]
    field :title, :string
    field :body, :string
    field :delivered_at, :utc_datetime_usec
    field :user_id, :binary_id

    timestamps()
  end

  @required ~w(channel title body user_id)a

  @doc false
  def changeset(notification, attrs) do
    notification
    |> cast(attrs, @required ++ [:delivered_at])
    |> validate_required(@required)
    |> validate_length(:title, max: 255)
  end
end
```

## OTP Patterns

See [references/otp-patterns.md](references/otp-patterns.md) for GenServer, Supervisor, Agent, Task patterns.

### When to Use What

| Pattern | Use When |
|---------|----------|
| GenServer | Stateful process with sync/async calls (cache, rate limiter, connection pool) |
| Agent | Simple state wrapper with no complex logic |
| Task | One-off async work, fire-and-forget or awaited |
| Task.Supervisor | Supervised fire-and-forget tasks |
| Supervisor | Managing child process lifecycles |
| Registry | Process lookup by name/key |
| DynamicSupervisor | Starting children at runtime |

### GenServer Template

```elixir
defmodule MyApp.RateLimiter do
  @moduledoc "Token bucket rate limiter."
  use GenServer

  # Client API
  def start_link(opts) do
    name = Keyword.get(opts, :name, __MODULE__)
    GenServer.start_link(__MODULE__, opts, name: name)
  end

  @spec check_rate(String.t()) :: :ok | {:error, :rate_limited}
  def check_rate(key), do: GenServer.call(__MODULE__, {:check, key})

  # Server callbacks
  @impl true
  def init(opts) do
    {:ok, %{limit: Keyword.get(opts, :limit, 100), window_ms: 60_000, buckets: %{}}}
  end

  @impl true
  def handle_call({:check, key}, _from, state) do
    now = System.monotonic_time(:millisecond)
    {count, state} = increment(state, key, now)
    if count <= state.limit, do: {:reply, :ok, state}, else: {:reply, {:error, :rate_limited}, state}
  end

  defp increment(state, key, now) do
    # Implementation
  end
end
```

## Common Compilation Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `module X is not available` | Missing dep or typo | Check `mix.exs` deps, verify module name |
| `undefined function X/N` | Not imported/aliased | Add `import`, `alias`, or full module path |
| `(CompileError) redefining module` | Duplicate module name | Rename one of them |
| `protocol not implemented` | Missing protocol impl | Add `defimpl` for your struct |
| `cannot use ^x outside of match` | Pin in wrong position | Move to pattern match context |

## Ecto Query Patterns

### Dynamic Filters

```elixir
def list(filters) do
  Enum.reduce(filters, base_query(), fn
    {:status, val}, q -> where(q, [r], r.status == ^val)
    {:since, dt}, q -> where(q, [r], r.inserted_at >= ^dt)
    {:search, term}, q -> where(q, [r], ilike(r.name, ^"%#{term}%"))
    _, q -> q
  end)
  |> Repo.all()
end
```

### Preloading

```elixir
# Query-time preload (single query with join)
from(p in Post, join: a in assoc(p, :author), preload: [author: a])

# Separate query preload
Post |> Repo.all() |> Repo.preload(:author)

# Nested
Repo.preload(posts, [comments: :author])
```

### Aggregates

```elixir
from(o in Order,
  where: o.tenant_id == ^tenant_id,
  group_by: o.status,
  select: {o.status, count(o.id), sum(o.amount)}
)
|> Repo.all()
```

## Phoenix LiveView Basics

### Mount + Handle Events

```elixir
defmodule MyAppWeb.DashboardLive do
  use MyAppWeb, :live_view

  @impl true
  def mount(_params, _session, socket) do
    {:ok, assign(socket, items: [], loading: true)}
  end

  @impl true
  def handle_event("delete", %{"id" => id}, socket) do
    MyApp.Items.delete_item!(id)
    {:noreply, assign(socket, items: MyApp.Items.list_items())}
  end

  @impl true
  def render(assigns) do
    ~H"""
    <div :for={item <- @items}>
      <span><%= item.name %></span>
      <button phx-click="delete" phx-value-id={item.id}>Delete</button>
    </div>
    """
  end
end
```

### PubSub for Real-time

```elixir
# Subscribe in mount
def mount(_, _, socket) do
  if connected?(socket), do: Phoenix.PubSub.subscribe(MyApp.PubSub, "items")
  {:ok, assign(socket, items: list_items())}
end

# Broadcast from context
def create_item(attrs) do
  with {:ok, item} <- %Item{} |> Item.changeset(attrs) |> Repo.insert() do
    Phoenix.PubSub.broadcast(MyApp.PubSub, "items", {:item_created, item})
    {:ok, item}
  end
end

# Handle in LiveView
def handle_info({:item_created, item}, socket) do
  {:noreply, update(socket, :items, &[item | &1])}
end
```

## [Additional Markdown]

### references/mix-commands.md

# Mix Commands Reference

## Project Management

```bash
mix new my_app --sup            # New project with supervision tree
mix phx.new my_app --no-html    # Phoenix API-only project
mix deps.get                    # Fetch dependencies
mix deps.update --all           # Update all deps
mix deps.tree                   # Show dependency tree
mix deps.unlock --unused        # Clean unused locks
mix compile                     # Compile project
mix compile --force             # Force recompile everything
mix clean                       # Remove build artifacts
```

## Testing

```bash
mix test                                    # Run all
mix test test/my_app/accounts_test.exs      # Single file
mix test test/my_app/accounts_test.exs:42   # Single test (line)
mix test --only integration                 # By tag
mix test --exclude integration              # Exclude tag
mix test --failed                           # Re-run failures
mix test --cover                            # With coverage
mix test --trace                            # Verbose output
mix test --seed 0                           # Deterministic order
mix test --max-failures 3                   # Stop after N failures
mix test --stale                            # Only changed modules
MIX_ENV=test mix test                       # Explicit env (usually automatic)
```

### Test Tags

```elixir
# In test file
@tag :integration
test "sends email" do ... end

@tag timeout: 120_000
test "slow operation" do ... end

# In test_helper.exs
ExUnit.configure(exclude: [:integration])
```

## Code Quality

```bash
mix format                      # Format all files
mix format --check-formatted    # Check without modifying (CI)
mix format --dry-run            # Show what would change

mix credo                       # Default checks
mix credo --strict              # All checks
mix credo suggest               # Suggestions only
mix credo list                  # List all issues
mix credo explain Credo.Check.Readability.ModuleDoc  # Explain a check
mix credo --format json         # JSON output

mix dialyzer                    # Type checking
mix dialyzer --format short     # Compact output
mix dialyzer --format dialyxir  # Detailed format
```

## Database (Ecto)

```bash
mix ecto.create                 # Create database
mix ecto.drop                   # Drop database
mix ecto.reset                  # Drop + create + migrate + seed

mix ecto.gen.migration create_users  # Generate migration
mix ecto.migrate                     # Run pending migrations
mix ecto.rollback                    # Rollback last migration
mix ecto.rollback --step 3           # Rollback 3 migrations
mix ecto.rollback --to 20240101000000  # Rollback to specific version
mix ecto.migrations                  # List migration status

mix run priv/repo/seeds.exs     # Run seeds
```

## Phoenix

```bash
mix phx.server                  # Start server
mix phx.routes                  # List all routes
mix phx.gen.context Accounts User users email:string name:string
mix phx.gen.json Accounts User users email:string name:string  # JSON resource
mix phx.gen.schema Accounts.User users email:string            # Schema only
mix phx.gen.auth Accounts User users                           # Full auth system
mix phx.digest                  # Digest static assets
```

## Release

```bash
mix release                     # Build release
mix release --overwrite         # Overwrite existing
MIX_ENV=prod mix release        # Production release

# Runtime migrations (in release)
bin/my_app eval "MyApp.Release.migrate()"
```

## IEx

```bash
iex -S mix                      # IEx with project loaded
iex -S mix phx.server           # IEx + Phoenix server

# Inside IEx
recompile()                     # Recompile changed modules
Mix.Task.rerun("ecto.migrate")  # Run mix task
MyApp.Repo.all(MyApp.Accounts.User)  # Query directly
```

## Environment Variables

```bash
MIX_ENV=test mix test           # Set mix env
MIX_ENV=prod mix compile        # Compile for prod
DATABASE_URL=... mix ecto.migrate  # Runtime DB config
```

### references/otp-patterns.md

# OTP Patterns Reference

## GenServer

### Full Template

```elixir
defmodule MyApp.Cache do
  @moduledoc "Simple ETS-backed cache with TTL."
  use GenServer

  require Logger

  # -- Client API --

  def start_link(opts \\ []) do
    name = Keyword.get(opts, :name, __MODULE__)
    GenServer.start_link(__MODULE__, opts, name: name)
  end

  @spec get(term()) :: {:ok, term()} | :miss
  def get(key), do: GenServer.call(__MODULE__, {:get, key})

  @spec put(term(), term(), pos_integer()) :: :ok
  def put(key, value, ttl_ms \\ 300_000), do: GenServer.cast(__MODULE__, {:put, key, value, ttl_ms})

  @spec delete(term()) :: :ok
  def delete(key), do: GenServer.cast(__MODULE__, {:delete, key})

  # -- Server Callbacks --

  @impl true
  def init(opts) do
    table = :ets.new(__MODULE__, [:set, :protected])
    interval = Keyword.get(opts, :sweep_interval, 60_000)
    schedule_sweep(interval)
    {:ok, %{table: table, sweep_interval: interval}}
  end

  @impl true
  def handle_call({:get, key}, _from, %{table: table} = state) do
    result =
      case :ets.lookup(table, key) do
        [{^key, value, expires_at}] ->
          if System.monotonic_time(:millisecond) < expires_at,
            do: {:ok, value},
            else: :miss
        [] -> :miss
      end
    {:reply, result, state}
  end

  @impl true
  def handle_cast({:put, key, value, ttl_ms}, %{table: table} = state) do
    expires_at = System.monotonic_time(:millisecond) + ttl_ms
    :ets.insert(table, {key, value, expires_at})
    {:noreply, state}
  end

  @impl true
  def handle_cast({:delete, key}, %{table: table} = state) do
    :ets.delete(table, key)
    {:noreply, state}
  end

  @impl true
  def handle_info(:sweep, %{table: table, sweep_interval: interval} = state) do
    now = System.monotonic_time(:millisecond)
    # Delete expired entries
    :ets.select_delete(table, [{{:_, :_, :"$1"}, [{:<, :"$1", now}], [true]}])
    schedule_sweep(interval)
    {:noreply, state}
  end

  defp schedule_sweep(interval), do: Process.send_after(self(), :sweep, interval)
end
```

### GenServer Best Practices

- Keep `handle_call` fast; offload heavy work to `handle_continue` or `Task`.
- Use `handle_continue` for post-init setup: `{:ok, state, {:continue, :load_data}}`.
- Return `{:stop, reason, state}` for graceful shutdown.
- Use `@impl true` on all callbacks.
- Trap exits with `Process.flag(:trap_exit, true)` only when needed.

## Supervisor

### Static Supervisor

```elixir
defmodule MyApp.Application do
  use Application

  @impl true
  def start(_type, _args) do
    children = [
      MyApp.Repo,
      {Phoenix.PubSub, name: MyApp.PubSub},
      MyApp.Cache,
      {MyApp.RateLimiter, limit: 100},
      {Task.Supervisor, name: MyApp.TaskSupervisor},
      MyAppWeb.Endpoint
    ]

    opts = [strategy: :one_for_one, name: MyApp.Supervisor]
    Supervisor.start_link(children, opts)
  end
end
```

### Supervision Strategies

| Strategy | Behavior | Use When |
|----------|----------|----------|
| `:one_for_one` | Restart only failed child | Children are independent |
| `:one_for_all` | Restart all on any failure | Children are interdependent |
| `:rest_for_one` | Restart failed + those started after | Sequential dependencies |

### DynamicSupervisor

```elixir
defmodule MyApp.WorkerSupervisor do
  use DynamicSupervisor

  def start_link(init_arg) do
    DynamicSupervisor.start_link(__MODULE__, init_arg, name: __MODULE__)
  end

  @impl true
  def init(_init_arg) do
    DynamicSupervisor.init(strategy: :one_for_one, max_children: 100)
  end

  def start_worker(args) do
    spec = {MyApp.Worker, args}
    DynamicSupervisor.start_child(__MODULE__, spec)
  end

  def stop_worker(pid) do
    DynamicSupervisor.terminate_child(__MODULE__, pid)
  end
end
```

## Agent

```elixir
defmodule MyApp.Counter do
  use Agent

  def start_link(initial \\ 0) do
    Agent.start_link(fn -> initial end, name: __MODULE__)
  end

  def value, do: Agent.get(__MODULE__, & &1)
  def increment, do: Agent.update(__MODULE__, &(&1 + 1))
  def reset, do: Agent.update(__MODULE__, fn _ -> 0 end)
end
```

**When to prefer GenServer over Agent:** When you need `handle_info` (timers, messages from other processes), complex state transitions, or multiple operations that must be atomic.

## Task

### Fire-and-forget (supervised)

```elixir
Task.Supervisor.start_child(MyApp.TaskSupervisor, fn ->
  MyApp.Emails.deliver_welcome(user)
end)
```

### Awaited (with timeout)

```elixir
task = Task.async(fn -> expensive_computation() end)
result = Task.await(task, 30_000)  # 30s timeout
```

### Multiple concurrent tasks

```elixir
tasks = Enum.map(urls, fn url ->
  Task.async(fn -> HTTPClient.get(url) end)
end)

results = Task.await_many(tasks, 10_000)
```

### Task.async_stream (bounded concurrency)

```elixir
items
|> Task.async_stream(&process/1, max_concurrency: 10, timeout: 30_000)
|> Enum.map(fn {:ok, result} -> result end)
```

## Registry

```elixir
# In application supervisor:
{Registry, keys: :unique, name: MyApp.Registry}

# Register a process:
Registry.register(MyApp.Registry, {:worker, worker_id}, %{})

# Look up:
case Registry.lookup(MyApp.Registry, {:worker, worker_id}) do
  [{pid, _meta}] -> {:ok, pid}
  [] -> {:error, :not_found}
end

# Use as GenServer name:
GenServer.start_link(MyWorker, args, name: {:via, Registry, {MyApp.Registry, {:worker, id}}})
```

## Process Linking and Monitoring

```elixir
# Monitor (receive :DOWN message, no crash propagation)
ref = Process.monitor(pid)
receive do
  {:DOWN, ^ref, :process, ^pid, reason} -> handle_down(reason)
end

# Link (bidirectional crash propagation)
Process.link(pid)

# Trap exits (convert EXIT signals to messages)
Process.flag(:trap_exit, true)
receive do
  {:EXIT, ^pid, reason} -> handle_exit(reason)
end
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gchapim",
  "slug": "elixir-dev",
  "displayName": "Elixir Dev",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770104857924,
    "commit": "https://github.com/clawdbot/skills/commit/d2b77e30f55f5e9d29f3c8879c7ddcce0d7980cb"
  },
  "history": []
}
```

