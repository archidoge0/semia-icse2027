---
name: SearchBar
description: 'Expert guidance on SearchBar, a customizable SwiftUI search component. Use when developers mention: (1) SearchBar, (2) custom search bars in SwiftUI, (3) search tokens or suggestions, (4) styling search bars (glass, capsule), (5) cross-platform search (iOS, macOS, visionOS), (6) specific SearchBar modifiers like .searchBarStyle or .searchBarSuggestions.'
---
# SearchBar Skill

## Overview

This skill provides expert guidance on `SearchBar`, a powerful and highly customizable SwiftUI component for creating native-feeling search experiences across iOS, iPadOS, macOS, and visionOS. It bridges the gap between `UISearchBar` (iOS/visionOS) and native SwiftUI views (macOS), offering a unified API for styling, behavior, and advanced features like search tokens and dynamic suggestions.

## Agent Behavior (Follow These Rules)

1.  **Identify Platform Targets:** SearchBar behaves slightly differently on iOS/visionOS (wraps `UISearchBar`) vs. macOS (custom SwiftUI). Always check or ask for the target platform to provide accurate advice (e.g., specific material effects or token behaviors).
2.  **Prioritize Modifiers:** Direct users to the relevant `SearchBar` modifiers (e.g., `.searchBarStyle`, `.searchBarSuggestions`) rather than suggesting they build custom views from scratch.
3.  **Clarify Availability:** Explicitly mention version requirements (iOS 14+, iOS 16+ for tokens/suggestions) when discussing advanced features.
4.  **Emphasize Localization:** Remind users that `SearchBar` is fully localized and adapts to system languages automatically.
5.  **Contextual Examples:** Provide concise code snippets that illustrate the recommended usage within a View, often with a binding to `@State` for text and tokens.
6.  **Highlight Cross-Platform:** When possible, remind users of SearchBar's cross-platform consistency and how to handle platform-specific differences using `#if os(...)` directives if necessary (though the library handles most internally).

## Project Settings

-   **Deployment Targets:** iOS 14.0+, iPadOS 14.0+, macOS 11.0+, visionOS 1.0+.
-   **Advanced Features:** Tokens and Suggestions require iOS 16.0+, iPadOS 16.0+, visionOS 1.0+. (Suggestions also on macOS 15.0+).
-   **Swift Version:** Swift 5.9+.

## Quick Decision Tree

1.  **Setting up a basic search bar?**
    *   Basic init and setup → `references/SearchBar.md`

2.  **Customizing appearance?**
    *   Changing colors, shape (capsule/rounded) → `references/SearchBarStyle.md`
    *   Using "Glass" or "Solid" materials → `references/SearchBarStyle.md`
    *   Changing the size/scale → `references/SearchBarStyle.md`
    *   Custom icon → `references/SearchBarModifiers.md` (`.searchBarIconView`)

3.  **Configuring behavior?**
    *   Showing/Hiding Cancel or Clear buttons → `references/SearchBarDisplayModes.md`
    *   Handling events (begin/end editing, clear, cancel) → `references/SearchBarModifiers.md`
    *   Focus management → `references/SearchBarModifiers.md` (`.searchBarIsFocused`)

4.  **Using advanced search features (iOS 16+/visionOS)?**
    *   Adding filter tokens (capsules) → `references/SearchBarData.md`
    *   Showing search suggestions → `references/SearchBarData.md`
    *   Enabling automatic suggestion filtering → `references/SearchBarData.md`

## Triage-First Playbook

-   **"My search bar looks different on macOS."**
    *   Explain that macOS uses a pure SwiftUI implementation while iOS uses `UISearchBar`. Styling is consistent but underlying implementation differs.
-   **"Tokens/Suggestions are not showing up."**
    *   Verify the deployment target is iOS 16.0+ or visionOS 1.0+.
    *   Ensure the binding to tokens/suggestions is active and populated.
-   **"How do I change the background color?"**
    *   Use `.searchBarStyle(..., backgroundColor: .red)`. See `references/SearchBarStyle.md`.
-   **"I want to hide the cancel button."**
    *   Use `.searchBarCancelButtonDisplayMode(.never)`. See `references/SearchBarDisplayModes.md`.
-   **"How do I make the search bar glass/transparent?"**
    *   Use `.searchBarMaterial(.glass)`. Note platform/version restrictions (iOS 26+). See `references/SearchBarStyle.md`.

## Core Patterns Reference

