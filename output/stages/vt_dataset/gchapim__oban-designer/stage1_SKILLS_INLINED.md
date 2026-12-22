---
name: oban-designer
description: "Design and implement Oban background job workers for Elixir. Configure queues, retry strategies, uniqueness constraints, cron scheduling, and error handling. Generate Oban workers, queue config, and test setups. Use when adding background jobs, async processing, scheduled tasks, or recurring cron jobs to an Elixir project using Oban."
---

# Oban Designer

## Installation

```elixir
# mix.exs
{:oban, "~> 2.18"}

# config/config.exs
config :my_app, Oban,
  repo: MyApp.Repo,
  queues: [default: 10, mailers: 20, webhooks: 50, events: 5],
  plugins: [
    Oban.Plugins.Pruner,
    {Oban.Plugins.Cron, crontab: [
      {"0 2 * * *", MyApp.Workers.DailyCleanup},
      {"*/5 * * * *", MyApp.Workers.MetricsCollector}
    ]}
  ]

# In application.ex children:
{Oban, Application.fetch_env!(:my_app, Oban)}
```

Generate the Oban migrations:

```bash
mix ecto.gen.migration add_oban_jobs_table
```

```elixir
defmodule MyApp.Repo.Migrations.AddObanJobsTable do
  use Ecto.Migration
  def up, do: Oban.Migration.up(version: 12)
  def down, do: Oban.Migration.down(version: 1)
end
```

## Worker Implementation

### Basic Worker

```elixir
defmodule MyApp.Workers.SendEmail do
  use Oban.Worker,
    queue: :mailers,
    max_attempts: 5,
    priority: 1

  @impl Oban.Worker
  def perform(%Oban.Job{args: %{"to" => to, "template" => template} = args}) do
    case MyApp.Mailer.deliver(to, template, args) do
      {:ok, _} -> :ok
      {:error, :temporary} -> {:error, "temporary failure"}  # Will retry
      {:error, :permanent} -> {:cancel, "invalid address"}   # Won't retry
    end
  end
end
```

### Return Values

| Return | Effect |
|--------|--------|
| `:ok` | Job marked complete |
| `{:ok, result}` | Job marked complete |
| `{:error, reason}` | Job retried (counts as attempt) |
| `{:cancel, reason}` | Job cancelled, no more retries |
| `{:snooze, seconds}` | Re-scheduled, doesn't count as attempt |
| `{:discard, reason}` | Job discarded (Oban 2.17+) |

## Queue Configuration

See [references/worker-patterns.md](references/worker-patterns.md) for common worker patterns.

### Sizing Guidelines

| Queue | Concurrency | Use Case |
|-------|------------|----------|
| `default` | 10 | General-purpose |
| `mailers` | 20 | Email delivery (I/O bound) |
| `webhooks` | 50 | Webhook delivery (I/O bound, high volume) |
| `media` | 5 | Image/video processing (CPU bound) |
| `events` | 5 | Analytics, audit logs |
| `critical` | 3 | Billing, payments |

### Queue Priority

Jobs within a queue execute by priority (0 = highest). Use sparingly:

```elixir
%{user_id: user.id}
|> MyApp.Workers.SendEmail.new(priority: 0)  # Urgent
|> Oban.insert()
```

## Retry Strategies

### Default Backoff

Oban uses exponential backoff: `attempt^4 + attempt` seconds.

### Custom Backoff

```elixir
defmodule MyApp.Workers.WebhookDelivery do
  use Oban.Worker,
    queue: :webhooks,
    max_attempts: 10

  @impl Oban.Worker
  def backoff(%Oban.Job{attempt: attempt}) do
    # Exponential with jitter: 2^attempt + random(0..30)
    trunc(:math.pow(2, attempt)) + :rand.uniform(30)
  end

  @impl Oban.Worker
  def perform(%Oban.Job{args: args}) do
    # ...
  end
end
```

### Timeout

```elixir
use Oban.Worker, queue: :media

@impl Oban.Worker
def timeout(%Oban.Job{args: %{"size" => "large"}}), do: :timer.minutes(10)
def timeout(_job), do: :timer.minutes(2)
```

## Uniqueness

Prevent duplicate jobs:

```elixir
defmodule MyApp.Workers.SyncAccount do
  use Oban.Worker,
    queue: :default,
    unique: [
      period: 300,               # 5 minutes
      states: [:available, :scheduled, :executing, :retryable],
      keys: [:account_id]        # Unique by this arg key
    ]
end
```

