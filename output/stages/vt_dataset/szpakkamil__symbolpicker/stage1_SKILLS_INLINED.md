---
name: SymbolPicker
description: 'Expert guidance on SymbolPicker, a native SwiftUI SF Symbol picker. Use when developers mention: (1) SymbolPicker, (2) selecting SF Symbols, (3) picking symbols with colors, (4) customizing symbol picker appearance, (5) cross-platform symbol selection (iOS, macOS, visionOS), (6) specific modifiers like .symbolPickerSymbolsStyle or .symbolPickerDismiss.'
---
# SymbolPicker Skill

## Overview

This skill provides expert guidance on `SymbolPicker`, a native, customizable SwiftUI component for selecting SF Symbols on iOS, iPadOS, macOS, and visionOS. It mimics Apple’s native interface while offering extensive customization for colors, styles (filled/outlined), and behavior.

## Agent Behavior (Follow These Rules)

1.  **Identify Platform Targets:** SymbolPicker adapts to each platform (sheet on iOS, popover on iPad/Mac/visionOS). Always verify the target platform.
2.  **Prioritize Modifiers:** Direct users to the relevant `SymbolPicker` modifiers (e.g., `.symbolPickerSymbolsStyle`, `.symbolPickerDismiss`) for customization.
3.  **Handle Colors Correctly:** When discussing color selection, clarify if the user wants to use `[Double]` (RGBA), SwiftUI `Color`, or `SymbolColor`.
4.  **Emphasize Accessibility:** Highlight that SymbolPicker supports VoiceOver and Dynamic Type out of the box.
5.  **Contextual Examples:** Provide concise code snippets showing the `.symbolPicker` modifier applied to a view (usually a Button or Image), with bindings for presentation and selection.
6.  **Cross-Platform Consistency:** Remind users that the API is unified across platforms.

## Project Settings

-   **Deployment Targets:** iOS 14.0+, iPadOS 14.0+, macOS 11.0+, visionOS 1.0+.
-   **Swift Version:** Swift 5.9+.
-   **Xcode:** Xcode 15.0+.

## Quick Decision Tree

1.  **Setting up a basic symbol picker?**
    *   Basic installation and concepts → `references/SymbolPicker.md`
    *   To apply the modifier to a view → `references/SymbolPickerView.md`

2.  **Picking symbols with color?**
    *   To use different color binding types → `references/SymbolPickerView.md`
    *   To understand the `SymbolColor` model → `references/SymbolColor.md`

3.  **Customizing appearance or behavior?**
    *   Switching between filled/outlined icons → `references/SymbolPickerModifiers.md` (`.symbolPickerSymbolsStyle`)
    *   Controlling dismissal behavior → `references/SymbolPickerModifiers.md` (`.symbolPickerDismiss`)

## Triage-First Playbook

-   **"The picker isn't showing up."**
    *   Check if `.symbolPicker(isPresented: ...)` is attached to a view that is part of the hierarchy.
    *   Ensure the `isPresented` binding is being toggled true.
-   **"I want filled icons instead of outlines."**
    *   Use `.symbolPickerSymbolsStyle(.filled)`.
-   **"How do I close the picker immediately after selecting a symbol?"**
    *   Use `.symbolPickerDismiss(type: .onSymbolSelect)`.

## Core Patterns Reference

### Basic Usage
```swift
@State private var isPresented = false
@State private var icon = "star"

Button("Pick Icon") { isPresented = true }
    .symbolPicker(isPresented: $isPresented, symbolName: $icon)
```

### With Color Selection
```swift
@State private var isPresented = false
@State private var icon = "star.fill"
@State private var color: Color = .red

Button("Pick Icon & Color") { isPresented = true }
    .symbolPicker(isPresented: $isPresented, symbolName: $icon, color: $color)
    .symbolPickerSymbolsStyle(.filled)
    .symbolPickerDismiss(type: .onSymbolSelect)
```

## Integration Quick Guide

1.  **Add Package Dependency**: `https://github.com/SzpakKamil/SymbolPicker.git` (Min version 1.0.0).
2.  **Import**: `import SymbolPicker`.
3.  **Requirements**: iOS 14.0+, macOS 11.0+, visionOS 1.0+.

## Reference Files

Load these files as needed for specific topics:

-   **`SymbolPicker.md`** - General overview, setup, and core benefits.
-   **`SymbolPickerView.md`** - Detailed information on the picker view and its initializers.
-   **`SymbolPickerModifiers.md`** - Customization of style (filled/outlined) and dismissal behavior.
-   **`SymbolColor.md`** - Guide to using the `SymbolColor` enum and color bindings.
-   **`SetUp.md`** - Step-by-step installation instructions.

## [Additional Markdown]

### references/SetUp.md

# Set Up

Learn how to integrate `SymbolPicker` into your project.

## Requirements

- **iOS**: 14.0+
- **iPadOS**: 14.0+
- **macOS**: 11.0+
- **visionOS**: 1.0+
- **Swift**: 5.9+
- **Xcode**: 15.0+