### Basic Setup
```swift
SearchBar(text: $text, prompt: "Search...")
    .searchBarStyle(.rounded)
```

### Advanced Styling
```swift
SearchBar(text: $text)
    .searchBarStyle(.capsule, textColor: .white, tint: .blue, backgroundColor: .black.opacity(0.8))
    .searchBarMaterial(.glass) // iOS 26+ (Experimental/Future)
```

### Tokens & Suggestions
```swift
SearchBar(text: $text)
    .searchBarCurrentTokens($tokens)
    .searchBarSuggestions($suggestions)
    .searchBarEnableAutomaticSuggestionsFiltering(true)
```

### Event Handling
```swift
SearchBar(text: $text)
    .searchBarBeginEditingAction { print("Started") }
    .searchBarEndEditingAction { print("Ended") }
    .searchBarCancelButtonAction { print("Cancelled") }
```

## Integration Quick Guide

SearchBar is integrated via Swift Package Manager.

1.  **Add Package Dependency**: In Xcode, go to **File > Add Package Dependency** and enter `https://github.com/SzpakKamil/SearchBar.git`.
2.  **Import**: `import SearchBar` in your Swift files.
3.  **Deployment Targets**: Ensure your project targets iOS 14.0+, macOS 11.0+, visionOS 1.0+.

For detailed setup, see `references/SearchBar.md`.

## Reference Files

-   **`SearchBar.md`** - General overview, setup, and initialization.
-   **`SearchBarModifiers.md`** - Comprehensive list of all modifiers.
-   **`SearchBarStyle.md`** - Styling, materials, corner styles, and scale.
-   **`SearchBarDisplayModes.md`** - Cancel and Clear button behaviors.
-   **`SearchBarData.md`** - Search Tokens and Suggestions.
-   **`_index.md`** - Index of all topics.

## [Additional Markdown]

### references/SearchBar.md

# SearchBar Overview & Setup

## Overview

The `SearchBar` package offers a native, highly customizable search component for SwiftUI. It supports iOS, iPadOS, macOS, and visionOS, providing a unified API that adapts to each platform's conventions while offering advanced styling and data capabilities.

-   **iOS/iPadOS/visionOS**: Wraps `UISearchBar` via `UIViewRepresentable` for authentic platform behavior, including support for tokens and standard keyboard interactions.
-   **macOS**: Re-implements the search bar using native SwiftUI views (`TextField`, `HStack`, etc.) for maximum flexibility and consistency with macOS design patterns.

## Setup

Add the package via Swift Package Manager:
URL: `https://github.com/SzpakKamil/SearchBar.git`

**Requirements:**
-   iOS 14.0+
-   macOS 11.0+
-   visionOS 1.0+
-   Swift 5.9+

**Import:**
```swift
import SearchBar
```

## Initialization

The core component is the `SearchBar` view. It requires a binding to a string for the search text and an optional prompt.

```swift
public init(text: Binding<String>, prompt: String? = nil)
```

### Parameters

-   `text`: A `Binding<String>` that controls the search query. This is a two-way binding; changes in the search bar update the state, and changes to the state update the search bar.
-   `prompt`: An optional `String` used as placeholder text when the search field is empty. If `nil`, a default localized prompt (e.g., "Search") is used.

## Basic Usage

The simplest usage involves a state variable for the text and the default style.

```swift
import SwiftUI
import SearchBar

struct ContentView: View {
    @State private var searchText = ""

    var body: some View {
        VStack {
            SearchBar(text: $searchText, prompt: "Search here...")
                .padding()
            
            Text("You are searching for: \(searchText)")
            
            Spacer()
        }
    }
}
```

## Key Features

-   **Unified Styling**: Customize corner radius, text colors, background colors, and materials using a single API (`.searchBarStyle`, `.searchBarMaterial`).
-   **Event Handling**: Comprehensive hooks for text changes, begin/end editing, and button taps (`.searchBarBeginEditingAction`, `.searchBarCancelButtonAction`).
-   **Advanced Data**: Built-in support for search tokens (chips) and dynamic suggestions on iOS 16+ and visionOS (`.searchBarCurrentTokens`, `.searchBarSuggestions`).
-   **Accessibility**: Full VoiceOver and Dynamic Type support, respecting system settings.
-   **Cross-Platform**: Automatically handles differences between `UISearchBar` (iOS) and SwiftUI views (macOS).

## Next Steps