### Unique Options

| Option | Default | Description |
|--------|---------|-------------|
| `period` | 60 | Seconds to enforce uniqueness (`:infinity` for forever) |
| `states` | all active | Which job states to check |
| `keys` | all args | Specific arg keys to compare |
| `timestamp` | `:inserted_at` | Use `:scheduled_at` for scheduled uniqueness |

### Replace Existing

```elixir
%{account_id: id}
|> MyApp.Workers.SyncAccount.new(
  replace: [:scheduled_at],    # Update scheduled_at if duplicate
  schedule_in: 60
)
|> Oban.insert()
```

## Cron Scheduling

```elixir
# config.exs
plugins: [
  {Oban.Plugins.Cron, crontab: [
    {"0 */6 * * *", MyApp.Workers.DigestEmail},
    {"0 2 * * *", MyApp.Workers.DailyCleanup},
    {"0 0 1 * *", MyApp.Workers.MonthlyReport},
    {"*/5 * * * *", MyApp.Workers.HealthCheck, args: %{service: "api"}},
  ]}
]
```

Cron expressions: `minute hour day_of_month month day_of_week`.

## Inserting Jobs

```elixir
# Immediate
%{user_id: user.id, template: "welcome"}
|> MyApp.Workers.SendEmail.new()
|> Oban.insert()

# Scheduled
%{report_id: id}
|> MyApp.Workers.GenerateReport.new(schedule_in: 3600)
|> Oban.insert()

# Scheduled at specific time
%{report_id: id}
|> MyApp.Workers.GenerateReport.new(scheduled_at: ~U[2024-01-01 00:00:00Z])
|> Oban.insert()

# Bulk insert
changesets = Enum.map(users, fn user ->
  MyApp.Workers.SendEmail.new(%{user_id: user.id})
end)
Oban.insert_all(changesets)

# Inside Ecto.Multi
Ecto.Multi.new()
|> Ecto.Multi.insert(:user, changeset)
|> Oban.insert(:welcome_email, fn %{user: user} ->
  MyApp.Workers.SendEmail.new(%{user_id: user.id})
end)
|> Repo.transaction()
```

## Oban Pro Features

Available with Oban Pro license:

### Batch (group of jobs)

```elixir
# Process items in batch, run callback when all complete
batch = MyApp.Workers.ProcessItem.new_batch(
  items |> Enum.map(&%{item_id: &1.id}),
  callback: {MyApp.Workers.BatchComplete, %{batch_name: "import"}}
)
Oban.insert_all(batch)
```

### Workflow (job dependencies)

```elixir
Oban.Pro.Workflow.new()
|> Oban.Pro.Workflow.add(:extract, MyApp.Workers.Extract.new(%{file: path}))
|> Oban.Pro.Workflow.add(:transform, MyApp.Workers.Transform.new(%{}), deps: [:extract])
|> Oban.Pro.Workflow.add(:load, MyApp.Workers.Load.new(%{}), deps: [:transform])
|> Oban.insert_all()
```

### Chunk (aggregate multiple jobs)

```elixir
defmodule MyApp.Workers.BulkIndex do
  use Oban.Pro.Workers.Chunk,
    queue: :indexing,
    size: 100,            # Process 100 at a time
    timeout: 30_000       # Or after 30s

  @impl true
  def process(jobs) do
    items = Enum.map(jobs, & &1.args)
    SearchIndex.bulk_upsert(items)
    :ok
  end
end
```

## Testing

See [references/testing-oban.md](references/testing-oban.md) for detailed testing patterns.

### Setup

```elixir
# config/test.exs
config :my_app, Oban,
  testing: :manual  # or :inline for synchronous execution

# test_helper.exs (if using :manual)
Oban.Testing.start()
```

### Asserting Job Enqueued

```elixir
use Oban.Testing, repo: MyApp.Repo

test "enqueues welcome email on signup" do
  {:ok, user} = Accounts.register(%{email: "test@example.com"})

  assert_enqueued worker: MyApp.Workers.SendEmail,
    args: %{user_id: user.id, template: "welcome"},
    queue: :mailers
end
```

### Executing Jobs in Tests

```elixir
test "processes email delivery" do
  {:ok, _} =
    perform_job(MyApp.Workers.SendEmail, %{
      "to" => "user@example.com",
      "template" => "welcome"
    })
end
```

