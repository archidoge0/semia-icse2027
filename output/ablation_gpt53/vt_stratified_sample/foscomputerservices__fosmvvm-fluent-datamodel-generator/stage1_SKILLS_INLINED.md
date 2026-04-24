---
name: fosmvvm-fluent-datamodel-generator
description: Generate Fluent DataModels for FOSMVVM server-side persistence. Scaffolds models, migrations, and tests for database-backed entities.
homepage: https://github.com/foscomputerservices/FOSUtilities
metadata: {"clawdbot": {"emoji": "🗄️", "os": ["darwin", "linux"]}}
---

# FOSMVVM Fluent DataModel Generator

Generate Fluent DataModels for server-side persistence following FOSMVVM architecture.

> **Dependency:** This skill uses [fosmvvm-fields-generator](../fosmvvm-fields-generator/SKILL.md) for the Fields layer (protocol, messages, YAML). Run that skill first for form-backed models.

## Scope Guard

This skill is specifically for **Fluent** persistence layer (typically in Vapor server apps).

**STOP and ask the user if:**
- The project doesn't use Fluent
- The target is iOS-only with CoreData, SwiftData, or Realm
- The user mentions a non-Fluent ORM or persistence layer
- You're unsure whether Fluent is the persistence layer

**Check for Fluent indicators:**
- `Package.swift` imports `fluent`, `fluent-postgres-driver`, `fluent-sqlite-driver`, etc.
- Existing models use `@ID`, `@Field`, `@Parent`, `@Children`, `@Siblings` property wrappers
- A `Migrations/` directory exists with Fluent migration patterns
- Imports include `FluentKit` or `Fluent`

If Fluent isn't present, inform the user: *"This skill generates Fluent DataModels for server-side persistence. Your project doesn't appear to use Fluent. How would you like to proceed?"*

---

## When to Use This Skill

- User asks to create a new model/entity/table
- User wants to add a database-backed type (Users, Ideas, Documents, etc.)
- User mentions needing CRUD operations for a new concept
- Creating the persistence layer for a new entity

## Architecture Context

In FOSMVVM, the **Model** is the center - the source of truth that reads and writes flow through.

See [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) | [OpenClaw reference]({baseDir}/references/FOSMVVMArchitecture.md) for full context.

### DataModel in the Architecture

```
                    ┌─────────────────────────────────────┐
                    │         Fluent DataModel            │
                    │    (implements Model + Fields)      │
                    │                                     │
                    │  • All fields (system + user)       │
                    │  • Relationships (@Parent, etc.)    │
                    │  • Timestamps, audit fields         │
                    │  • Persistence logic                │
                    └──────────────┬──────────────────────┘
                                   │
              ┌────────────────────┼────────────────────────┐
              │                    │                        │
              ▼                    ▼                        ▼
    ┌─────────────────┐  ┌─────────────────┐    ┌─────────────────┐
    │ ViewModelFactory│  │  CreateRequest  │    │  UpdateRequest  │
    │   (projector)   │  │   RequestBody   │    │   RequestBody   │
    │                 │  │                 │    │                 │
    │ → ViewModel     │  │ → persists to   │    │ → updates       │
    │   (projection)  │  │   DataModel     │    │   DataModel     │
    └─────────────────┘  └─────────────────┘    └─────────────────┘
```

### Fields vs DataModels

**Fields protocol** = Form input (user-editable subset)
- What users type into forms
- Validation, labels, placeholders
- NO relationships, NO system-assigned fields

**DataModel** = Complete entity (Fluent implementation)
- All fields including system-assigned (createdBy, timestamps)
- All relationships (@Parent, @Siblings, @Children)
- Fluent property wrappers, migrations, seeds

**Not all entities need Fields:**
- Session: system auth, no user form → DataModel-only
- Audit records: system-generated → DataModel-only
- Junction tables: pure storage → DataModel-only

---

## File Structure

Each form-backed model requires files across multiple targets:

```
── fosmvvm-fields-generator ──────────────────────────────────
{ViewModelsTarget}/                  (shared protocol layer)
  FieldModels/
    {Model}Fields.swift              ← Protocol + Enum + Validation
    {Model}FieldsMessages.swift      ← Localization message struct

{ResourcesPath}/                     (localization resources)
  FieldModels/
    {Model}FieldsMessages.yml        ← YAML localization strings

── fosmvvm-fluent-datamodel-generator (this skill) ───────────
{WebServerTarget}/                   (server implementation)
  DataModels/
    {Model}.swift                    ← Fluent model (implements protocol)
  Migrations/
    {Model}+Schema.swift             ← Table creation migration
    {Model}+Seed.swift               ← Seed data migration

Tests/
  {ViewModelsTarget}Tests/
    FieldModels/
      {Model}FieldsTests.swift       ← Unit tests

database.swift                       ← Register migrations
```