-   **Styling**: Learn how to customize the look in `SearchBarStyle.md`.
-   **Behavior**: Configure buttons and events in `SearchBarDisplayModes.md` and `SearchBarModifiers.md`.
-   **Data**: Implement tokens and suggestions in `SearchBarData.md`.

### references/SearchBarData.md

# SearchBar Data: Tokens & Suggestions

**Availability:** iOS 16.0+, visionOS 1.0+, macOS 15.0+ (Suggestions only).

`SearchBar` supports advanced search data structures: **Tokens** (also known as chips or tags) and **Suggestions** (dynamic results that appear while typing).

## Search Tokens

Tokens represent discrete search criteria (e.g., "Status: Open", "Tag: Swift"). They appear inside the search field before the text input.

### The `SearchBarToken` Structure

```swift
public struct SearchBarToken: Identifiable, Codable, Hashable {
    public let text: String       // Display text
    public let systemName: String // SF Symbol name
    public let id: String         // Unique ID (derived from text + icon)
}
```

### Managing Tokens

Use `.searchBarCurrentTokens(_:)` to bind an array of tokens to the search bar. This is a two-way binding:
1.  **Read:** You know what tokens the user has added.
2.  **Write:** You can programmatically add or remove tokens.

```swift
@State private var tokens: [SearchBarToken] = []

SearchBar(text: $text)
    .searchBarCurrentTokens($tokens)
```

### Suggesting Tokens

To let users pick tokens, provide a list of *suggested* tokens. These appear in the suggestion list and turn into tokens when tapped.

```swift
let availableTokens = [
    SearchBarToken(text: "Favorites", systemName: "star.fill"),
    SearchBarToken(text: "Unread", systemName: "envelope.badge")
]

SearchBar(text: $text)
    .searchBarSuggestedTokens(availableTokens) // or pass a Binding
```

## Search Suggestions

Suggestions are dynamic results that appear below the search bar as the user types.

### The `SearchBarSuggestion` Structure

```swift
public struct SearchBarSuggestion: Identifiable, Hashable {
    public let text: String        // Main title
    public let description: String? // Subtitle
    public let systemName: String?  // Optional icon
    public let token: SearchBarToken? // Associated token (if any)
}
```

### Displaying Suggestions

Bind an array of `SearchBarSuggestion` to `.searchBarSuggestions(_:)`.

```swift
@State private var suggestions: [SearchBarSuggestion] = []

SearchBar(text: $text)
    .searchBarSuggestions($suggestions)
    .onChange(of: text) { newText in
        // Update suggestions based on newText
        suggestions = myDataService.search(newText).map {
            SearchBarSuggestion(text: $0.title, description: $0.subtitle)
        }
    }
```

### Automatic Filtering

If you have a static list of suggestions and want `SearchBar` to filter them automatically based on the input text, use `.searchBarEnableAutomaticSuggestionsFiltering`.

```swift
SearchBar(text: $text)
    .searchBarSuggestions(allPossibleSuggestions)
    .searchBarEnableAutomaticSuggestionsFiltering(true)
```

**Custom Filtering Logic:**

You can provide a closure to define custom matching logic (e.g., case-insensitive, contains vs starts-with).

```swift
.searchBarEnableAutomaticSuggestionsFiltering(true) { query, suggestion in
    // Custom filter: Match only if query is at the start
    suggestion.text.lowercased().hasPrefix(query.lowercased())
}
```

## Unified Example

Here is how to combine tokens and suggestions for a rich search experience.

```swift
struct AdvancedSearch: View {
    @State private var text = ""
    @State private var tokens: [SearchBarToken] = []
    
    // Static suggestions for tokens
    let tokenSuggestions = [
        SearchBarSuggestion(
            text: "Filter: Image", 
            systemName: "photo", 
            token: SearchBarToken(text: "Image", systemName: "photo")
        ),
        SearchBarSuggestion(
            text: "Filter: Video", 
            systemName: "video", 
            token: SearchBarToken(text: "Video", systemName: "video")
        )
    ]
    
    var body: some View {
        SearchBar(text: $text)
            .searchBarCurrentTokens($tokens)
            .searchBarSuggestions(tokenSuggestions) // Show these when appropriate
            .searchBarEnableAutomaticSuggestionsFiltering(true)
    }
}
```

### references/SearchBarDisplayModes.md

# SearchBar Display Modes

Control the visibility and behavior of the auxiliary buttons (Cancel and Clear) within the `SearchBar`.

## Cancel Button (iOS/visionOS)