## Monitoring

### Telemetry Events

```elixir
# Attach in application.ex
:telemetry.attach_many("oban-logger", [
  [:oban, :job, :start],
  [:oban, :job, :stop],
  [:oban, :job, :exception]
], &MyApp.ObanTelemetry.handle_event/4, %{})
```

### Key Metrics to Track

- Job execution duration (p50, p95, p99)
- Queue depth (available jobs per queue)
- Error rate per worker
- Retry rate per worker

## [Additional Markdown]

### references/testing-oban.md

# Testing Oban Workers Reference

## Test Configuration

### Manual Mode (recommended)

Jobs are inserted into the database but not executed. Assert enqueued jobs and run them manually.

```elixir
# config/test.exs
config :my_app, Oban, testing: :manual
```

### Inline Mode

Jobs execute synchronously in the inserting process. Simpler but can mask concurrency issues.

```elixir
# config/test.exs
config :my_app, Oban, testing: :inline
```

## Using Oban.Testing

```elixir
defmodule MyApp.Workers.SendEmailTest do
  use MyApp.DataCase, async: true
  use Oban.Testing, repo: MyApp.Repo

  alias MyApp.Workers.SendEmail
```

## Assert Job Enqueued

After code that enqueues a job, assert it was enqueued correctly:

```elixir
test "signup enqueues welcome email" do
  {:ok, user} = Accounts.register(%{email: "new@example.com", name: "New"})

  assert_enqueued(
    worker: SendEmail,
    args: %{user_id: user.id, template: "welcome"},
    queue: :mailers
  )
end

# With scheduled_at
test "schedules reminder for later" do
  {:ok, _} = Reminders.schedule(user, :weekly)

  assert_enqueued(
    worker: MyApp.Workers.Reminder,
    args: %{user_id: user.id},
    scheduled_at: {DateTime.utc_now(), delta: 5}  # Within 5 seconds
  )
end
```

## Refute Job Enqueued

```elixir
test "does not enqueue for unsubscribed user" do
  user = insert(:user, email_subscribed: false)
  Accounts.create_item(user, %{name: "test"})

  refute_enqueued(worker: SendEmail, args: %{user_id: user.id})
end
```

## Assert All Enqueued

Check multiple jobs at once:

```elixir
test "enqueues jobs for all team members" do
  team = insert(:team)
  members = insert_list(3, :user, team_id: team.id)

  Notifications.notify_team(team.id, "update")

  for member <- members do
    assert_enqueued(
      worker: MyApp.Workers.DispatchNotification,
      args: %{user_id: member.id}
    )
  end
end
```

## Execute Jobs with perform_job

Test worker logic directly without actually enqueuing:

```elixir
test "sends email successfully" do
  user = insert(:user)

  assert :ok =
    perform_job(SendEmail, %{
      "user_id" => user.id,
      "template" => "welcome"
    })
end

test "cancels on invalid address" do
  assert {:cancel, _reason} =
    perform_job(SendEmail, %{
      "to" => "invalid",
      "template" => "welcome"
    })
end

test "retries on temporary failure" do
  # Setup mock to return temporary error
  expect(MyApp.MailerMock, :deliver, fn _ -> {:error, :temporary} end)

  assert {:error, _} =
    perform_job(SendEmail, %{
      "to" => "user@example.com",
      "template" => "welcome"
    })
end
```

## Testing with Job Options

Pass job options (attempt, priority, etc.) to `perform_job`:

```elixir
test "cancels after too many attempts" do
  result = perform_job(SendEmail,
    %{"to" => "flaky@example.com", "template" => "welcome"},
    attempt: 5
  )

  assert {:cancel, _} = result
end
```

## Testing Uniqueness

```elixir
test "deduplicates sync jobs" do
  args = %{account_id: "acc_123"}

  {:ok, job1} = MyApp.Workers.SyncAccount.new(args) |> Oban.insert()
  {:ok, job2} = MyApp.Workers.SyncAccount.new(args) |> Oban.insert()

  # Same job returned (not a new one)
  assert job1.id == job2.id
end
```

## Testing Cron Workers

Cron workers are just regular workers. Test the `perform/1` function directly:

