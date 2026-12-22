---
name: phoenix-api-gen
description: Generate a full Phoenix JSON API from an OpenAPI spec or natural language description. Creates contexts, Ecto schemas, migrations, controllers, JSON views/renderers, router entries, ExUnit tests with factories, auth plugs, and tenant scoping. Use when building a new Phoenix REST API, adding CRUD endpoints, scaffolding resources, or converting an OpenAPI YAML into a Phoenix project.
---

# Phoenix API Generator

## Workflow

### From OpenAPI YAML

1. Parse the OpenAPI spec — extract paths, schemas, request/response bodies.
2. Map each schema to an Ecto schema + migration.
3. Map each path to a controller action; group by resource context.
4. Generate auth plugs from `securitySchemes`.
5. Generate ExUnit tests covering happy path + validation errors.

### From Natural Language

1. Extract resources, fields, types, and relationships from the description.
2. Infer context boundaries (group related resources).
3. Generate schemas, migrations, controllers, views, router, and tests.
4. Ask the user to confirm before writing files.

## File Generation Order

1. Migrations (timestamps prefix: `YYYYMMDDHHMMSS`)
2. Ecto schemas + changesets
3. Context modules (CRUD functions)
4. Controllers + FallbackController
5. JSON renderers (Phoenix 1.7+ `*JSON` modules, or `*View` for older)
6. Router scope + pipelines
7. Auth plugs
8. Tests + factories

## Phoenix Conventions

See [references/phoenix-conventions.md](references/phoenix-conventions.md) for project structure, naming, context patterns.

Key rules:
- One context per bounded domain (e.g., `Accounts`, `Billing`, `Notifications`).
- Context is the public API — controllers never call Repo directly.
- Schemas live under contexts: `MyApp.Accounts.User`.
- Controllers delegate to contexts; return `{:ok, resource}` or `{:error, changeset}`.
- Use `FallbackController` with `action_fallback/1` to handle error tuples.

## Ecto Patterns

See [references/ecto-patterns.md](references/ecto-patterns.md) for schema, changeset, migration details.

Key rules:
- Always use `timestamps(type: :utc_datetime_usec)`.
- Binary IDs: `@primary_key {:id, :binary_id, autogenerate: true}` + `@foreign_key_type :binary_id`.
- Separate `create_changeset/2` and `update_changeset/2` when create/update fields differ.
- Validate required fields, formats, and constraints in changesets — not in controllers.

## Multi-Tenancy

Add `tenant_id :binary_id` to every tenant-scoped table. Pattern:

```elixir
# In context
def list_resources(tenant_id) do
  Resource
  |> where(tenant_id: ^tenant_id)
  |> Repo.all()
end

# In plug — extract tenant from conn and assign
defmodule MyAppWeb.Plugs.SetTenant do
  import Plug.Conn
  def init(opts), do: opts
  def call(conn, _opts) do
    tenant_id = get_req_header(conn, "x-tenant-id") |> List.first()
    assign(conn, :tenant_id, tenant_id)
  end
end
```

Always add a composite index on `[:tenant_id, <resource_id or lookup field>]`.

## Auth Plugs

### API Key

```elixir
defmodule MyAppWeb.Plugs.ApiKeyAuth do
  import Plug.Conn
  def init(opts), do: opts
  def call(conn, _opts) do
    with [key] <- get_req_header(conn, "x-api-key"),
         {:ok, account} <- Accounts.authenticate_api_key(key) do
      assign(conn, :current_account, account)
    else
      _ -> conn |> send_resp(401, "Unauthorized") |> halt()
    end
  end
end
```

### Bearer Token

```elixir
defmodule MyAppWeb.Plugs.BearerAuth do
  import Plug.Conn
  def init(opts), do: opts
  def call(conn, _opts) do
    with ["Bearer " <> token] <- get_req_header(conn, "authorization"),
         {:ok, claims} <- MyApp.Token.verify(token) do
      assign(conn, :current_user, claims)
    else
      _ -> conn |> send_resp(401, "Unauthorized") |> halt()
    end
  end
end
```

