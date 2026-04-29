---
name: fosmvvm-leaf-view-generator
description: Generate Leaf templates for FOSMVVM WebApps. Create full-page views and HTML-over-the-wire fragments that render ViewModels.
homepage: https://github.com/foscomputerservices/FOSUtilities
metadata: {"clawdbot": {"emoji": "🍃", "os": ["darwin", "linux"]}}
---

# FOSMVVM Leaf View Generator

Generate Leaf templates that render ViewModels for web clients.

> **Architecture context:** See [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) | [OpenClaw reference]({baseDir}/references/FOSMVVMArchitecture.md)

---

## The View Layer for WebApps

In FOSMVVM, Leaf templates are the **View** in M-V-VM for web clients:

```
Model → ViewModel → Leaf Template → HTML
              ↑           ↑
        (localized)  (renders it)
```

**Key principle:** The ViewModel is already localized when it reaches the template. The template just renders what it receives.

---

## Core Principle: View-ViewModel Alignment

**The Leaf filename should match the ViewModel it renders.**

```
Sources/
  {ViewModelsTarget}/
    ViewModels/
      {Feature}ViewModel.swift        ←──┐
      {Entity}CardViewModel.swift     ←──┼── Same names
                                          │
  {WebAppTarget}/                         │
    Resources/Views/                      │
      {Feature}/                          │
        {Feature}View.leaf            ────┤  (renders {Feature}ViewModel)
        {Entity}CardView.leaf         ────┘  (renders {Entity}CardViewModel)
```

This alignment provides:
- **Discoverability** - Find the template for any ViewModel instantly
- **Consistency** - Same naming discipline as SwiftUI
- **Maintainability** - Changes to ViewModel are reflected in template location

---

## Two Template Types

### Full-Page Templates

Render a complete page with layout, navigation, CSS/JS includes.

```
{Feature}View.leaf
├── Extends base layout
├── Includes <html>, <head>, <body>
├── Renders {Feature}ViewModel
└── May embed fragment templates for components
```

**Use for:** Initial page loads, navigation destinations.

### Fragment Templates

Render a single component - no layout, no page structure.

```
{Entity}CardView.leaf
├── NO layout extension
├── Single root element
├── Renders {Entity}CardViewModel
├── Has data-* attributes for state
└── Returned to JS for DOM swapping
```

**Use for:** Partial updates, HTML-over-the-wire responses.

---

## The HTML-Over-The-Wire Pattern

For dynamic updates without full page reloads:

```
JS Event → WebApp Route → ServerRequest.processRequest() → Controller
                                                              ↓
                                                          ViewModel
                                                              ↓
HTML ← JS DOM swap ← WebApp returns ← Leaf renders ←────────┘
```

**The WebApp route:**
```swift
app.post("move-{entity}") { req async throws -> Response in
    let body = try req.content.decode(Move{Entity}Request.RequestBody.self)
    let serverRequest = Move{Entity}Request(requestBody: body)
    guard let response = try await serverRequest.processRequest(baseURL: app.serverBaseURL) else {
        throw Abort(.internalServerError)
    }

    // Render fragment template with ViewModel
    return try await req.view.render(
        "{Feature}/{Entity}CardView",
        ["card": response.viewModel]
    ).encodeResponse(for: req)
}
```

**JS receives HTML and swaps it into the DOM** - no JSON parsing, no client-side rendering.

---

## When to Use This Skill

- Creating a new page template (full-page)
- Creating a new card, row, or component template (fragment)
- Adding data attributes for JS event handling
- Troubleshooting Localizable types not rendering correctly
- Setting up templates for HTML-over-the-wire responses

---

## Key Patterns

### Pattern 1: Data Attributes for State

Fragments must embed all state that JS needs for future actions:

```html
<div class="{entity}-card"
     data-{entity}-id="#(card.id)"
     data-status="#(card.status)"
     data-category="#(card.category)"
     draggable="true">
```