---

## How to Use This Skill

**Invocation:**
/fosmvvm-fluent-datamodel-generator

**Prerequisites:**
- Model structure understood from conversation context
- Fields protocol exists (if form-backed model) via fosmvvm-fields-generator
- Relationships and system-assigned fields identified
- Fluent confirmed as the persistence layer

**Workflow integration:**
This skill is used for server-side persistence with Fluent. For form-backed models, run fosmvvm-fields-generator first to create the Fields protocol. The skill references conversation context automatically—no file paths or Q&A needed.

## Pattern Implementation

This skill references conversation context to determine DataModel structure:

### Model Type Detection

From conversation context, the skill identifies:
- **Entity purpose** (user data, system records, audit logs, junction table)
- **User input involvement** (form-backed vs system-generated)
- **Fields protocol requirement** (if user edits this data)

### Relationship Analysis

From requirements already in context:
- **One-to-many relationships** (@Parent in DataModel, not in Fields)
- **Many-to-many relationships** (Junction table + @Siblings, NOT UUID arrays)
- **Relationship naming** (self-documenting names, not vague references)

### Field Classification

Based on data source:
- **User-editable fields** (from Fields protocol)
- **System-assigned fields** (createdBy, timestamps, status - DataModel only)
- **Computed relationships** (@Parent, @Children, @Siblings)

### File Generation Order

**If form-backed model (Fields protocol exists):**
1. Fields layer already created via fosmvvm-fields-generator
2. DataModel implementation referencing Fields
3. Schema migration
4. Seed data migration
5. Tests
6. Migration registration

**If system-only model (no Fields):**
1. DataModel struct
2. Schema migration
3. Seed data migration (if needed)
4. Tests
5. Migration registration

### Design Validation

Before generating, the skill validates:
1. **Form requirement** - System-generated entities skip Fields
2. **Relationship patterns** - Junction tables for many-to-many, @Parent for foreign keys
3. **Naming clarity** - Relationships have self-documenting names
4. **Field separation** - User fields in protocol, system fields in DataModel only

### Context Sources

Skill references information from:
- **Prior conversation**: Model requirements, relationships discussed
- **Fields protocol**: If Claude has read Fields protocol into context or just created it
- **Database schema**: From codebase analysis of existing models
- **Migration patterns**: From existing migrations in project

---

## File Templates

See [reference.md](reference.md) for complete file templates with all patterns.

---

## Key Patterns

### Fluent DataModel

```swift
import FluentKit
import FOSFoundation
import FOSMVVM
import FOSMVVMVapor
import Foundation

final class {Model}: DataModel, {Model}Fields, Hashable, @unchecked Sendable {
    static let schema = "{models}"  // snake_case plural

    @ID(key: .id) var id: ModelIdType?

    // Fields from protocol
    @Field(key: "field_name") var fieldName: FieldType

    // Validation messages
    let {model}ValidationMessages: {Model}FieldsMessages

    // Timestamps
    @Timestamp(key: "created_at", on: .create) var createdAt: Date?
    @Timestamp(key: "updated_at", on: .update) var updatedAt: Date?

    // CRITICAL: Initialize validationMessages FIRST
    init() {
        self.{model}ValidationMessages = .init()
    }

    init(id: ModelIdType? = nil, fieldName: FieldType) {
        self.{model}ValidationMessages = .init()  // FIRST!
        self.id = id
        self.fieldName = fieldName
    }
}
```

### Relationships (Associated Types Pattern)

**PRINCIPLE: Existential types (`any Protocol`) are a code smell.** Always ask "Is there any other way?" before using them.

For required relationships, use **associated types** in the protocol:

```swift
public protocol IdeaFields: ValidatableModel, Codable, Sendable {
    associatedtype User: UserFields

    var createdBy: User { get set }
}
```

In the Fluent model, `@Parent` directly satisfies the protocol:

```swift
final class Idea: DataModel, IdeaFields, Hashable, @unchecked Sendable {
    @Parent(key: "created_by") var createdBy: User
    // No computed property needed - @Parent satisfies the associated type directly
}
```