## Installation

### Swift Package Manager

1.  In Xcode, select **File > Add Package Dependency**.
2.  Enter the URL: `https://github.com/SzpakKamil/SymbolPicker.git`.
3.  Select **Up to Next Major** with version **1.0.0**.
4.  Add the package to your target.

### Usage

Import the module in any file where you want to use it:

```swift
import SymbolPicker
```

Then attach the `.symbolPicker` modifier to a view (usually a Button or Image that triggers the presentation):

```swift
Button("Select Icon") {
    showPicker = true
}
.symbolPicker(isPresented: $showPicker, symbolName: $iconName)
```

### references/SymbolColor.md

# SymbolColor

`SymbolColor` is a type that defines a set of predefined colors and a custom color option for use in a `SymbolPicker`.

## Overview

`SymbolColor` is a core component used to define colors for symbols. It provides 15 predefined colors and a `customColor` case for RGBA values. It is `Identifiable`, `Equatable`, `Comparable`, `Codable`, `CaseIterable`, and `Hashable`.

## Usage

You pass a binding to a `SymbolColor` (or `Color`, or `[Double]`) to the `SymbolPicker` initializer to enable color selection.

```swift
@State private var selectedColor: SymbolColor = .red

// In your view
.symbolPicker(..., color: $selectedColor)
```

## Predefined Colors

| Color Name | ID | RGBA Values |
|------------|----|-------------|
| Red        | 0  | [0.906, 0.392, 0.416, 1] |
| Orange     | 1  | [0.945, 0.537, 0.427, 1] |
| Yellow     | 2  | [0.925, 0.671, 0.384, 1] |
| Green      | 3  | [0.945, 0.749, 0.298, 1] |
| Mint       | 4  | [0.451, 0.780, 0.435, 1] |
| Teal       | 5  | [0.216, 0.792, 0.678, 1] |
| Cyan       | 6  | [0.298, 0.698, 0.945, 1] |
| Blue       | 7  | [0.259, 0.514, 0.969, 1] |
| Indigo     | 8  | [0.302, 0.392, 0.737, 1] |
| Purple     | 9  | [0.490, 0.329, 0.729, 1] |
| Magenta    | 10 | [0.698, 0.490, 0.871, 1] |
| Pink       | 11 | [0.906, 0.557, 0.816, 1] |
| Grey       | 12 | [0.533, 0.565, 0.604, 1] |
| Moro       | 13 | [0.584, 0.663, 0.592, 1] |
| Brown      | 14 | [0.651, 0.565, 0.455, 1] |

## Custom Color

You can create a custom color using RGBA values:

```swift
let myColor = SymbolColor.customColor(red: 0.5, green: 0.5, blue: 0.5, alpha: 1.0)
```

## Properties

- `color`: Returns the SwiftUI `Color` representation.
- `name`: Returns the name of the color (e.g., "Red").
- `value`: Returns the `[Double]` array of RGBA values.

### references/SymbolPicker.md

# SymbolPicker Overview & Setup

## Overview

The `SymbolPicker` package provides a native, highly customizable SF Symbol picker for SwiftUI. It adapts to platform-specific presentation styles (sheets on iOS, popovers on iPadOS/macOS) and offers extensive customization for symbol rendering and color selection.

-   **iOS/visionOS**: Presents as a sheet with a search bar and grid layout.
-   **iPadOS/macOS**: Presents as a popover or window, optimized for pointer interaction.

## Setup

Add the package via Swift Package Manager:
URL: `https://github.com/SzpakKamil/SymbolPicker.git`

**Requirements:**
-   iOS 14.0+
-   iPadOS 14.0+
-   macOS 11.0+
-   visionOS 1.0+
-   Swift 5.9+

**Import:**
```swift
import SymbolPicker
```

## Initialization

The core component is the `.symbolPicker` modifier attached to a view. It requires at least a binding to presentation state and a symbol name.

```swift
func symbolPicker(isPresented: Binding<Bool>, symbolName: Binding<String>) -> some View
```

### Parameters

-   `isPresented`: A `Binding<Bool>` that controls the visibility of the picker.
-   `symbolName`: A `Binding<String>` that holds the selected SF Symbol name (e.g., "star.fill").

## Basic Usage

The simplest usage involves a state variable for the symbol name and a boolean for presentation.

```swift
import SwiftUI
import SymbolPicker

struct ContentView: View {
    @State private var isPresented = false
    @State private var icon = "star.fill"

    var body: some View {
        Button {
            isPresented = true
        } label: {
            Label("Select Icon", systemImage: icon)
        }
        .symbolPicker(isPresented: $isPresented, symbolName: $icon)
    }
}
```

## Key Features