## Router Structure

```elixir
scope "/api/v1", MyAppWeb do
  pipe_through [:api, :authenticated]

  resources "/users", UserController, except: [:new, :edit]
  resources "/teams", TeamController, except: [:new, :edit] do
    resources "/members", MemberController, only: [:index, :create, :delete]
  end
end
```

## Test Generation

See [references/test-patterns.md](references/test-patterns.md) for ExUnit, Mox, factory patterns.

Key rules:
- Use `async: true` on all tests that don't share state.
- Use `Ecto.Adapters.SQL.Sandbox` for DB isolation.
- Factory module using `ex_machina` or hand-rolled `build/1`, `insert/1`.
- Test contexts and controllers separately.
- For controllers: test status codes, response body shape, and error cases.
- Mock external services with `Mox` — define behaviours, set expectations in test.

### Controller Test Template

```elixir
defmodule MyAppWeb.UserControllerTest do
  use MyAppWeb.ConnCase, async: true

  import MyApp.Factory

  setup %{conn: conn} do
    user = insert(:user)
    conn = put_req_header(conn, "authorization", "Bearer #{token_for(user)}")
    {:ok, conn: conn, user: user}
  end

  describe "index" do
    test "lists users", %{conn: conn} do
      conn = get(conn, ~p"/api/v1/users")
      assert %{"data" => users} = json_response(conn, 200)
      assert is_list(users)
    end
  end

  describe "create" do
    test "returns 201 with valid params", %{conn: conn} do
      params = params_for(:user)
      conn = post(conn, ~p"/api/v1/users", user: params)
      assert %{"data" => %{"id" => _}} = json_response(conn, 201)
    end

    test "returns 422 with invalid params", %{conn: conn} do
      conn = post(conn, ~p"/api/v1/users", user: %{})
      assert json_response(conn, 422)["errors"] != %{}
    end
  end
end
```

## JSON Renderer (Phoenix 1.7+)

```elixir
defmodule MyAppWeb.UserJSON do
  def index(%{users: users}), do: %{data: for(u <- users, do: data(u))}
  def show(%{user: user}), do: %{data: data(user)}

  defp data(user) do
    %{
      id: user.id,
      email: user.email,
      inserted_at: user.inserted_at
    }
  end
end
```

## Checklist Before Writing

- [ ] Migrations use `timestamps(type: :utc_datetime_usec)`
- [ ] Binary IDs configured if project uses UUIDs
- [ ] Tenant scoping applied where needed
- [ ] Auth plug wired in router pipeline
- [ ] FallbackController handles `{:error, changeset}` and `{:error, :not_found}`
- [ ] Tests cover 200, 201, 404, 422 status codes
- [ ] Factory defined for each schema

## [Additional Markdown]

### references/ecto-patterns.md

# Ecto Patterns Reference

## Schema Template

```elixir
defmodule MyApp.Accounts.User do
  use Ecto.Schema
  import Ecto.Changeset

  @primary_key {:id, :binary_id, autogenerate: true}
  @foreign_key_type :binary_id
  @timestamps_opts [type: :utc_datetime_usec]

  schema "users" do
    field :email, :string
    field :name, :string
    field :role, Ecto.Enum, values: [:admin, :member, :viewer], default: :member
    field :metadata, :map, default: %{}
    field :tenant_id, :binary_id

    has_many :posts, MyApp.Content.Post
    belongs_to :team, MyApp.Teams.Team

    timestamps()
  end

  @required_fields ~w(email name tenant_id)a
  @optional_fields ~w(role metadata)a

  def create_changeset(user, attrs) do
    user
    |> cast(attrs, @required_fields ++ @optional_fields)
    |> validate_required(@required_fields)
    |> validate_format(:email, ~r/^[^\s]+@[^\s]+\.[^\s]+$/)
    |> unique_constraint(:email)
    |> unique_constraint([:tenant_id, :email])
  end

  def update_changeset(user, attrs) do
    user
    |> cast(attrs, [:name, :role, :metadata])
    |> validate_required([:name])
  end
end
```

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

      add :team_id, references(:teams, type: :binary_id, on_delete: :delete_all),
        null: false

      timestamps(type: :utc_datetime_usec)
    end

    create unique_index(:users, [:tenant_id, :email])
    create index(:users, [:tenant_id])
    create index(:users, [:team_id])
  end