In schema: `.field("created_by", .uuid, .required, .references(User.schema, "id", onDelete: .cascade))`

**When to use each pattern:**
- **Associated type** (`associatedtype User: UserFields`): Required relationships
- **Optional associated type**: Not supported - use `ModelIdType?` for optional FKs
- **Plain `ModelIdType`**: Optional FKs, external system references

### Migrations

- Schema migration named: `"{Model.schema}-initial"`
- Seed migration named: `"{Model.schema}-seed"`
- Seed is environment-aware (debug, test, release)
- Seed is idempotent: `guard count() == 0`

### Raw SQL in Migrations (PostgreSQL Features)

For PostgreSQL-specific features (tsvector, LTREE, etc.), use SQLKit:

```swift
import Fluent
import SQLKit  // Required for raw SQL

// In prepare():
guard let sql = database as? any SQLDatabase else { return }

let schema = Model.schema
try await sql.raw(SQLQueryString("ALTER TABLE \(unsafeRaw: schema) ADD COLUMN search_vector tsvector")).run()
```

Key points:
- Import `SQLKit` (not just `Fluent`)
- Cast database: `database as? any SQLDatabase`
- Use `SQLQueryString` with `\(unsafeRaw:)` for identifiers
- These columns are database-only (not in protocol or Fluent model)

### Tests

- Use `@Suite` annotation with descriptive name
- Conform to `LocalizableTestCase`
- Test all form fields
- Test validation with `@Test(arguments:)`
- Create private test struct implementing the Fields protocol

**Test structs with associated types:**

```swift
private struct TestIdea: IdeaFields {
    typealias User = TestUser  // Satisfy the associated type

    var id: ModelIdType?
    var createdBy: TestUser    // Concrete type, not existential
}

private struct TestUser: UserFields {
    var id: ModelIdType? = .init()
    var firstName: String = "Test"
    // ... other required fields with defaults
}
```

---

## Naming Conventions

| Concept | Convention | Example |
|---------|------------|---------|
| Model class | PascalCase singular | `User`, `Idea` |
| Table name | snake_case plural | `users`, `ideas` |
| Field keys | snake_case | `created_at`, `user_id` |
| Enum cases | camelCase | `searchLanguage`, `inProgress` |
| Enum raw values | snake_case | `"search_language"`, `"in_progress"` |
| Protocol | `{Model}Fields` | `UserFields`, `IdeaFields` |
| Messages struct | `{Model}FieldsMessages` | `UserFieldsMessages` |

## Common Field Types

| Swift Type | Fluent Type | Database |
|------------|-------------|----------|
| `String` | `.string` | `VARCHAR/TEXT` |
| `Int` | `.int` | `INTEGER` |
| `Bool` | `.bool` | `BOOLEAN` |
| `Date` | `.datetime` | `TIMESTAMPTZ` |
| `UUID` | `.uuid` | `UUID` |
| `[UUID]` | `.array(of: .uuid)` | `UUID[]` |
| Custom Enum | `.string` | `VARCHAR` (stored as raw value) |
| `JSONB` | `.json` | `JSONB` |

---

## See Also

- [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) - Full FOSMVVM architecture
- [fosmvvm-fields-generator](../fosmvvm-fields-generator/SKILL.md) - For form validation (Fields protocols)
- [fosmvvm-viewmodel-generator](../fosmvvm-viewmodel-generator/SKILL.md) - For ViewModels that project from DataModels
- [reference.md](reference.md) - Complete file templates

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2025-12-23 | Initial skill based on SystemConfig pattern |
| 1.1 | 2025-12-23 | Added relationship patterns (@Parent), initialization order, imports list |
| 1.2 | 2025-12-23 | Associated types for relationships (not existentials), raw SQL patterns, test struct patterns |
| 1.3 | 2025-12-24 | Factored out Fields layer to fields-generator skill |
| 2.0 | 2025-12-26 | Renamed to fosmvvm-fluent-datamodel-generator, added Scope Guard, generalized from Kairos-specific to FOSMVVM patterns, added architecture context |
| 2.1 | 2026-01-24 | Update to context-aware approach (remove file-parsing/Q&A). Skill references conversation context instead of asking questions or accepting file paths. |

## [Additional Markdown]

### reference.md

# FOSMVVM Fluent DataModel Generator - Reference Templates