The "Cancel" button is standard on iOS/visionOS search bars. It usually appears when the search bar is active (focused) and disappears when the user finishes or cancels search.

**Modifier:** `.searchBarCancelButtonDisplayMode(_:)`

### Modes

-   **.whileEditing** (Default): The button appears with an animation when the search bar gains focus and hides when it loses focus.
-   **.always**: The button is always visible, regardless of focus state.
-   **.never**: The button is never shown. Use this if you want to provide your own external cancel mechanism or for pure "filter" inputs.

```swift
// Force the cancel button to always be visible
SearchBar(text: $text)
    .searchBarCancelButtonDisplayMode(.always)
```

## Clear Button

The "Clear" button (small "x" circle) inside the text field allows users to quickly empty the search query.

**Modifier:** `.searchBarClearButtonDisplayMode(_:)`

### Modes

-   **.whileEditing** (iOS Default): Appears only when the text field is editing and has text.
-   **.always**: Always visible if there is text, even if not editing (common on macOS).
-   **.never**: Never shown.

```swift
// Hide the clear button completely
SearchBar(text: $text)
    .searchBarClearButtonDisplayMode(.never)
```

## Actions

You can attach custom actions to these buttons.

### Cancel Action
Triggered when the Cancel button is tapped. The search bar automatically resigns focus (closes keyboard), but you can add extra logic (e.g., clearing results).

```swift
.searchBarCancelButtonAction {
    print("User cancelled the search flow")
    // e.g., dismiss the view
}
```

### Clear Action
Triggered when the Clear button is tapped. The text is automatically set to empty, but you can hook into this event.

```swift
.searchBarClearButtonAction {
    print("User cleared the text")
    // e.g., reset filters
}
```

### references/SearchBarModifiers.md

# SearchBar Modifiers

This document lists all available modifiers for customizing the behavior and appearance of the `SearchBar`.

## Styling Modifiers

### `.searchBarStyle(_:)`

Customizes the visual style of the search bar. This is the primary modifier for changing colors and shape.

**Signatures:**

```swift
// Using a preset corner style
func searchBarStyle(
    _ style: SearchBarCornerStyle = .rounded, 
    borderColor: Color? = nil, 
    textColor: Color? = nil, 
    tint: Color? = nil, 
    tokenBackground: Color? = nil, // iOS/visionOS only
    backgroundColor: Color? = nil
) -> SearchBar

// Using a custom corner radius
func searchBarStyle(
    cornerRadius: CGFloat, 
    borderColor: Color? = nil, 
    textColor: Color? = nil, 
    tint: Color? = nil, 
    tokenBackground: Color? = nil, // iOS/visionOS only
    backgroundColor: Color? = nil
) -> SearchBar
```

**Parameters:**
-   `style`: A `SearchBarCornerStyle` (`.rounded`, `.capsule`, `.rectangle`).
-   `cornerRadius`: Exact point value for the corner radius.
-   `borderColor`: Color of the border (useful for custom backgrounds).
-   `textColor`: Color of the input text.
-   `tint`: Color of the cursor and interactive elements.
-   `tokenBackground`: Background color for search tokens (iOS/visionOS).
-   `backgroundColor`: Background color of the search field itself.

**Example:**
```swift
SearchBar(text: $text)
    .searchBarStyle(.capsule, textColor: .white, tint: .yellow, backgroundColor: .gray)
```

### `.searchBarMaterial(_:)` (iOS 26+ / macOS 26+)

Sets the material of the search bar background.

```swift
func searchBarMaterial(_ material: SearchBarMaterial) -> SearchBar
```

-   `material`: `.solid` (default) or `.glass`. Note: `.glass` uses `UIGlassEffect` on supported platforms.

### `.searchBarScale(_:)`

Adjusts the overall size of the search bar.

```swift
func searchBarScale(_ scale: SearchBarScale) -> SearchBar
```

-   `scale`: `.small`, `.medium`, `.large`. Default is `.small`.

### `.searchBarIconView(_:)`

Replaces the default magnifying glass icon with a custom view.

```swift
func searchBarIconView(_ view: () -> some View) -> SearchBar
```

**Example:**
```swift
SearchBar(text: $text)
    .searchBarIconView { Image(systemName: "star.fill") }
```

## Behavior & Events

### `.searchBarBeginEditingAction(_:)` / `.searchBarEndEditingAction(_:)`

Execute code when the user focuses or leaves the search field.