end
```

## Changeset Patterns

### Conditional Validation

```elixir
def changeset(struct, attrs) do
  struct
  |> cast(attrs, [:type, :config])
  |> validate_required([:type])
  |> then(fn cs ->
    case get_field(cs, :type) do
      :webhook -> validate_required(cs, [:config])
      _ -> cs
    end
  end)
end
```

### Password Hashing

```elixir
def registration_changeset(user, attrs) do
  user
  |> cast(attrs, [:email, :password])
  |> validate_required([:email, :password])
  |> validate_length(:password, min: 12)
  |> hash_password()
end

defp hash_password(changeset) do
  case get_change(changeset, :password) do
    nil -> changeset
    password -> put_change(changeset, :password_hash, Bcrypt.hash_pwd_salt(password))
  end
end
```

### Embedded Schema for JSONB

```elixir
defmodule MyApp.Accounts.UserPreferences do
  use Ecto.Schema
  import Ecto.Changeset

  @primary_key false
  embedded_schema do
    field :theme, :string, default: "light"
    field :notifications_enabled, :boolean, default: true
    field :locale, :string, default: "en"
  end

  def changeset(prefs, attrs) do
    prefs
    |> cast(attrs, [:theme, :notifications_enabled, :locale])
    |> validate_inclusion(:theme, ["light", "dark"])
  end
end

# In parent schema:
embeds_one :preferences, MyApp.Accounts.UserPreferences, on_replace: :update
```

## Query Patterns

### Composable Queries

```elixir
defmodule MyApp.Accounts.UserQuery do
  import Ecto.Query

  def base, do: from(u in MyApp.Accounts.User, as: :user)

  def by_tenant(query, tenant_id) do
    where(query, [user: u], u.tenant_id == ^tenant_id)
  end

  def by_role(query, role) do
    where(query, [user: u], u.role == ^role)
  end

  def with_team(query) do
    preload(query, [:team])
  end

  def ordered(query) do
    order_by(query, [user: u], desc: u.inserted_at)
  end
end
```

### Multi for Transactional Operations

```elixir
def create_team_with_owner(attrs, user) do
  Ecto.Multi.new()
  |> Ecto.Multi.insert(:team, Team.changeset(%Team{}, attrs))
  |> Ecto.Multi.insert(:membership, fn %{team: team} ->
    Membership.changeset(%Membership{}, %{
      team_id: team.id,
      user_id: user.id,
      role: :owner
    })
  end)
  |> Repo.transaction()