This document contains the complete file templates for generating Fluent DataModels.
Replace `{Model}` with the actual model name (e.g., `User`, `Idea`).

> **Fields Layer:** For form-backed models, first run [fosmvvm-fields-generator](../fosmvvm-fields-generator/SKILL.md) to generate the Fields protocol, Messages struct, and YAML localization.

---

## File 1: {Model}.swift (Fluent Model)

**Location:** `Sources/{WebServerTarget}/DataModels/{Model}.swift`

```swift
import FluentKit
import FOSFoundation
import FOSMVVM
import FOSMVVMVapor
import Foundation
import {ViewModelsTarget}

final class {Model}: DataModel, {Model}Fields, Hashable, @unchecked Sendable {
    static let schema = "{models}"  // snake_case plural

    // MARK: Public Properties

    @ID(key: .id) var id: ModelIdType?

    // MARK: {Model}Fields Protocol

    // Add fields matching the protocol:
    // @Field(key: "field_name") var fieldName: FieldType

    let {model}ValidationMessages: {Model}FieldsMessages

    // MARK: Timestamps

    @Timestamp(key: "created_at", on: .create) var createdAt: Date?
    @Timestamp(key: "updated_at", on: .update) var updatedAt: Date?

    init() {
        self.{model}ValidationMessages = .init()
    }

    init(id: ModelIdType? = nil, /* add field parameters */) {
        self.{model}ValidationMessages = .init()
        self.id = id
        // Assign fields
    }
}
```

---

## File 2: {Model}+Schema.swift

**Location:** `Sources/{WebServerTarget}/Migrations/{Model}+Schema.swift`

```swift
import Fluent

extension {Model} {
    struct Initial: AsyncMigration {
        let name = "\({Model}.schema)-initial"

        func prepare(on database: any Database) async throws {
            try await database.schema({Model}.schema)

                // MARK: Properties

                .id()
                // Add fields:
                // .field("field_name", .string, .required)
                // .field("optional_field", .string)
                // .field("foreign_key", .uuid, .references("other_table", "id"))

                // MARK: Timestamps

                .field("created_at", .datetime)
                .field("updated_at", .datetime)

                // MARK: Constraints

                // Add constraints:
                // .unique(on: "field_name")

                .create()
        }

        func revert(on database: any Database) async throws {
            try await database.schema({Model}.schema).delete()
        }
    }
}
```

---

## File 3: {Model}+Seed.swift

**Location:** `Sources/{WebServerTarget}/Migrations/{Model}+Seed.swift`

```swift
import Fluent
import Vapor

extension {Model} {
    struct Seed: AsyncMigration {
        let name = "\({Model}.schema)-seed"

        func prepare(on database: any Database) async throws {
            guard try await {Model}.query(on: database).count() == 0 else { return }

            let items: [{Model}]
            switch Vapor.Environment.deployment {
            case .debug:
                items = try {Model}.defaultDebugItems
            case .test:
                items = try {Model}.defaultTestItems
            default:
                fatalError("Unknown Deployment: \(Vapor.Environment.deployment)")
            }

            for item in items {
                try await item.save(on: database)
            }
        }

        func revert(on database: any Database) async throws {}
    }
}

private extension {Model} {
    static var defaultDebugItems: [{Model}] {
        get throws { [
            // Add debug seed data:
            // .init(fieldName: "value")
        ] }
    }

    static var defaultTestItems: [{Model}] {
        get throws { [
            // Add test seed data:
            // .init(fieldName: "test_value")
        ] }
    }
}
```

---

## File 4: {Model}FieldsTests.swift

**Location:** `Tests/{ViewModelsTarget}Tests/FieldModels/{Model}FieldsTests.swift`