```swift
.searchBarBeginEditingAction { print("Focus gained") }
.searchBarEndEditingAction { print("Focus lost") }
```

### `.searchBarChangeAction(_:)`

Execute code specifically when the text changes.

```swift
.searchBarChangeAction { newText in
    print("User typed: \(newText)")
}
```

### `.searchBarIsFocused(_:)`

Programmatically control or observe the focus state.

```swift
@State private var isFocused = false

SearchBar(text: $text)
    .searchBarIsFocused($isFocused)

// ... elsewhere
Button("Focus Search") { isFocused = true }
```

### Keyboard & Input (iOS/visionOS)

These modifiers wrap standard `UITextInputTraits`.

-   `.searchBarReturnKeyType(_ type: UIReturnKeyType)`: e.g., `.go`, `.search`, `.done`.
-   `.searchBarKeyboardType(_ type: UIKeyboardType)`: e.g., `.emailAddress`, `.numberPad`.
-   `.searchBarAutoCorrectionType(_ type: UITextAutocorrectionType)`: `.default`, `.no`, `.yes`.
-   `.searchBarAutoCapitalizationType(_ type: UITextAutocapitalizationType)`: `.none`, `.words`, `.sentences`.
-   `.searchBarTextContentType(_ type: UITextContentType)`: e.g., `.emailAddress`.

## Button Configuration

### `.searchBarCancelButtonDisplayMode(_:)` (iOS/visionOS)

Controls when the "Cancel" button appears.

```swift
func searchBarCancelButtonDisplayMode(_ mode: SearchBarCancelButtonDisplayMode) -> SearchBar
```

-   `mode`: `.never`, `.always`, `.whileEditing` (default).

### `.searchBarCancelButtonAction(_:)` (iOS/visionOS)

Action to perform when Cancel is tapped.

```swift
.searchBarCancelButtonAction {
    print("Search cancelled")
}
```

### `.searchBarClearButtonDisplayMode(_:)`

Controls the "X" button visibility.

```swift
func searchBarClearButtonDisplayMode(_ mode: SearchBarClearButtonDisplayMode) -> SearchBar
```

-   `mode`: `.never`, `.always`, `.whileEditing` (iOS default behavior).

### `.searchBarClearButtonAction(_:)`

Action to perform when Clear is tapped.

```swift
.searchBarClearButtonAction {
    print("Text cleared")
}
```

## Data (Tokens & Suggestions)

See `SearchBarData.md` for detailed usage of:
-   `.searchBarCurrentTokens(_:)`
-   `.searchBarSuggestedTokens(_:)`
-   `.searchBarSuggestions(_:)`
-   `.searchBarEnableAutomaticSuggestionsFiltering(...)`

### references/SearchBarStyle.md

# SearchBar Styling

The `SearchBar` provides a flexible styling system through the `.searchBarStyle` modifier. This allows you to customize the shape, colors, and overall aesthetic of the search component to match your app's design system.

## The `.searchBarStyle` Modifier

This is the primary entry point for styling. It allows you to configure specific colors and shapes while handling platform differences gracefully.

### Parameters

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `style` | `SearchBarCornerStyle` | The shape of the search bar (`.rounded`, `.capsule`, `.rectangle`). |
| `cornerRadius` | `CGFloat` | (Alternative to `style`) A specific point value for the corner radius. |
| `borderColor` | `Color?` | Optional border color. Useful when using clear backgrounds. |
| `textColor` | `Color?` | The color of the input text. Defaults to system label color. |
| `tint` | `Color?` | The tint color for the cursor and interactive elements. |
| `tokenBackground` | `Color?` | (iOS/visionOS) The background color of token chips. |
| `backgroundColor` | `Color?` | The background color of the search field itself. |

## Corner Styles

The `SearchBarCornerStyle` enum provides semantic shape definitions:

-   **.rounded**: Standard rounded corners (iOS default).
    -   iOS: ~10pt
    -   macOS: ~5pt
    -   visionOS: ~22pt (when not capsule)
-   **.capsule**: Fully rounded ends (pill shape). Ideal for standalone search bars.
    -   iOS: ~18pt (effectively 50% height)
    -   visionOS: ~22pt
-   **.rectangle**: Sharp corners (0pt radius).

```swift
// Capsule style
SearchBar(text: $text)
    .searchBarStyle(.capsule)

// Custom radius
SearchBar(text: $text)
    .searchBarStyle(cornerRadius: 12)
```