```elixir
test "daily cleanup removes expired tokens" do
  expired = insert(:user_token, inserted_at: days_ago(60))
  fresh = insert(:user_token, inserted_at: days_ago(1))

  assert :ok = perform_job(MyApp.Workers.DailyCleanup, %{})

  refute Repo.get(UserToken, expired.id)
  assert Repo.get(UserToken, fresh.id)
end
```

## Drain Queue (Manual Mode)

Process all pending jobs in tests:

```elixir
test "processes all pending emails" do
  for i <- 1..5 do
    %{user_id: "user_#{i}"}
    |> SendEmail.new()
    |> Oban.insert()
  end

  assert %{success: 5, failure: 0} = Oban.drain_queue(queue: :mailers)
end
```

## Testing with Ecto.Multi

```elixir
test "enqueues job within transaction" do
  assert {:ok, %{user: user, welcome_email: job}} =
    Ecto.Multi.new()
    |> Ecto.Multi.insert(:user, User.changeset(%User{}, valid_attrs()))
    |> Oban.insert(:welcome_email, fn %{user: user} ->
      SendEmail.new(%{user_id: user.id, template: "welcome"})
    end)
    |> Repo.transaction()

  assert job.worker == "MyApp.Workers.SendEmail"
  assert_enqueued(worker: SendEmail, args: %{user_id: user.id})
end
```

## Helper Functions

```elixir
# test/support/helpers.ex
defmodule MyApp.TestHelpers do
  def days_ago(n) do
    DateTime.utc_now() |> DateTime.add(-n, :day)
  end

  def hours_ago(n) do
    DateTime.utc_now() |> DateTime.add(-n, :hour)
  end
end
```

### references/worker-patterns.md

# Worker Patterns Reference

## Email Delivery Worker

```elixir
defmodule MyApp.Workers.DeliverEmail do
  @moduledoc "Delivers transactional emails via the mailer."
  use Oban.Worker,
    queue: :mailers,
    max_attempts: 5,
    unique: [period: 300, keys: [:to, :template]]

  @impl Oban.Worker
  def perform(%Oban.Job{args: %{"to" => to, "template" => template} = args}) do
    subject = Map.get(args, "subject", default_subject(template))
    data = Map.get(args, "data", %{})

    email = MyApp.Emails.build(to, template, subject, data)

    case MyApp.Mailer.deliver(email) do
      {:ok, _meta} ->
        :ok

      {:error, %{status: status}} when status in 400..499 ->
        {:cancel, "permanent failure: #{status}"}

      {:error, reason} ->
        {:error, reason}
    end
  end

  defp default_subject("welcome"), do: "Welcome!"
  defp default_subject("reset_password"), do: "Reset your password"
  defp default_subject(template), do: "Notification: #{template}"
end
```

## Webhook Delivery Worker

```elixir
defmodule MyApp.Workers.DeliverWebhook do
  @moduledoc "Delivers webhook payloads to subscriber endpoints."
  use Oban.Worker,
    queue: :webhooks,
    max_attempts: 10

  require Logger

  @impl Oban.Worker
  def backoff(%Oban.Job{attempt: attempt}) do
    # 1s, 4s, 16s, 64s, 256s, 1024s, ...
    trunc(:math.pow(4, attempt))
  end

  @impl Oban.Worker
  def timeout(_job), do: :timer.seconds(30)

  @impl Oban.Worker
  def perform(%Oban.Job{args: args, attempt: attempt}) do
    %{"url" => url, "event" => event, "payload" => payload} = args
    headers = build_headers(args)

    case Req.post(url, json: payload, headers: headers, receive_timeout: 25_000) do
      {:ok, %{status: status}} when status in 200..299 ->
        :ok

      {:ok, %{status: 410}} ->
        Logger.info("Webhook endpoint gone: #{url}")
        {:cancel, "endpoint returned 410 Gone"}

      {:ok, %{status: status, body: body}} ->
        Logger.warning("Webhook failed: #{status} - #{inspect(body)}")
        {:error, "HTTP #{status}"}

      {:error, %Req.TransportError{reason: reason}} ->
        {:error, "transport: #{inspect(reason)}"}
    end
  end

  defp build_headers(%{"secret" => secret} = args) do
    payload = Jason.encode!(args["payload"])
    signature = :crypto.mac(:hmac, :sha256, secret, payload) |> Base.encode16(case: :lower)
    [{"x-webhook-signature", signature}, {"content-type", "application/json"}]
  end

  defp build_headers(_args) do
    [{"content-type", "application/json"}]
  end
end
```