**Rules:**
- `data-{entity}-id` for the primary identifier
- `data-{field}` for state values (kebab-case)
- Store **raw values** (enum cases), not localized display names
- JS reads these to build ServerRequest payloads

```javascript
const request = {
    {entity}Id: element.dataset.{entity}Id,
    newStatus: targetColumn.dataset.status
};
```

### Pattern 2: Localizable Types in Leaf

FOSMVVM's `LeafDataRepresentable` conformance handles Localizable types automatically.

**In templates, just use the property:**
```html
<span class="date">#(card.createdAt)</span>
<!-- Renders: "Dec 27, 2025" (localized) -->
```

**If Localizable types render incorrectly** (showing `[ds: "2", ls: "...", v: "..."]`):
1. Ensure FOSMVVMVapor is imported
2. Check `Localizable+Leaf.swift` exists with conformances
3. Clean build: `swift package clean && swift build`

### Pattern 3: Display Values vs Identifiers

ViewModels should provide both raw values (for data attributes) and localized strings (for display). For enum localization, see the [Enum Localization Pattern](../fosmvvm-viewmodel-generator/SKILL.md#enum-localization-pattern).

```swift
@ViewModel
public struct {Entity}CardViewModel {
    public let id: ModelIdType              // For data-{entity}-id
    public let status: {Entity}Status       // Raw enum for data-status
    public let statusDisplay: LocalizableString  // Localized (stored, not @LocalizedString)
}
```

```html
<div data-status="#(card.status)">           <!-- Raw: "queued" for JS -->
    <span class="badge">#(card.statusDisplay)</span>  <!-- Localized: "In Queue" -->
</div>
```

### Pattern 4: Fragment Structure

Fragments are minimal - just the component:

```html
<!-- {Entity}CardView.leaf -->
<div class="{entity}-card"
     data-{entity}-id="#(card.id)"
     data-status="#(card.status)">

    <div class="card-content">
        <p class="text">#(card.contentPreview)</p>
    </div>

    <div class="card-footer">
        <span class="creator">#(card.creatorName)</span>
        <span class="date">#(card.createdAt)</span>
    </div>
</div>
```

**Rules:**
1. NO `#extend("base")` - fragments don't use layouts
2. **Single root element** - makes DOM swapping clean
3. All required state in data-* attributes
4. Localized values from ViewModel properties

### Pattern 5: Full-Page Structure

Full pages extend a base layout:

```html
<!-- {Feature}View.leaf -->
#extend("base"):
#export("content"):

<div class="{feature}-container">
    <header class="{feature}-header">
        <h1>#(viewModel.title)</h1>
    </header>

    <main class="{feature}-content">
        #for(card in viewModel.cards):
        #extend("{Feature}/{Entity}CardView")
        #endfor
    </main>
</div>

#endexport
#endextend
```

### Pattern 6: Conditional Rendering

```html
#if(card.isHighPriority):
<span class="priority-badge">#(card.priorityLabel)</span>
#endif

#if(card.assignee):
<div class="assignee">
    <span class="name">#(card.assignee.name)</span>
</div>
#else:
<div class="unassigned">#(card.unassignedLabel)</div>
#endif
```

### Pattern 7: Looping with Embedded Fragments

```html
<div class="column" data-status="#(column.status)">
    <div class="column-header">
        <h3>#(column.displayName)</h3>
        <span class="count">#(column.count)</span>
    </div>

    <div class="column-cards">
        #for(card in column.cards):
        #extend("{Feature}/{Entity}CardView")
        #endfor

        #if(column.cards.count == 0):
        <div class="empty-state">#(column.emptyMessage)</div>
        #endif
    </div>
</div>
```

---

## File Organization

```
Sources/{WebAppTarget}/Resources/Views/
├── base.leaf                          # Base layout (all pages extend this)
├── {Feature}/
│   ├── {Feature}View.leaf             # Full page → {Feature}ViewModel
│   ├── {Entity}CardView.leaf          # Fragment → {Entity}CardViewModel
│   ├── {Entity}RowView.leaf           # Fragment → {Entity}RowViewModel
│   └── {Modal}View.leaf               # Fragment → {Modal}ViewModel
└── Shared/
    ├── HeaderView.leaf                # Shared components
    └── FooterView.leaf
```

---

## Leaf Built-in Functions

Leaf provides useful functions for working with arrays:

```html
<!-- Count items -->
#if(count(cards) > 0):
<p>You have #count(cards) cards</p>
#endif

<!-- Check if array contains value -->
#if(contains(statuses, "active")):
<span class="badge">Active</span>
#endif
```

### Loop Variables

Inside `#for` loops, Leaf provides progress variables:

```html
#for(item in items):
    #if(isFirst):<span class="first">#endif
    #(item.name)
    #if(!isLast):, #endif
#endfor
```

| Variable | Description |
|----------|-------------|
| `isFirst` | True on first iteration |
| `isLast` | True on last iteration |
| `index` | Current iteration (0-based) |

### Array Index Access

Direct array subscripts (`array[0]`) are not documented in Leaf. For accessing specific elements, pre-compute in the ViewModel:

```swift
public let firstCard: CardViewModel?

public init(cards: [CardViewModel]) {
    self.cards = cards
    self.firstCard = cards.first
}
```

---

## Codable and Computed Properties

Swift's synthesized `Codable` only encodes **stored properties**. Since ViewModels are passed to Leaf via Codable encoding, computed properties won't be available.

```swift
// Computed property - NOT encoded by Codable, invisible in Leaf
public var hasCards: Bool { !cards.isEmpty }

// Stored property - encoded by Codable, available in Leaf
public let hasCards: Bool
```

If you need a derived value in a Leaf template, calculate it in `init()` and store it:

```swift
public let hasCards: Bool
public let cardCount: Int

public init(cards: [CardViewModel]) {
    self.cards = cards
    self.hasCards = !cards.isEmpty
    self.cardCount = cards.count
}
```

---

## ViewModelId Initialization - CRITICAL

**IMPORTANT:** Even though Leaf templates don't use `vmId` directly, the ViewModels being rendered must initialize `vmId` correctly for SwiftUI clients.

**❌ WRONG - Never use this:**
```swift
public var vmId: ViewModelId = .init()  // NO! Generic identity
```

**✅ MINIMUM - Use type-based identity:**
```swift
public var vmId: ViewModelId = .init(type: Self.self)
```

**✅ IDEAL - Use data-based identity when available:**
```swift
public struct TaskCardViewModel {
    public let id: ModelIdType
    public var vmId: ViewModelId

    public init(id: ModelIdType, /* other params */) {
        self.id = id
        self.vmId = .init(id: id)  // Ties view identity to data identity
        // ...
    }
}
```

**Why this matters for Leaf ViewModels:**
- ViewModels are shared between Leaf (web) and SwiftUI (native) clients
- SwiftUI uses `.id(vmId)` to determine when to recreate vs update views
- Wrong identity = SwiftUI views don't update when data changes
- Data-based identity (`.init(id:)`) is best practice

---

## Common Mistakes

### Missing Data Attributes

```html
<!-- BAD - JS can't identify this element -->
<div class="{entity}-card">

<!-- GOOD - JS reads data-{entity}-id -->
<div class="{entity}-card" data-{entity}-id="#(card.id)">
```

### Storing Display Names Instead of Identifiers

```html
<!-- BAD - localized string can't be sent to server -->
<div data-status="#(card.statusDisplayName)">

<!-- GOOD - raw enum value works for requests -->
<div data-status="#(card.status)">
```

### Using Layout in Fragments

```html
<!-- BAD - fragment should not extend layout -->
#extend("base"):
#export("content"):
<div class="card">...</div>
#endexport
#endextend

<!-- GOOD - fragment is just the component -->
<div class="card">...</div>
```

### Hardcoding Text

```html
<!-- BAD - not localizable -->
<span class="status">Queued</span>

<!-- GOOD - ViewModel provides localized value -->
<span class="status">#(card.statusDisplayName)</span>
```

### Concatenating Localized Values

```html
<!-- BAD - breaks RTL languages and locale-specific word order -->
#(conversation.messageCount) #(conversation.messagesLabel)

<!-- GOOD - ViewModel composes via @LocalizedSubs -->
#(conversation.messageCountDisplay)
```

Template-level concatenation assumes left-to-right order. Use `@LocalizedSubs` in the ViewModel so YAML can define locale-appropriate ordering:

```yaml
en:
  ConversationViewModel:
    messageCountDisplay: "%{messageCount} %{messagesLabel}"
ar:
  ConversationViewModel:
    messageCountDisplay: "%{messagesLabel} %{messageCount}"
```

### Formatting Dates in Templates

```html
<!-- BAD - hardcoded format, not locale-aware, concatenation issue -->
<span>#(content.createdPrefix) #date(content.createdAt, "MMM d, yyyy")</span>

<!-- GOOD - LocalizableDate handles locale formatting, @LocalizedSubs composes -->
<span>#(content.createdDisplay)</span>
```

Use `LocalizableDate` in the ViewModel - it formats according to user locale. If combining with a prefix, use `@LocalizedSubs`:

```swift
public let createdAt: LocalizableDate

@LocalizedSubs(\.createdPrefix, \.createdAt)
public var createdDisplay
```

### Mismatched Filenames

```
<!-- BAD - filename doesn't match ViewModel -->
ViewModel: UserProfileCardViewModel
Template:  ProfileCard.leaf

<!-- GOOD - aligned names -->
ViewModel: UserProfileCardViewModel
Template:  UserProfileCardView.leaf
```

### Incorrect ViewModelId Initialization

```swift
// ❌ BAD - Generic identity (breaks SwiftUI clients)
public var vmId: ViewModelId = .init()

// ✅ MINIMUM - Type-based identity
public var vmId: ViewModelId = .init(type: Self.self)

// ✅ IDEAL - Data-based identity (when id available)
public init(id: ModelIdType) {
    self.id = id
    self.vmId = .init(id: id)
}
```

ViewModels rendered by Leaf are often shared with SwiftUI clients. Correct `vmId` initialization is critical for SwiftUI's view identity system.

---

## Rendering Errors in Leaf Templates

When a WebApp route catches an error, the error type is **known at compile time**. You don't need generic "ErrorViewModel" patterns:

```swift
// WebApp route - you KNOW the request type, so you KNOW the error type
app.post("move-idea") { req async throws -> Response in
    let body = try req.content.decode(MoveIdeaRequest.RequestBody.self)
    let serverRequest = MoveIdeaRequest(requestBody: body)

    do {
        try await serverRequest.processRequest(mvvmEnv: req.application.mvvmEnv)
        // success path...
    } catch let error as MoveIdeaRequest.ResponseError {
        // I KNOW this is MoveIdeaRequest.ResponseError
        // I KNOW it has .code and .message
        return try await req.view.render(
            "Shared/ToastView",
            ["message": error.message.value, "type": "error"]
        ).encodeResponse(for: req)
    }
}
```

**The anti-pattern (JavaScript brain):**
```swift
// ❌ WRONG - treating errors as opaque
catch let error as ServerRequestError {
    // "How do I extract the message? The protocol doesn't guarantee it!"
    // This is wrong thinking. You catch the CONCRETE type.
}
```

Each route handles its own specific error type. There's no mystery about what properties are available.

---

## How to Use This Skill

**Invocation:**
/fosmvvm-leaf-view-generator

**Prerequisites:**
- ViewModel structure understood from conversation context
- Template type determined (full-page vs fragment)
- Data attributes needed for JS interactions identified
- HTML-over-the-wire pattern understood if using fragments

**Workflow integration:**
This skill is used when creating Leaf templates for web clients. The skill references conversation context automatically—no file paths or Q&A needed. Typically follows fosmvvm-viewmodel-generator.

## Pattern Implementation

This skill references conversation context to determine template structure:

### ViewModel Analysis

From conversation context, the skill identifies:
- **ViewModel type** (from prior discussion or server implementation)
- **Properties** (what data the template will display)
- **Localization** (which properties are Localizable types)
- **Nested ViewModels** (child components)

### Template Type Detection

From ViewModel purpose:
- **Page content** → Full-page template (extends layout)
- **List item/Card** → Fragment (no layout, single root)
- **Modal content** → Fragment
- **Inline component** → Fragment

### Property Mapping

For each ViewModel property:
- **`id: ModelIdType`** → `data-{entity}-id="#(vm.id)"` (for JS)
- **Raw enum** → `data-{field}="#(vm.field)"` (for state)
- **`LocalizableString`** → `#(vm.displayName)` (display text)
- **`LocalizableDate`** → `#(vm.createdAt)` (formatted date)
- **Nested ViewModel** → Embed fragment or access properties

### Data Attributes Planning

Based on JS interaction needs:
- **Entity identifier** (for operations)
- **State values** (enum raw values for requests)
- **Drag/drop attributes** (if interactive)
- **Category/grouping** (for filtering/sorting)

### Template Generation

**Full-page:**
1. Layout extension
2. Content export
3. Embedded fragments for components

**Fragment:**
1. Single root element
2. Data attributes for state
3. Localized text from ViewModel
4. No layout extension

### Context Sources

Skill references information from:
- **Prior conversation**: Template requirements, user flows discussed
- **ViewModel**: If Claude has read ViewModel code into context
- **Existing templates**: From codebase analysis of similar views

---

## See Also

- [Architecture Patterns](../shared/architecture-patterns.md) - Mental models (errors are data, type safety, etc.)
- [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) - Full architecture
- [fosmvvm-viewmodel-generator](../fosmvvm-viewmodel-generator/SKILL.md) - Creates the ViewModels this skill renders
- [fosmvvm-serverrequest-generator](../fosmvvm-serverrequest-generator/SKILL.md) - Creates requests that return ViewModels
- [reference.md](reference.md) - Complete template examples

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2025-12-24 | Initial Kairos-specific skill |
| 2.0 | 2025-12-27 | Generalized for FOSMVVM, added View-ViewModel alignment principle, full-page templates, architecture connection |
| 2.1 | 2026-01-08 | Added Leaf Built-in Functions section (count, contains, loop variables). Clarified Codable/computed properties. Corrected earlier false claims about #count() not working. |
| 2.2 | 2026-01-19 | Updated Pattern 3 to use stored LocalizableString for dynamic enum displays; linked to Enum Localization Pattern. Added anti-patterns for concatenating localized values and formatting dates in templates. |
| 2.3 | 2026-01-20 | Added "Rendering Errors in Leaf Templates" section - error types are known at compile time, no need for generic ErrorViewModel patterns. Prevents JavaScript-brain thinking about runtime type discovery. |
| 2.4 | 2026-01-24 | Update to context-aware approach (remove file-parsing/Q&A). Skill references conversation context instead of asking questions or accepting file paths. |

## [Additional Markdown]

### reference.md

# FOSMVVM Leaf View Generator - Reference Templates

Complete templates for generating Leaf views that render ViewModels.

> **Conceptual context:** See [SKILL.md](SKILL.md) for when and why to use this skill.
> **Architecture context:** See [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) for full FOSMVVM understanding.

---

## Placeholders

| Placeholder | Replace With | Example |
|-------------|--------------|---------|
| `{Feature}` | Feature area (PascalCase) | `Dashboard`, `UserManagement`, `KanbanBoard` |
| `{feature}` | Same, kebab-case for CSS | `dashboard`, `user-management`, `kanban-board` |
| `{Entity}` | Entity name (PascalCase) | `User`, `Idea`, `Document` |
| `{entity}` | Same, kebab-case for HTML | `user`, `idea`, `document` |
| `{WebAppTarget}` | WebApp SPM target | `WebApp`, `KairosWebApp` |
| `{ViewModelsTarget}` | Shared ViewModels target | `ViewModels` |

---

## View-ViewModel Alignment

**Critical:** Leaf filenames must match the ViewModel they render.

| ViewModel | Leaf Template |
|-----------|---------------|
| `{Feature}ViewModel` | `{Feature}View.leaf` |
| `{Entity}CardViewModel` | `{Entity}CardView.leaf` |
| `{Entity}RowViewModel` | `{Entity}RowView.leaf` |
| `{Modal}ViewModel` | `{Modal}View.leaf` |

---

## Template 1: Base Layout

**Location:** `Sources/{WebAppTarget}/Resources/Views/base.leaf`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>#import("title")</title>
    <link rel="stylesheet" href="/styles/main.css">
</head>
<body>
    <header class="site-header">
        #import("header")
    </header>

    <main class="site-content">
        #import("content")
    </main>

    <footer class="site-footer">
        #import("footer")
    </footer>

    <script src="/scripts/main.js"></script>
</body>
</html>
```

---

## Template 2: Full-Page Template

**Location:** `Sources/{WebAppTarget}/Resources/Views/{Feature}/{Feature}View.leaf`

**Renders:** `{Feature}ViewModel`

```html
#extend("base"):

#export("title"):
#(viewModel.pageTitle)
#endexport

#export("content"):
<div class="{feature}-container">
    <header class="{feature}-header">
        <h1>#(viewModel.title)</h1>
        #if(viewModel.subtitle):
        <p class="subtitle">#(viewModel.subtitle)</p>
        #endif
    </header>

    <main class="{feature}-content">
        #for(item in viewModel.items):
        #extend("{Feature}/{Entity}CardView")
        #endfor

        #if(viewModel.items.count == 0):
        <div class="empty-state">
            <p>#(viewModel.emptyMessage)</p>
        </div>
        #endif
    </main>
</div>
#endexport

#endextend
```

---

## Template 3: Card Fragment

**Location:** `Sources/{WebAppTarget}/Resources/Views/{Feature}/{Entity}CardView.leaf`

**Renders:** `{Entity}CardViewModel`

```html
<div class="{entity}-card"
     data-{entity}-id="#(card.id)"
     data-status="#(card.status)"
     data-category="#(card.category)"
     draggable="true">

    <div class="card-header">
        <span class="category-badge #(card.category)">#(card.categoryDisplayName)</span>
        #if(card.isHighPriority):
        <span class="priority-badge">#(card.priorityLabel)</span>
        #endif
    </div>

    <div class="card-content">
        <p class="card-text">#(card.contentPreview)</p>
    </div>

    <div class="card-footer">
        <div class="card-creator">
            <span class="creator-avatar">#(card.creatorInitial)</span>
            <span class="creator-name">#(card.creatorName)</span>
        </div>
        <span class="card-date">#(card.createdAt)</span>
    </div>
</div>
```

**Key points:**
- NO `#extend("base")` - this is a fragment
- Single root element (`<div class="{entity}-card">`)
- `data-{entity}-id` for JS identification
- `data-status`, `data-category` store raw enum values
- Display names (`categoryDisplayName`) for visible text
- `LocalizableDate` property (`createdAt`) renders automatically

---

## Template 4: Row Fragment

**Location:** `Sources/{WebAppTarget}/Resources/Views/{Feature}/{Entity}RowView.leaf`

**Renders:** `{Entity}RowViewModel`

```html
<tr class="{entity}-row"
    data-{entity}-id="#(row.id)"
    data-status="#(row.status)">

    <td class="name-cell">
        <span class="avatar">#(row.initial)</span>
        <span class="name">#(row.name)</span>
    </td>

    <td class="status-cell">
        <span class="status-badge #(row.status)">#(row.statusDisplayName)</span>
    </td>

    <td class="date-cell">
        #(row.createdAt)
    </td>

    <td class="actions-cell">
        <button class="edit-btn" data-action="edit">#(row.editButtonTitle)</button>
        <button class="delete-btn" data-action="delete">#(row.deleteButtonTitle)</button>
    </td>
</tr>
```

---

## Template 5: Column/Container Fragment

**Location:** `Sources/{WebAppTarget}/Resources/Views/{Feature}/{Entity}ColumnView.leaf`

**Renders:** `{Entity}ColumnViewModel`

```html
<div class="{entity}-column" data-status="#(column.status)">
    <div class="column-header">
        <span class="status-indicator #(column.status)"></span>
        <h3 class="column-title">#(column.displayName)</h3>
        <span class="column-count">#(column.count)</span>
    </div>

    <div class="column-cards">
        #for(card in column.cards):
        #extend("{Feature}/{Entity}CardView")
        #endfor

        #if(column.cards.count == 0):
        <div class="empty-column">#(column.emptyMessage)</div>
        #endif
    </div>
</div>
```

---

## Template 6: Modal Fragment

**Location:** `Sources/{WebAppTarget}/Resources/Views/{Feature}/{Action}ModalView.leaf`

**Renders:** `{Action}ModalViewModel`

```html
<div class="modal" id="{action}-modal">
    <div class="modal-backdrop" onclick="Modal.hide()"></div>
    <div class="modal-content">
        <div class="modal-header">
            <h2>#(modal.title)</h2>
            <button class="close-btn" onclick="Modal.hide()">&times;</button>
        </div>

        <form id="{action}-form" data-action="{action}">
            <div class="modal-body">
                <div class="form-group">
                    <label for="content">#(modal.contentLabel)</label>
                    <textarea id="content" name="content"
                              placeholder="#(modal.contentPlaceholder)"
                              required></textarea>
                </div>

                <div class="form-group">
                    <label for="category">#(modal.categoryLabel)</label>
                    <select id="category" name="category" required>
                        #for(option in modal.categoryOptions):
                        <option value="#(option.value)">#(option.displayName)</option>
                        #endfor
                    </select>
                </div>
            </div>

            <div class="modal-footer">
                <button type="button" class="btn-cancel" onclick="Modal.hide()">
                    #(modal.cancelButtonTitle)
                </button>
                <button type="submit" class="btn-submit">
                    #(modal.submitButtonTitle)
                </button>
            </div>
        </form>
    </div>
</div>
```

---

## WebApp Route Examples

### Rendering a Full Page

```swift
// GET /{feature}
app.get("{feature}") { req async throws -> View in
    let serverRequest = {Feature}ViewModelRequest()
    guard let response = try await serverRequest.processRequest(baseURL: app.serverBaseURL) else {
        throw Abort(.internalServerError)
    }

    return try await req.view.render(
        "{Feature}/{Feature}View",
        ["viewModel": response]
    )
}
```

### Rendering a Fragment (HTML-over-the-wire)

```swift
// POST /move-{entity}
app.post("move-{entity}") { req async throws -> Response in
    let body = try req.content.decode(Move{Entity}Request.RequestBody.self)
    let serverRequest = Move{Entity}Request(requestBody: body)
    guard let response = try await serverRequest.processRequest(baseURL: app.serverBaseURL) else {
        throw Abort(.internalServerError)
    }

    // Return HTML fragment, not full page
    return try await req.view.render(
        "{Feature}/{Entity}CardView",
        ["card": response.viewModel]
    ).encodeResponse(for: req)
}
```

---

## Localizable+Leaf Integration

FOSMVVM provides `LeafDataRepresentable` conformance for all Localizable types.

**Location:** `FOSUtilities/Sources/FOSMVVMVapor/Extensions/Localizable+Leaf.swift`

```swift
import FOSMVVM
import LeafKit

extension LocalizableString: LeafDataRepresentable {
    public var leafData: LeafData {
        .string((try? localizedString) ?? "")
    }
}

extension LocalizableDate: LeafDataRepresentable {
    public var leafData: LeafData {
        .string((try? localizedString) ?? "")
    }
}

// Also: LocalizableInt, LocalizableArray, LocalizableCompoundValue, LocalizableSubstitutions
```

**Why this matters:**
- `LocalizableString` encodes as plain string → works by default
- `LocalizableDate` encodes as keyed container → needs explicit LeafData conversion
- Without this, dates render as `[ds: "2", ls: "Dec 27, 2025", v: "..."]`

---

## Data Attribute Reference

| Purpose | Pattern | JS Access |
|---------|---------|-----------|
| Entity ID | `data-{entity}-id` | `element.dataset.{entity}Id` |
| Status | `data-status` | `element.dataset.status` |
| Category | `data-{category}` | `element.dataset.{category}` |
| Action | `data-action` | `element.dataset.action` |

**HTML (kebab-case):**
```html
<div data-user-id="#(user.id)" data-status="#(user.status)">
```

**JS (camelCase):**
```javascript
const userId = element.dataset.userId;
const status = element.dataset.status;
```

---

## Conditional Rendering Patterns

### Optional Properties

```html
#if(card.assignee):
<div class="assignee">
    <span class="name">#(card.assignee.name)</span>
</div>
#else:
<div class="unassigned">#(card.unassignedLabel)</div>
#endif
```

### Boolean Flags

```html
#if(card.isHighPriority):
<span class="priority-badge">#(card.priorityLabel)</span>
#endif
```

### Empty States

```html
#if(items.count == 0):
<div class="empty-state">
    <p>#(viewModel.emptyMessage)</p>
</div>
#else:
#for(item in items):
#extend("{Feature}/{Entity}CardView")
#endfor
#endif
```

---

## Troubleshooting

### Dates Show Debug Description

**Symptom:** `[ds: "2", ls: "Dec 27, 2025", v: "1766598117.309064"]`

**Fix:**
1. Verify `Localizable+Leaf.swift` exists in FOSMVVMVapor
2. Verify `LeafKit` is a dependency
3. Run `swift package clean && swift build`

### Data Attributes Missing in JS

**Symptom:** `element.dataset.entityId` is `undefined`

**Fix:**
1. HTML uses `data-entity-id` (kebab-case)
2. JS reads as `dataset.entityId` (camelCase)
3. Verify template variable: `#(card.id)` is not empty

### Localized String Shows Key Path

**Symptom:** Shows `{Entity}CardViewModel.statusDisplayName` instead of "Active"

**Fix:**
1. YAML file exists: `{Entity}CardViewModel.yml`
2. YAML has the key: `statusDisplayName: "Active"`
3. ViewModel uses `@LocalizedString`

---

## Checklist

### Full-Page Template
- [ ] Extends base layout: `#extend("base"):`
- [ ] Exports title: `#export("title"):...#endexport`
- [ ] Exports content: `#export("content"):...#endexport`
- [ ] Filename matches ViewModel: `{Feature}View.leaf` → `{Feature}ViewModel`

### Fragment Template
- [ ] NO `#extend("base")` - just the component
- [ ] Single root element
- [ ] `data-{entity}-id` for JS identification
- [ ] Raw enum values in data attributes
- [ ] Display names from ViewModel properties
- [ ] Filename matches ViewModel: `{Entity}CardView.leaf` → `{Entity}CardViewModel`

### ViewModel Properties
- [ ] `id: ModelIdType` for data-{entity}-id
- [ ] Raw enum for data-{field} attributes
- [ ] `@LocalizedString` for display names
- [ ] `@LocalizedDate` for dates


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "foscomputerservices",
  "slug": "fosmvvm-leaf-view-generator",
  "displayName": "FOSMVVM Leaf View Generator",
  "latest": {
    "version": "2.0.6",
    "publishedAt": 1771143429767,
    "commit": "https://github.com/openclaw/skills/commit/2b28d7efe09880dd1f465dd30da26ca0bfd62071"
  },
  "history": []
}
```