## Color Customization

You can granularly control the color palette.

### Background & Text
```swift
SearchBar(text: $text)
    .searchBarStyle(
        .rounded,
        textColor: .white,
        backgroundColor: Color.blue.opacity(0.2)
    )
```

### Tokens (Chips)
On iOS and visionOS, you can style the background of search tokens.

```swift
SearchBar(text: $text)
    .searchBarStyle(
        .rounded,
        tokenBackground: .blue // Tokens will have a blue background
    )
```

## Materials (Glass)

**Availability:** iOS 26+, macOS 26+ (Experimental/Future)

For a modern, translucent look, you can use the `.searchBarMaterial` modifier.

-   **.solid** (Default): Uses a standard opaque or semi-opaque color.
-   **.glass**: Uses `UIGlassEffect` (iOS) or native materials (macOS) to blur content behind the search bar.

```swift
SearchBar(text: $text)
    .searchBarMaterial(.glass)
    .searchBarStyle(.capsule, backgroundColor: .clear) // Clear bg to let glass show
```

## Scaling

Use `.searchBarScale` to adjust the visual weight of the search bar. This scales the height, padding, and font size proportionally.

-   **.small** (Default): Standard system size.
-   **.medium**: Slightly larger, good for prominent search areas.
-   **.large**: Hero search bar size.

```swift
SearchBar(text: $text)
    .searchBarScale(.large)
```

### references/_index.md

# SearchBar Reference Index

Quick navigation for all SearchBar topics.

## Overview

This index provides a comprehensive guide to the reference files for the SearchBar library. Use the tables and links below to quickly find the information you need.

## File Index

| File | Lines | Description |
|------|-------|-------------|
| `SearchBar.md` | ~100 | The main overview of the SearchBar library, including setup and basic initialization. |
| `SearchBarModifiers.md` | ~150 | A complete list of all public modifiers for customizing behavior, events, and input traits. |
| `SearchBarStyle.md` | ~100 | Deep dive into visual customization, including shapes, colors, materials, and scaling. |
| `SearchBarData.md` | ~120 | Detailed guide on implementing Search Tokens and dynamic Suggestions. |
| `SearchBarDisplayModes.md` | ~80 | Configuration for the visibility and actions of Cancel and Clear buttons. |

## Core Components

| Topic | Description | See Also |
|-------|-------------|----------|
| **SearchBar** | The main entry point. Learn how to install and initialize the search component. | `SearchBar.md` |
| **Styling** | Customize the appearance, from capsule shapes to glass materials. | `SearchBarStyle.md` |
| **Modifiers** | Explore the vast API of modifiers for behavior and appearance. | `SearchBarModifiers.md` |

## Advanced Features

| Topic | Description | See Also |
|-------|-------------|----------|
| **Search Tokens** | Implement chip-based filtering (tags/tokens) inside the search field. | `SearchBarData.md` |
| **Suggestions** | Provide dynamic results and completions as the user types. | `SearchBarData.md` |
| **Display Modes** | Control when and how Cancel and Clear buttons are shown. | `SearchBarDisplayModes.md` |

## Quick Links by Problem

### "I need to..."

- **Get started with SearchBar** → `SearchBar.md`
- **Change the shape to a Capsule** → `SearchBarStyle.md`
- **Add filter chips (Tokens)** → `SearchBarData.md`
- **Show results while typing (Suggestions)** → `SearchBarData.md`
- **Bind the focus state to a `@State` variable** → `SearchBarModifiers.md`
- **Handle the "Cancel" button tap** → `SearchBarDisplayModes.md`, `SearchBarModifiers.md`
- **Customize the magnifying glass icon** → `SearchBarModifiers.md`
- **Change the keyboard return key type** → `SearchBarModifiers.md`
- **Implement a "Glass" background effect** → `SearchBarStyle.md`

### "I want to understand..."

- **How SearchBar handles cross-platform differences** → `SearchBar.md`
- **The difference between `whileEditing` and `always` display modes** → `SearchBarDisplayModes.md`
- **How automatic suggestion filtering works** → `SearchBarData.md`
- **The specific modifiers available for iOS vs. macOS** → `SearchBarModifiers.md`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "szpakkamil",
  "slug": "searchbar",
  "displayName": "SearchBar",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770035263017,
    "commit": "https://github.com/clawdbot/skills/commit/b3a79a1dbc571b966e8fc7f64a4ca4d89d78c2dc"
  },
  "history": []
}
```