end
```

## Common Ecto Types

| Elixir/Ecto | PostgreSQL | Notes |
|-------------|-----------|-------|
| `:string` | `varchar` | General text |
| `:text` | `text` | Long text |
| `:integer` | `integer` | 32-bit |
| `:bigint` | `bigint` | 64-bit (use for external IDs) |
| `:float` | `float` | Avoid for money |
| `:decimal` | `numeric` | Use for money |
| `:boolean` | `boolean` | |
| `:map` | `jsonb` | Schemaless JSON |
| `:binary_id` | `uuid` | UUIDs |
| `{:array, :string}` | `varchar[]` | Arrays |
| `:utc_datetime_usec` | `timestamptz` | Always use for timestamps |
| `Ecto.Enum` | `varchar` | App-level enum validation |

### references/phoenix-conventions.md

# Phoenix Conventions Reference

## Project Structure

```
lib/
├── my_app/                    # Business logic (contexts)
│   ├── accounts/              # Context: Accounts
│   │   ├── user.ex            # Schema
│   │   └── user_token.ex      # Schema
│   ├── accounts.ex            # Context module (public API)
│   ├── billing/
│   │   ├── subscription.ex
│   │   └── invoice.ex
│   └── billing.ex
├── my_app_web/                # Web layer
│   ├── controllers/
│   │   ├── user_controller.ex
│   │   ├── user_json.ex       # JSON renderer (1.7+)
│   │   └── fallback_controller.ex
│   ├── plugs/
│   │   ├── api_key_auth.ex
│   │   └── set_tenant.ex
│   └── router.ex
├── my_app/application.ex
└── my_app/repo.ex
```

## Naming Conventions

| Entity | Convention | Example |
|--------|-----------|---------|
| Context module | Plural noun | `MyApp.Accounts` |
| Schema module | Singular noun under context | `MyApp.Accounts.User` |
| Controller | `<Resource>Controller` | `MyAppWeb.UserController` |
| JSON renderer | `<Resource>JSON` | `MyAppWeb.UserJSON` |
| View (pre-1.7) | `<Resource>View` | `MyAppWeb.UserView` |
| Migration | `<action>_<table>` | `create_users` |
| Table name | Plural snake_case | `users`, `team_members` |
| Field name | snake_case | `first_name`, `tenant_id` |

## Context Module Pattern

```elixir
defmodule MyApp.Accounts do
  @moduledoc """
  The Accounts context. Manages users and authentication.
  """
  import Ecto.Query
  alias MyApp.Repo
  alias MyApp.Accounts.User

  def list_users(opts \\ []) do
    User
    |> apply_filters(opts)
    |> Repo.all()
  end

  def get_user!(id), do: Repo.get!(User, id)

  def get_user(id), do: Repo.get(User, id)

  def create_user(attrs) do
    %User{}
    |> User.create_changeset(attrs)
    |> Repo.insert()
  end

  def update_user(%User{} = user, attrs) do
    user
    |> User.update_changeset(attrs)
    |> Repo.update()
  end

  def delete_user(%User{} = user), do: Repo.delete(user)

  defp apply_filters(query, []), do: query
  defp apply_filters(query, [{:tenant_id, id} | rest]) do
    query |> where(tenant_id: ^id) |> apply_filters(rest)
  end
  defp apply_filters(query, [_ | rest]), do: apply_filters(query, rest)
end
```

## Controller Pattern

```elixir
defmodule MyAppWeb.UserController do
  use MyAppWeb, :controller
  alias MyApp.Accounts
  action_fallback MyAppWeb.FallbackController

  def index(conn, _params) do
    users = Accounts.list_users(tenant_id: conn.assigns.tenant_id)
    render(conn, :index, users: users)
  end

  def show(conn, %{"id" => id}) do
    user = Accounts.get_user!(id)
    render(conn, :show, user: user)
  end

  def create(conn, %{"user" => params}) do
    with {:ok, user} <- Accounts.create_user(params) do
      conn |> put_status(:created) |> render(:show, user: user)
    end
  end

  def update(conn, %{"id" => id, "user" => params}) do
    user = Accounts.get_user!(id)
    with {:ok, user} <- Accounts.update_user(user, params) do
      render(conn, :show, user: user)
    end
  end

  def delete(conn, %{"id" => id}) do
    user = Accounts.get_user!(id)
    with {:ok, _} <- Accounts.delete_user(user) do
      send_resp(conn, :no_content, "")
    end
  end
end
```

## FallbackController

```elixir
defmodule MyAppWeb.FallbackController do
  use MyAppWeb, :controller

  def call(conn, {:error, %Ecto.Changeset{} = changeset}) do
    conn
    |> put_status(:unprocessable_entity)
    |> put_view(json: MyAppWeb.ChangesetJSON)
    |> render(:error, changeset: changeset)
  end

  def call(conn, {:error, :not_found}) do
    conn
    |> put_status(:not_found)
    |> put_view(json: MyAppWeb.ErrorJSON)
    |> render(:"404")
  end

  def call(conn, {:error, :unauthorized}) do
    conn
    |> put_status(:unauthorized)
    |> put_view(json: MyAppWeb.ErrorJSON)
    |> render(:"401")
  end