```swift
import FOSFoundation
import FOSMVVM
import FOSTesting
import Foundation
import Testing
import {ViewModelsTarget}

@Suite("{Model} Fields")
struct {Model}FieldsTests: LocalizableTestCase {
    @Test func {model}FormFields() throws {
        // Test all form fields:
        // try expectFullFormFieldTests({Model}.fieldNameField)
    }

    // Add validation tests with arguments:
    // @Test(arguments: [
    //     Test{Model}(fieldName: ""),
    //     Test{Model}(fieldName: String.random(length: {Model}.fieldNameRange.lowerBound - 1)),
    //     Test{Model}(fieldName: String.random(length: {Model}.fieldNameRange.upperBound + 1))
    // ]) fileprivate func `{Model} FieldName Validation`(
    //     item: Test{Model}
    // ) throws {
    //     for locale in locales {
    //         var item = item
    //         try item.localizeMessages(encoder: encoder(locale: locale))
    //
    //         let validations = Validations()
    //         let status = try #require(item.validate(validations: validations))
    //         #expect(status.hasError)
    //         let messages = validations.validations
    //             .compactMap { $0.messages(for: {Model}.fieldNameField.fieldId) }
    //             .flatMap(\.self)
    //         #expect(messages.count == 1)
    //         guard let message = messages.first else { return }
    //
    //         #expect(message.message != .empty, "\(locale)")
    //     }
    // }

    let locStore: LocalizationStore

    init() async throws {
        self.locStore = try Self.loadLocalizationStore(
            bundle: Bundle.module,
            resourceDirectoryName: ""
        )
    }
}

private struct Test{Model}: {Model}Fields {
    var id: ModelIdType?
    // Add fields matching protocol

    private(set) var {model}ValidationMessages: {Model}FieldsMessages

    mutating func localizeMessages(encoder: JSONEncoder) throws {
        {model}ValidationMessages = try {Model}FieldsMessages().toJSON(encoder: encoder).fromJSON()
    }

    init(
        id: ModelIdType? = .init()
        // Add default parameters for all fields
    ) {
        self.id = id
        // Assign fields
        self.{model}ValidationMessages = .init()
    }
}
```

---

## File 5: Update database.swift

**Location:** `Sources/{WebServerTarget}/database.swift`

Add to the existing file:

```swift
// Under MARK: Migrations
app.migrations.add({Model}.Initial())

// Under MARK: Seed (inside the if !app.environment.isRelease block)
app.migrations.add({Model}.Seed(), to: dbId)
```

---

## Relationship Patterns

### Pattern 0: Many-to-Many (Junction Tables)

Use junction tables, NEVER UUID arrays.