-   **Native Integration**: Mirrors Apple’s SF Symbols interface with platform-appropriate adaptations.
-   **Color Selection**: Optional binding to select symbol colors using `SymbolColor`, `Color`, or `[Double]` (RGBA).
-   **Style Customization**: Toggle between filled and outlined symbol variants using `.symbolPickerSymbolsStyle`.
-   **Dismissal Control**: Configure whether the picker closes automatically on selection or requires manual dismissal using `.symbolPickerDismiss`.
-   **Accessibility**: Full support for VoiceOver and Dynamic Type.

## Next Steps

-   **View Details**: Explore initializers including color support in `SymbolPickerView.md`.
-   **Customization**: Configure styles and dismissal behavior in `SymbolPickerModifiers.md`.
-   **Colors**: Learn about the `SymbolColor` model in `SymbolColor.md`.

### references/SymbolPickerModifiers.md

# SymbolPicker Modifiers

Modifiers allow you to customize the appearance and behavior of the `SymbolPicker` view.

## Overview

The `SymbolPicker` package provides modifiers to customize its appearance and behavior within SwiftUI applications. These modifiers are applied using SwiftUI’s dot syntax.

## Available Modifiers

### `.symbolPickerSymbolsStyle(_:)`

Configures the display style of symbols in the picker.

- **Parameters**:
    - `style`: A `SymbolPickerSymbolsStyle` value.

#### `SymbolPickerSymbolsStyle` Options

| Style | Description |
|-------|-------------|
| `.filled` | Renders symbols with a solid fill (e.g., `star.fill`). Suitable for bold visuals. |
| `.outline` | Renders symbols with a stroked outline (e.g., `star`). Ideal for a minimalistic look. |

```swift
.symbolPickerSymbolsStyle(.filled)
```

### `.symbolPickerDismiss(type:action:)`

Sets the dismissal behavior and an optional action to execute upon dismissal.

- **Parameters**:
    - `type`: A `SymbolPickerDismissType` value.
    - `action`: An optional closure `() -> Void` to execute when dismissed.

#### `SymbolPickerDismissType` Options

| Type | Description |
|------|-------------|
| `.onSymbolSelect` | Automatically dismisses the picker when a symbol is selected. Ideal for quick selections. |
| `.manual` | Requires explicit user action (e.g., tapping a close button or swiping) to dismiss. |

```swift
.symbolPickerDismiss(type: .onSymbolSelect)
```

## Example Usage

```swift
import SwiftUI
import SymbolPicker

struct ContentView: View {
    @State private var isPresented = false
    @State private var symbolName = "star.fill"

    var body: some View {
        Button("Pick Symbol") { isPresented = true }
        .symbolPicker(isPresented: $isPresented, symbolName: $symbolName)
        // Set style to outlined
        .symbolPickerSymbolsStyle(.outline)
        // Dismiss automatically when a symbol is picked
        .symbolPickerDismiss(type: .onSymbolSelect) {
            print("Symbol picked and picker dismissed")
        }
    }
}
```

### references/SymbolPickerView.md

# SymbolPicker View

The `SymbolPicker` view presents an interactive interface for selecting SF Symbols.

## Overview

The `SymbolPicker` adapts to platform-specific layouts:
- **iPhone**: Full-screen sheet.
- **iPad / visionOS**: Popover.
- **macOS**: Fixed-size window / popover.

It is primarily used via the `.symbolPicker` modifier attached to a view.

## Initializers & Modifiers

The `SymbolPicker` is typically presented using the `.symbolPicker` modifier.

### Basic Selection (Symbol Name Only)

Presents the picker to select a symbol name.

```swift
.symbolPicker(isPresented: Binding<Bool>, symbolName: Binding<String>)
```

### Selection with Color

Presents the picker to select a symbol name AND a color. The color binding can be of three types:

1.  **`Binding<SymbolColor>`**: The native enum type.
2.  **`Binding<Color>`**: Standard SwiftUI Color.
3.  **`Binding<[Double]>`**: An array of RGBA values (e.g. `[r, g, b, a]`).

```swift
// Using SymbolColor
.symbolPicker(isPresented: $show, symbolName: $name, color: $symbolColor)

// Using SwiftUI Color
.symbolPicker(isPresented: $show, symbolName: $name, color: $swiftUIColor)

// Using [Double]
.symbolPicker(isPresented: $show, symbolName: $name, color: $rgbaValues)
```

## Properties

| Property | Description |
|----------|-------------|
| `isPresented` | Controls visibility. |
| `symbolName` | Binding to the selected SF Symbol string (e.g., "star.fill"). |
| `color` | Binding to the selected color (optional). |

## Behavior

- **Search**: Includes a built-in search bar (powered by `SearchBar` package).
- **Filtering**: Automatically filters symbols based on the device's iOS/macOS version to prevent showing unavailable symbols.
- **Debounce**: Search is debounced (500ms) for performance.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "szpakkamil",
  "slug": "symbolpicker",
  "displayName": "SymbolPicker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770035278725,
    "commit": "https://github.com/clawdbot/skills/commit/a25329d4b48448d320855b9b45a89dc17783f693"
  },
  "history": []
}
```