end
```

## ChangesetJSON

```elixir
defmodule MyAppWeb.ChangesetJSON do
  def error(%{changeset: changeset}) do
    %{errors: Ecto.Changeset.traverse_errors(changeset, &translate_error/1)}
  end

  defp translate_error({msg, opts}) do
    Regex.replace(~r"%{(\w+)}", msg, fn _, key ->
      opts |> Keyword.get(String.to_existing_atom(key), key) |> to_string()
    end)
  end
end
```

## Router Patterns

```elixir
defmodule MyAppWeb.Router do
  use MyAppWeb, :router

  pipeline :api do
    plug :accepts, ["json"]
  end

  pipeline :authenticated do
    plug MyAppWeb.Plugs.BearerAuth
  end

  pipeline :tenant_scoped do
    plug MyAppWeb.Plugs.SetTenant
  end

  # Public endpoints
  scope "/api/v1", MyAppWeb do
    pipe_through :api
    post "/auth/token", AuthController, :create
  end

  # Authenticated + tenant-scoped
  scope "/api/v1", MyAppWeb do
    pipe_through [:api, :authenticated, :tenant_scoped]
    resources "/users", UserController, except: [:new, :edit]
  end
end
```

## Pagination Pattern

```elixir
def list_resources(opts) do
  page = Keyword.get(opts, :page, 1)
  per_page = Keyword.get(opts, :per_page, 20) |> min(100)

  Resource
  |> apply_filters(opts)
  |> order_by([r], desc: r.inserted_at)
  |> offset(^((page - 1) * per_page))
  |> limit(^per_page)
  |> Repo.all()
end
```

### references/test-patterns.md

# Test Patterns Reference

## ConnCase Setup

```elixir
defmodule MyAppWeb.ConnCase do
  use ExUnit.CaseTemplate

  using do
    quote do
      @endpoint MyAppWeb.Endpoint
      use MyAppWeb, :verified_routes
      import Plug.Conn
      import Phoenix.ConnTest
      import MyApp.Factory
    end
  end

  setup tags do
    MyApp.DataCase.setup_sandbox(tags)
    {:ok, conn: Phoenix.ConnTest.build_conn()}
  end
end
```

## DataCase Setup

```elixir
defmodule MyApp.DataCase do
  use ExUnit.CaseTemplate

  using do
    quote do
      alias MyApp.Repo
      import Ecto
      import Ecto.Changeset
      import Ecto.Query
      import MyApp.Factory
    end
  end

  setup tags do
    setup_sandbox(tags)
    :ok
  end

  def setup_sandbox(tags) do
    pid = Ecto.Adapters.SQL.Sandbox.start_owner!(MyApp.Repo, shared: !tags[:async])
    on_exit(fn -> Ecto.Adapters.SQL.Sandbox.stop_owner(pid) end)
  end
end
```

## Factory Module (hand-rolled)

```elixir
defmodule MyApp.Factory do
  alias MyApp.Repo

  def build(:user) do
    %MyApp.Accounts.User{
      id: Ecto.UUID.generate(),
      email: "user-#{System.unique_integer([:positive])}@example.com",
      name: "Test User",
      role: :member,
      tenant_id: Ecto.UUID.generate()
    }
  end

  def build(:team) do
    %MyApp.Teams.Team{
      id: Ecto.UUID.generate(),
      name: "Team #{System.unique_integer([:positive])}",
      tenant_id: Ecto.UUID.generate()
    }
  end

  def build(factory, attrs) do
    factory |> build() |> struct!(attrs)
  end

  def insert(factory, attrs \\ []) do
    factory |> build(attrs) |> Repo.insert!()
  end

  def params_for(factory, attrs \\ []) do
    factory
    |> build(attrs)
    |> Map.from_struct()
    |> Map.drop([:__meta__, :id, :inserted_at, :updated_at])
  end