## Cleanup/Pruning Worker

```elixir
defmodule MyApp.Workers.DailyCleanup do
  @moduledoc "Prunes stale records daily."
  use Oban.Worker,
    queue: :default,
    max_attempts: 3

  import Ecto.Query
  alias MyApp.Repo

  @impl Oban.Worker
  def perform(%Oban.Job{}) do
    cutoff = DateTime.utc_now() |> DateTime.add(-30, :day)

    # Delete expired tokens
    {token_count, _} =
      from(t in MyApp.Accounts.UserToken, where: t.inserted_at < ^cutoff)
      |> Repo.delete_all()

    # Delete old read notifications
    {notif_count, _} =
      from(n in MyApp.Notifications.Notification,
        where: n.read_at < ^cutoff
      )
      |> Repo.delete_all()

    Logger.info("Cleanup: deleted #{token_count} tokens, #{notif_count} notifications")
    :ok
  end
end
```

## Digest/Report Worker

```elixir
defmodule MyApp.Workers.WeeklyDigest do
  @moduledoc "Sends weekly digest email to users."
  use Oban.Worker,
    queue: :mailers,
    max_attempts: 3,
    unique: [period: :timer.hours(20), keys: [:user_id]]

  @impl Oban.Worker
  def perform(%Oban.Job{args: %{"user_id" => user_id}}) do
    user = MyApp.Accounts.get_user!(user_id)
    one_week_ago = DateTime.utc_now() |> DateTime.add(-7, :day)

    stats = %{
      new_items: MyApp.Items.count_since(user_id, one_week_ago),
      notifications: MyApp.Notifications.count_since(user_id, one_week_ago)
    }

    if stats.new_items > 0 or stats.notifications > 0 do
      MyApp.Mailer.deliver_digest(user, stats)
    else
      :ok  # Nothing to report
    end
  end
end
```

## Import/ETL Worker

```elixir
defmodule MyApp.Workers.ImportCSV do
  @moduledoc "Imports records from a CSV file."
  use Oban.Worker,
    queue: :default,
    max_attempts: 1  # Don't retry imports

  @impl Oban.Worker
  def timeout(_job), do: :timer.minutes(10)

  @impl Oban.Worker
  def perform(%Oban.Job{args: %{"file_path" => path, "tenant_id" => tenant_id}}) do
    path
    |> File.stream!()
    |> CSV.decode!(headers: true)
    |> Stream.chunk_every(500)
    |> Enum.each(fn batch ->
      entries = Enum.map(batch, &build_entry(&1, tenant_id))
      MyApp.Repo.insert_all(MyApp.Items.Item, entries,
        on_conflict: :replace_all,
        conflict_target: [:tenant_id, :external_id]
      )
    end)

    :ok
  end

  defp build_entry(row, tenant_id) do
    now = DateTime.utc_now()
    %{
      id: Ecto.UUID.generate(),
      external_id: row["id"],
      name: row["name"],
      tenant_id: tenant_id,
      inserted_at: now,
      updated_at: now
    }
  end
end
```

## Notification Dispatch Worker

```elixir
defmodule MyApp.Workers.DispatchNotification do
  @moduledoc "Routes notifications to the right channel (push, email, sms)."
  use Oban.Worker,
    queue: :default,
    max_attempts: 5,
    unique: [period: 60, keys: [:notification_id]]

  @impl Oban.Worker
  def perform(%Oban.Job{args: %{"notification_id" => id}}) do
    notification = MyApp.Notifications.get_notification!(id)
    preferences = MyApp.Accounts.get_notification_preferences(notification.user_id)

    results =
      preferences.channels
      |> Enum.map(&dispatch(notification, &1))
      |> Enum.filter(&match?({:error, _}, &1))

    case results do
      [] -> :ok
      errors -> {:error, "partial failure: #{inspect(errors)}"}
    end
  end

  defp dispatch(notification, :push), do: MyApp.Push.deliver(notification)
  defp dispatch(notification, :email), do: MyApp.Emails.deliver(notification)
  defp dispatch(notification, :sms), do: MyApp.SMS.deliver(notification)
end
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gchapim",
  "slug": "oban-designer",
  "displayName": "Oban Designer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770239764624,
    "commit": "https://github.com/clawdbot/skills/commit/a09d14490c0af607c93af58ddf7c70ed4b816921"
  },
  "history": []
}
```