**Anti-pattern (don't do this):**
```swift
// BAD - loses referential integrity, bypasses type safety
@Field(key: "source_nodes") var sourceNodes: [ModelIdType]
```

**Correct pattern:**

1. Create junction table (DataModel-only, no Fields needed):
```swift
import FluentKit
import Foundation

final class {Parent}{Relationship}: Model, @unchecked Sendable {
    static let schema = "{parent}_{relationships}"  // snake_case plural

    @ID(key: .id) var id: UUID?
    @Parent(key: "{parent}_id") var {parent}: {Parent}
    @Parent(key: "{related}_id") var {related}: {Related}
    @Timestamp(key: "created_at", on: .create) var createdAt: Date?

    init() {}

    init({parent}ID: {Parent}.IDValue, {related}ID: {Related}.IDValue) {
        self.${parent}.id = {parent}ID
        self.${related}.id = {related}ID
    }
}
```

2. Wire `@Siblings` in parent model:
```swift
final class {Parent}: DataModel, {Parent}Fields, ... {
    @Siblings(through: {Parent}{Relationship}.self,
              from: \.${parent},
              to: \.${related}) var {relationships}: [{Related}]
}
```

3. Create migration for junction table:
```swift
extension {Parent}{Relationship} {
    struct Initial: AsyncMigration {
        let name = "\({Parent}{Relationship}.schema)-initial"

        func prepare(on database: any Database) async throws {
            try await database.schema({Parent}{Relationship}.schema)
                .id()
                .field("{parent}_id", .uuid, .required,
                       .references({Parent}.schema, "id", onDelete: .cascade))
                .field("{related}_id", .uuid, .required,
                       .references({Related}.schema, "id", onDelete: .cascade))
                .field("created_at", .datetime)
                .unique(on: "{parent}_id", "{related}_id")
                .create()
        }

        func revert(on database: any Database) async throws {
            try await database.schema({Parent}{Relationship}.schema).delete()
        }
    }
}
```

**Naming convention:**
- Junction table: `{Parent}{Relationship}` (e.g., `DocumentOriginatingConversation`)
- Relationship property: descriptive verb (e.g., `originatingConversations`)
- Avoid generic names like `sourceNodes` - be specific about the relationship meaning

### Pattern 1: Associated Type (Preferred for Required Relationships)

**PRINCIPLE: Existential types (`any Protocol`) are a code smell.** Use associated types for required relationships.

**In the protocol** (`{Model}Fields.swift`):
```swift
public protocol {Model}Fields: ValidatableModel, Codable, Sendable {
    associatedtype {Related}: {Related}Fields

    var id: ModelIdType? { get set }
    var {related}: {Related} { get set }  // Associated type, not existential
}
```

**In the Fluent model** (`{Model}.swift`):
```swift
final class {Model}: DataModel, {Model}Fields, Hashable, @unchecked Sendable {
    static let schema = "{models}"

    @ID(key: .id) var id: ModelIdType?
    @Parent(key: "{related}_id") var {related}: {Related}  // Directly satisfies protocol!

    // CRITICAL: Initialize validationMessages FIRST
    init(id: ModelIdType? = nil, {related}ID: {Related}.IDValue) {
        self.{model}ValidationMessages = .init()  // FIRST!
        self.id = id
        self.${related}.id = {related}ID
    }
}
```

**In the schema** (`{Model}+Schema.swift`):
```swift
.field("{related}_id", .uuid, .required, .references({Related}.schema, "id", onDelete: .cascade))
```

**In tests** (`{Model}FieldsTests.swift`):
```swift
private struct Test{Model}: {Model}Fields {
    typealias {Related} = Test{Related}  // Satisfy the associated type

    var id: ModelIdType?
    var {related}: Test{Related}  // Concrete type
}

private struct Test{Related}: {Related}Fields {
    var id: ModelIdType? = .init()
    // ... all required fields with defaults
}
```

### Pattern 2: Plain ID (For Optional FKs or External References)

Use when the relationship is optional or references an external system:

**In the protocol:**
```swift
var {related}Id: ModelIdType { get set }           // Required FK as ID
var externalSystemId: ModelIdType? { get set }     // Optional/external FK
```

**In the Fluent model:**
```swift
@Parent(key: "{related}_id") var {related}: {Related}

// Computed property to satisfy protocol
var {related}Id: ModelIdType {
    get { ${related}.id }
    set { ${related}.id = newValue }
}

// Optional external reference - plain field, not @Parent
@OptionalField(key: "external_system_id") var externalSystemId: ModelIdType?
```

---

## Raw SQL in Migrations (PostgreSQL Features)

For PostgreSQL-specific features not supported by Fluent's schema builder:

```swift
// {Model}+Schema.swift

import Fluent
import SQLKit  // Required for raw SQL

extension {Model} {
    struct Initial: AsyncMigration {
        let name = "\({Model}.schema)-initial"

        func prepare(on database: any Database) async throws {
            // Standard Fluent schema builder
            try await database.schema({Model}.schema)
                .id()
                .field("content", .string, .required)
                .field("created_at", .datetime)
                .field("updated_at", .datetime)
                .create()

            // PostgreSQL-specific features via raw SQL
            guard let sql = database as? any SQLDatabase else { return }

            let schema = {Model}.schema

            // Full-text search with tsvector (GENERATED column)
            try await sql.raw(SQLQueryString("""
                ALTER TABLE \(unsafeRaw: schema) ADD COLUMN search_vector tsvector
                GENERATED ALWAYS AS (to_tsvector('english', content)) STORED
                """)).run()

            // GIN index for full-text search
            try await sql.raw(SQLQueryString("""
                CREATE INDEX \(unsafeRaw: schema)_search_idx
                ON \(unsafeRaw: schema) USING GIN (search_vector)
                """)).run()

            // LTREE column for hierarchical data
            // try await sql.raw(SQLQueryString("""
            //     ALTER TABLE \(unsafeRaw: schema) ADD COLUMN path ltree
            //     """)).run()
        }

        func revert(on database: any Database) async throws {
            try await database.schema({Model}.schema).delete()
        }
    }
}
```

**Key points:**
- Import `SQLKit` (not just `Fluent`)
- Cast database: `database as? any SQLDatabase`
- Use `SQLQueryString` with `\(unsafeRaw:)` for table/column names
- These columns exist only in the database - not in the protocol or Fluent model
- The Fluent model can still query/filter on them using raw queries


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "foscomputerservices",
  "slug": "fosmvvm-fluent-datamodel-generator",
  "displayName": "FOSMVVM Fluent DataModel Generator",
  "latest": {
    "version": "2.0.6",
    "publishedAt": 1771098271697,
    "commit": "https://github.com/openclaw/skills/commit/f5f4182a752290e452e3487586900370c4799bc0"
  },
  "history": []
}
```