end
```

## Context Test Template

```elixir
defmodule MyApp.AccountsTest do
  use MyApp.DataCase, async: true

  alias MyApp.Accounts

  describe "create_user/1" do
    test "creates with valid attrs" do
      attrs = params_for(:user)
      assert {:ok, user} = Accounts.create_user(attrs)
      assert user.email == attrs.email
    end

    test "fails with missing required fields" do
      assert {:error, changeset} = Accounts.create_user(%{})
      assert %{email: ["can't be blank"]} = errors_on(changeset)
    end

    test "fails with duplicate email in same tenant" do
      user = insert(:user)
      attrs = params_for(:user, email: user.email, tenant_id: user.tenant_id)
      assert {:error, changeset} = Accounts.create_user(attrs)
      assert %{email: [_]} = errors_on(changeset)
    end
  end
end
```

## Controller Test Template

```elixir
defmodule MyAppWeb.UserControllerTest do
  use MyAppWeb.ConnCase, async: true

  setup %{conn: conn} do
    user = insert(:user)
    conn =
      conn
      |> put_req_header("accept", "application/json")
      |> put_req_header("authorization", "Bearer #{token_for(user)}")
      |> put_req_header("x-tenant-id", user.tenant_id)

    {:ok, conn: conn, user: user}
  end

  describe "GET /api/v1/users" do
    test "returns list", %{conn: conn} do
      conn = get(conn, ~p"/api/v1/users")
      assert %{"data" => [_ | _]} = json_response(conn, 200)
    end
  end

  describe "POST /api/v1/users" do
    test "201 with valid data", %{conn: conn, user: user} do
      params = params_for(:user, tenant_id: user.tenant_id)
      conn = post(conn, ~p"/api/v1/users", user: params)
      assert %{"data" => %{"id" => _}} = json_response(conn, 201)
    end

    test "422 with invalid data", %{conn: conn} do
      conn = post(conn, ~p"/api/v1/users", user: %{})
      assert %{"errors" => _} = json_response(conn, 422)
    end
  end

  describe "GET /api/v1/users/:id" do
    test "200 returns user", %{conn: conn, user: user} do
      conn = get(conn, ~p"/api/v1/users/#{user.id}")
      assert %{"data" => %{"id" => _}} = json_response(conn, 200)
    end
  end

  describe "PUT /api/v1/users/:id" do
    test "200 updates user", %{conn: conn, user: user} do
      conn = put(conn, ~p"/api/v1/users/#{user.id}", user: %{name: "Updated"})
      assert %{"data" => %{"name" => "Updated"}} = json_response(conn, 200)
    end
  end

  describe "DELETE /api/v1/users/:id" do
    test "204 deletes user", %{conn: conn, user: user} do
      conn = delete(conn, ~p"/api/v1/users/#{user.id}")
      assert response(conn, 204)
    end
  end
end
```

## Mox Setup

```elixir
# test/support/mocks.ex
Mox.defmock(MyApp.HTTPClientMock, for: MyApp.HTTPClient)

# config/test.exs
config :my_app, :http_client, MyApp.HTTPClientMock

# In test
import Mox

setup :verify_on_exit!

test "calls external service" do
  expect(MyApp.HTTPClientMock, :post, fn url, body ->
    assert url == "https://api.example.com/webhook"
    {:ok, %{status: 200}}
  end)

  assert :ok = MyApp.Webhooks.deliver(webhook)
end
```

## errors_on Helper

```elixir
# test/support/data_case.ex
def errors_on(changeset) do
  Ecto.Changeset.traverse_errors(changeset, fn {message, opts} ->
    Regex.replace(~r"%{(\w+)}", message, fn _, key ->
      opts |> Keyword.get(String.to_existing_atom(key), key) |> to_string()
    end)
  end)
end
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gchapim",
  "slug": "phoenix-api-gen",
  "displayName": "Phoenix API Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770104943689,
    "commit": "https://github.com/clawdbot/skills/commit/ea34b80a0cccc1a925c21d48003a27fedc808e56"
  },
  "history": []
}
```

