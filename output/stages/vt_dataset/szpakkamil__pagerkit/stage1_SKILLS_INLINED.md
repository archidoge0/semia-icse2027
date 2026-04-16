---
name: PagerKit
description: 'Expert guidance on PagerKit, a SwiftUI library for advanced, customizable page-based navigation. Use when developers mention: (1) PagerKit, PKPagesView, PKPage, (2) custom page controls, indicators, or paging behavior, (3) cross-platform SwiftUI paging, (4) dynamic page generation, (5) integrating page views into custom layouts, (6) specific PagerKit modifiers or enums, (7) page view controller options, (8) event handling for page changes.'
---
# PagerKit Skill

## Overview

This skill provides expert guidance on `PagerKit`, a powerful SwiftUI library for creating highly customizable and cross-platform page-based navigation. It covers everything from basic usage and dynamic page generation to advanced customization of page indicators, event handling, and best practices. Use this skill to help developers effectively implement flexible and visually rich paging experiences in their SwiftUI applications across all Apple platforms.

## Agent Behavior (Follow These Rules)

1.  **Clarify Paging Requirements:** Always ascertain the user's specific needs regarding page content, indicator style, navigation flow, and platform targets before offering solutions.
2.  **Prioritize idiomatic SwiftUI:** Favor PagerKit's `PKPageBuilder` and `ForEach` for declarative page construction, aligning with SwiftUI's design principles.
3.  **Platform-Specific Advice:** When discussing indicator images, progress, or `UIPageViewController` options, always specify platform availability and correct type (`UIImage` vs. `Image`, `UIPageControlProgress`).
4.  **Emphasize Modifiers:** Direct users to the relevant `PKPagesView` or `PKPage` modifiers for customization, using full modifier signatures (e.g., `.pkPageNavigationOrientation(_:)`).
5.  **Contextual Code Examples:** Provide concise code snippets that illustrate the recommended usage within a `PKPagesView` or `PKPage` context.
6.  **Highlight Cross-Platform:** When possible, remind users of PagerKit's cross-platform consistency and how to handle platform-specific differences using `#if os(...)` directives.

## Project Settings

PagerKit's behavior is influenced by the project's deployment targets and Swift version.

-   **Deployment Targets:** PagerKit supports iOS 14.0+, iPadOS 14.0+, macOS 14.0+, tvOS 14.0+, visionOS 1.0+, and watchOS 10.0+. Some features (e.g., `UIPageControlProgress`) are only available on specific platforms and OS versions.
-   **Swift Version:** Requires Swift 5.9+.

If these are unknown, ask the developer to confirm them, especially when discussing platform-specific features.

## Quick Decision Tree

When a developer needs PagerKit guidance, follow this decision tree:

1.  **Setting up a new pager?**
    *   For basic installation and concepts → `references/PagerKit.md`
    *   To define the overall pager structure → `references/PKPagesView.md`
    *   To create individual page content → `references/PKPage.md`

2.  **Generating pages dynamically from data?**
    *   Using a collection of items → `references/ForEach.md`

3.  **Controlling page flow or structure?**
    *   Adding conditional pages (if/else) → `references/PKPageBuilder.md`
    *   Setting horizontal or vertical navigation → `references/PKPagesView.md` (`.pkPageNavigationOrientation`)

4.  **Customizing the page indicator (dots)?**
    *   Changing color (active/inactive) → `references/PKPagesView.md` (`.pkPageControlIndicatorTintColor`, `.pkPageControlIndicatorCurrentIndicatorTintColor`)
    *   Changing background style (minimal, prominent, automatic) → `references/PKPageControlBackgroundStyle.md`
    *   Adjusting position or spacing → `references/PKPagesView.md` (`.pkPageControlIndicatorAlignment`, `.pkPageControlPadding`)
    *   Setting layout direction (e.g., vertical alignment) → `references/PKPageControlDirection.md`
    *   Using custom images (global or per-page) → `references/PKPagesView.md`, `references/PKPage.md`
    *   Hiding the indicator (always or for single page) → `references/PKPagesView.md`

5.  **Handling page change events or state?**
    *   Binding to the current page index → `references/PKPagesView.md` (`.pkCurrentPageIndex`)
    *   Reacting to manual page changes → `references/PKPagesView.md` (`.pkOnManualPageChange`)
    *   Reacting to automatic page changes → `references/PKPagesView.md` (`.pkOnAutoPageChange`)
    *   Identifying page transition direction → `references/PKPageDirection.md`
    *   Actions on transition start/end → `references/PKPagesView.md`

6.  **Customizing individual page behavior?**
    *   Setting automatic transition duration → `references/PKPage.md` (`.pkPageDuration`)
    *   Adding a custom footer to a page → `references/PKPage.md` (`.pkPageFooter`)

## Triage-First Playbook 

-   **"My pages are not showing or look incorrect."**
    *   Verify `PKPagesView` contains valid `PKPage` instances. Refer to `references/PKPagesView.md`, `references/PKPage.md`.
    *   If using dynamic content, check `ForEach` implementation. Refer to `references/ForEach.md`.
-   **"The page indicator is not positioned or styled correctly."**
    *   Examine `.pkPageControlIndicatorAlignment`, `.pkPageControlIndicatorBackgroundStyle`, `.pkPageControlIndicatorDirection` modifiers on `PKPagesView`. Refer to `references/PKPagesView.md`, `references/PKPageControlBackgroundStyle.md`, `references/PKPageControlDirection.md`.
-   **"I want to change the color of the active dot, but it's not working."**
    *   Ensure `.pkPageControlIndicatorCurrentIndicatorTintColor(_:)` is used on `PKPagesView`. Refer to `references/PKPagesView.md`.
-   **"Pages are not transitioning automatically."**
    *   Check if `.pkPageDuration(_:)` is applied to the individual `PKPage`s with a non-nil duration. Refer to `references/PKPage.md`.
-   **"My conditional logic (`if` statements) inside `PKPagesView` is giving compiler errors."**
    *   Review `PKPageBuilder` concepts, ensuring all branches return valid `PKPage` components. Refer to `references/PKPageBuilder.md`.
-   **"How can I tell if the user swiped forward or backward?"**
    *   Use the `PKPageDirection` parameter in `.pkOnManualPageChange`. Refer to `references/PKPagesView.md`, `references/PKPageDirection.md`.

## Core Patterns Reference

### Basic Pager Setup

```swift
PKPagesView {
    PKPage { Text("Page A").font(.title) }
    PKPage { Text("Page B").font(.title) }
    PKPage { Text("Page C").font(.title) }
}
.pkCurrentPageIndex(index: $currentPage) // Bind to @State
.pkPageNavigationOrientation(.horizontal)
```

### Dynamic Pages with ForEach

```swift
struct Item: Identifiable {
    let id = UUID()
    let title: String
}

// ... inside a View
let items = [Item(title: "Item 1"), Item(title: "Item 2")]

PKPagesView {
    ForEach(items) { item in
        PKPage { Text(item.title) }
            .pkPageFooter { Text("Footer for \(item.title)") }
    }
}
```

### Custom Page Indicator Styling

```swift
.pkPageControlIndicatorAlignment(spacing: 10, alignment: .bottomTrailing)
.pkPageControlIndicatorBackgroundStyle(.prominent)
.pkPageControlIndicatorDirection(.topToBottom) // Vertical dots
.pkPageControlIndicatorTintColor(.gray)
.pkPageControlIndicatorCurrentIndicatorTintColor(.blue)
// Custom images
#if os(iOS)
.pkPageControlIndicatorPreferredCurrentPageIndicatorImage(image: UIImage(systemName: "star.fill"))
#else
.pkPageControlIndicatorPreferredCurrentPageIndicatorImage(image: Image(systemName: "star.fill"))
#endif
```

### Handling Page Change Events

```swift
.pkOnManualPageChange { currentIndex, direction in
    print("User navigated to page \(currentIndex) by going \(direction).")
}
.pkOnAutoPageChange { previousIndex, currentIndex in
    print("Auto change from \(previousIndex) to \(currentIndex).")
}
.pkOnTransitionEnd { previous, current in
    print("Transition ended. Was on \(previous), now on \(current).")
}
```

## Integration Quick Guide

PagerKit is integrated via Swift Package Manager.

1.  **Add Package Dependency**: In Xcode, go to **File > Add Package Dependency** and enter `https://github.com/SzpakKamil/PagerKit.git`.
2.  **Import**: `import PagerKit` in your Swift files.
3.  **Deployment Targets**: Ensure your project targets iOS 14.0+, iPadOS 14.0+, macOS 14.0+, tvOS 14.0+, visionOS 1.0+, or watchOS 10.0+ (Swift 5.9+).

For detailed setup, see `references/PagerKit.md`.

## Reference Files

Load these files as needed for specific topics:

-   **`PagerKit.md`** - General overview, setup, and core benefits.
-   **`PKPagesView.md`** - Detailed information on the main pager container and its global modifiers.
-   **`PKPage.md`** - Information on individual page creation and page-specific modifiers.
-   **`ForEach.md`** - How to generate pages from collections of data.
-   **`PKPageBuilder.md`** - Understanding the declarative content building for `PKPagesView`.
-   **`PKPageControlBackgroundStyle.md`** - Options for the background style of the page indicator.
-   **`PKPageControlDirection.md`** - Options for the layout direction of the page indicator dots.
-   **`PKPageDirection.md`** - Understanding the direction of page transitions.
-   **`_index.md`** - A comprehensive index for all PagerKit reference documentation.

## Best Practices Summary

1.  **Embrace Declarative UI**: Use `PKPageBuilder` with `ForEach` for flexible and maintainable page construction.
2.  **Customize Thoughtfully**: Leverage the extensive modifier API to match native platform aesthetics and app branding, avoiding over-customization that hinders usability.
3.  **Manage Pager State**: Always bind `pkCurrentPageIndex` to external state (`@State` or `@Binding`) for programmatic control and observation.
4.  **Implement Event Handling**: Utilize callbacks (e.g., `.pkOnManualPageChange`, `.pkOnTransitionEnd`) for analytics, haptic feedback, or custom logic in response to navigation.
5.  **Mind Platform Differences**: Be aware of modifiers and features that behave differently or are only available on specific Apple platforms and OS versions.
6.  **Prioritize Accessibility**: Ensure custom indicators and footers remain accessible (e.g., with VoiceOver support).


**Note**: This skill is based on the comprehensive documentation for PagerKit. For further details, visit the official documentation at [documentation.kamilszpak.com/documentation/pagerkit/](https://documentation.kamilszpak.com/documentation/pagerkit/) or the project website at [kamilszpak.com/pl/pagerkit](https://kamilszpak.com/pl/pagerkit).

## [Additional Markdown]

### references/ForEach.md

# ForEach in PagerKit

`ForEach` in PagerKit is a component for iterating over a collection to generate `PKPage` views dynamically.

## Usage

Use `ForEach` inside a `PKPagesView` to create pages from a data source. It works similarly to SwiftUI's `ForEach`.

### With Identifiable Data

If your data model conforms to `Identifiable`, you can use the simpler initializer.

```swift
import SwiftUI
import PagerKit

struct Item: Identifiable {
    let id = UUID()
    let title: String
}

struct ContentView: View {
    let items = [Item(title: "Home"), Item(title: "Profile"), Item(title: "Settings")]
    
    var body: some View {
        PKPagesView {
            ForEach(items) { item in
                PKPage {
                    Text(item.title)
                }
            }
        }
    }
}
```

### With a Custom ID Key Path

If your data is not `Identifiable`, you can provide a key path to a unique `Hashable` property.

```swift
import SwiftUI
import PagerKit

struct Item {
    let name: String
    let uniqueId: Int
}

struct ContentView: View {
    let items = [Item(name: "Home", uniqueId: 1), Item(name: "Profile", uniqueId: 2), Item(name: "Settings", uniqueId: 3)]
    
    var body: some View {
        PKPagesView {
            ForEach(items, id: \.uniqueId) { item in
                PKPage {
                    Text(item.name)
                }
            }
        }
    }
}
```

## Initializers

- `init(_:content:)`: For collections of `Identifiable` elements.
- `init(_:id:content:)`: For collections where you specify a custom identifier key path.

## Key Concepts

- **Data-driven pages**: `ForEach` allows you to create a pager whose content is driven by your app's data.
- **Dynamic content**: The pager will update automatically if the data collection changes.
- **Result Builder Integration**: `ForEach` works seamlessly within the `PKPageBuilder` result builder used by `PKPagesView`.

## Best Practices

1.  **Prefer `Identifiable`**: Whenever possible, make your data models conform to `Identifiable` for cleaner code.
2.  **Use a stable and unique ID**: The identifier you provide should be unique for each element and stable across data updates to avoid unexpected UI behavior.
3.  **Combine with static pages**: You can mix `ForEach` with static `PKPage` views inside the same `PKPagesView`.

### references/PKPage.md

# PKPage

`PKPage` is the core component for creating a single page within a `PKPagesView`.

## Creating a PKPage

You create a `PKPage` by providing its content as a `@ViewBuilder` closure.

```swift
PKPage {
    VStack {
        Text("Welcome to PagerKit")
            .font(.title)
        Button("Tap Me") {
            print("Button tapped")
        }
    }
}
```

## Modifiers

`PKPage` has several modifiers to customize its behavior and appearance within the pager.

### Automatic Page Transitions

- `.pkPageDuration(_:)`: Sets a duration in seconds for the page to automatically transition to the next one. This is useful for creating slideshows.

```swift
PKPage {
    Text("This page will show for 5 seconds")
}
.pkPageDuration(5.0)
```

### Progress Indicators (UIKit)

For iOS, iPadOS, tvOS, and visionOS, you can use `UIPageControlProgress` to show a progress indicator for a page.

- `.pkPageProgress(_:)`: Takes a `UIPageControlProgress` object or a closure that returns one.

```swift
import UIKit

// ...

PKPage {
    Text("Page with progress")
}
.pkPageProgress(UIPageControlProgress(currentProgress: 0.5))
```

### Custom Indicator Images

You can set custom images for the page indicator dot for a specific page.

- `.pkPageIndicatorImage(image:)`: Sets the image for the indicator when the page is *not* active.
- `.pkPageCurrentIndicatorImage(image:)`: Sets the image for the indicator when the page is *active*.

The image type is `UIImage` on UIKit platforms and `Image` on macOS and watchOS.

```swift
PKPage { Text("Favorites") }
    .pkPageIndicatorImage(image: Image(systemName: "star"))
    .pkPageCurrentIndicatorImage(image: Image(systemName: "star.fill"))
```

### Custom Footer

- `.pkPageFooter(_:)`: Adds a custom view that appears at the bottom of the page only when it's active.

```swift
PKPage {
    Text("Page 1")
}
.pkPageFooter {
    Text("This is a custom footer for Page 1")
}
```

## Key Concepts

- **Page Content**: The `content` of a `PKPage` is a standard SwiftUI view.
- **Page-specific Customization**: Modifiers on `PKPage` allow you to define behavior (like duration) and appearance (like indicator images) on a per-page basis.
- **Platform Differences**: Some modifiers, especially those related to progress and images, have different implementations or availability depending on the platform (UIKit vs. AppKit/SwiftUI-native).

## Best Practices

1.  **Compose Complex Views**: The content of a `PKPage` can be any SwiftUI view, so you can build complex layouts inside it.
2.  **Use Per-Page Modifiers for Variety**: Create more engaging pagers by varying the duration or indicator images for different pages.
3.  **Check Platform Availability**: Be mindful of which modifiers are available on your target platforms. Use `#if os(...)` checks where necessary.

### references/PKPageBuilder.md

# PKPageBuilder

`PKPageBuilder` is a result builder that allows you to declaratively construct a list of `PKPage` components for a `PKPagesView`.

## Overview

You don't use `PKPageBuilder` directly. Instead, it's the technology that powers the closure-based syntax of `PKPagesView`. It allows you to mix and match different ways of creating pages in a natural, SwiftUI-like way.

## Features

`PKPageBuilder` supports:

- **Multiple pages**: Simply list your `PKPage` views.
- **Conditional pages**: Use `if` and `if-else` statements.
- **Optional pages**: Use `if let` to include pages based on optional data.
- **Platform-specific pages**: Use `#if` or `if #available`.
- **Pages from arrays**: `ForEach` is also supported through the builder.

## Examples

### Mixing Static and Conditional Pages

```swift
struct ContentView: View {
    @State private var showExtraPage = true

    var body: some View {
        PKPagesView {
            PKPage { Text("Welcome") }

            if showExtraPage {
                PKPage { Text("An Extra Page") }
            }

            if #available(iOS 16.0, *) {
                PKPage { Text("This page is only for iOS 16+") }
            } else {
                PKPage { Text("This is a fallback for older iOS versions") }
            }
        }
    }
}
```

### Pages from a `ForEach`

`PKPageBuilder` works with `ForEach` to dynamically generate pages from a collection.

```swift
struct ContentView: View {
    let items = ["First", "Second", "Third"]

    var body: some View {
        PKPagesView {
            ForEach(items, id: \.self) { item in
                PKPage { Text("Page: \(item)") }
            }
        }
    }
}
```

## How It Works

`PKPageBuilder` has a set of static methods that the Swift compiler uses to transform the declarative code inside the `PKPagesView` closure into a single array of `PKPage` objects. These methods include:

- `buildBlock(...)`: Combines multiple pages into one list.
- `buildEither(first:)` and `buildEither(second:)`: Handles `if-else` statements.
- `buildOptional(_:)`: Handles `if let`.
- `buildLimitedAvailability(_:)`: Handles `#available` checks.
- `buildExpression(_:)`: Handles a single page expression.

You don't need to call these methods yourself; the compiler does it for you.

### references/PKPageControlBackgroundStyle.md

# PKPageControlIndicatorBackgroundStyle

`PKPageControlIndicatorBackgroundStyle` is an enum that defines the background appearance for the page control indicator in a `PKPagesView`.

## Usage

You apply the background style using the `.pkPageControlIndicatorBackgroundStyle(_:)` modifier on a `PKPagesView`.

```swift
import SwiftUI
import PagerKit

struct ContentView: View {
    var body: some View {
        PKPagesView {
            PKPage { Text("Page 1") }
            PKPage { Text("Page 2") }
        }
        .pkPageControlIndicatorBackgroundStyle(.prominent)
    }
}
```

## Cases

### `.prominent`

Displays a light grey background behind the page control dots. This makes the indicator more prominent.

### `.minimal`

Displays only the page control dots without any background.

### `.automatic`

The behavior of `.automatic` depends on the platform and user interaction:

- **iOS/iPadOS**: Shows a background only when the user is dragging the indicator.
- **macOS/watchOS/visionOS**: Behaves like `.minimal`.
- **tvOS**: Behaves like `.prominent`.

## Platform Differences

The visual representation of each style can vary across different platforms to match the native look and feel.

- On **iOS and iPadOS**, the `automatic` style provides a more interactive feel by showing the background only during a drag.
- On **macOS, watchOS, and visionOS**, where the interaction model is different, `automatic` defaults to the cleaner `minimal` look.
- on **tvOS**, `automatic` defaults to `prominent` for better visibility on a television screen.

## Best Practices

1.  **Use `.automatic` for most cases**: This provides a good default behavior that adapts to each platform's conventions.
2.  **Use `.prominent` for better visibility**: If the page control is over a complex or visually busy background, `.prominent` can improve its readability.
3.  **Use `.minimal` for a clean look**: If you want a less intrusive page control, `.minimal` is a good choice.

### references/PKPageControlDirection.md

# PKPageControlIndicatorDirection

`PKPageControlIndicatorDirection` is an enum that specifies the layout direction for the page control indicator's dots in a `PKPagesView`.

## Usage

You apply the direction using the `.pkPageControlIndicatorDirection(_:)` modifier on a `PKPagesView`.

```swift
import SwiftUI
import PagerKit

struct ContentView: View {
    var body: some View {
        PKPagesView {
            PKPage { Text("Page 1") }
            PKPage { Text("Page 2") }
        }
        .pkPageControlIndicatorDirection(.topToBottom)
        .pkPageControlIndicatorAlignment(.leading) // Often used with vertical directions
    }
}
```

## Cases

### Horizontal Directions

- **`.natural`**: The default. Adapts to the system's layout direction (left-to-right or right-to-left).
- **`.leftToRight`**: Always lays out the dots from left to right.
- **`.rightToLeft`**: Always lays out the dots from right to left.

### Vertical Directions

- **`.topToBottom`**: Lays out the dots vertically from top to bottom.
- **`.bottomToTop`**: Lays out the dots vertically from bottom to top.

## Combining with Alignment

When using a vertical direction, you will likely want to change the alignment of the indicator to a vertical edge of the screen, such as `.leading` or `.trailing`.

```swift
// Example of a vertical indicator on the left side
.pkPageControlIndicatorDirection(.topToBottom)
.pkPageControlIndicatorAlignment(spacing: 20, alignment: .leading)
```

## Platform Availability

- The vertical directions (`.topToBottom`, `.bottomToTop`) are available on all platforms.
- On iOS 16.0+ and tvOS 16.0+, these directions map to the native `UIPageControl.Direction` properties.

## Best Practices

1.  **Use `.natural` for standard UIs**: It provides the most conventional and expected user experience.
2.  **Use vertical directions for custom layouts**: Vertical indicators are great for sidebars or other non-standard pager designs.
3.  **Adjust alignment for vertical directions**: Ensure the indicator is positioned correctly when using a vertical layout.
4.  **Consider Readability**: Ensure your chosen direction and alignment don't interfere with the content of your pages.

### references/PKPageDirection.md

# PKPageDirection

`PKPageDirection` is an enum that represents the direction of a page transition in a `PKPagesView`.

## Usage

You don't typically create `PKPageDirection` instances directly. Instead, you receive them as parameters in some of the `PKPagesView` event handling modifiers, such as `.pkOnManualPageChange`.

```swift
import SwiftUI
import PagerKit

struct ContentView: View {
    @State private var currentPage = 0
    
    var body: some View {
        PKPagesView {
            PKPage { Text("Page 1") }
            PKPage { Text("Page 2") }
            PKPage { Text("Page 3") }
        }
        .pkCurrentPageIndex(index: $currentPage)
        .pkOnManualPageChange { index, direction in
            print("User navigated to page \(index) by going \(direction).")
        }
    }
}
```

## Cases

### `.forward`

Represents a transition to the next page in the sequence (e.g., from page 1 to page 2).

### `.reverse`

Represents a transition to the previous page in the sequence (e.g., from page 3 to page 2).

## Key Concepts

- **Event Handling**: `PKPageDirection` is primarily used for responding to page change events. You can use it to trigger different actions or animations depending on the direction of navigation.
- **UI Feedback**: You can use the direction to provide richer UI feedback, for example, by using a different animation for forward and reverse transitions.
- **Integration with UIKit**: On platforms where PagerKit uses `UIPageViewController` (iOS, iPadOS, tvOS, visionOS), `PKPageDirection` maps to `UIPageViewController.NavigationDirection`.

## Best Practices

1.  **Use in Callbacks**: The primary use case for `PKPageDirection` is within the `action` closures of the page change callback modifiers.
2.  **Logical Branching**: Use a `switch` statement or an `if` condition on the `direction` parameter to implement direction-specific logic.
3.  **Combine with Index**: Use the `direction` in combination with the new page `index` to get a complete picture of the navigation event.

### references/PKPagesView.md

# PKPagesView

`PKPagesView` is the main container view for creating a page-based navigation interface in PagerKit.

## Creating a PKPagesView

You create a `PKPagesView` and provide its content using a `@PKPageBuilder` closure, where you can list your `PKPage` instances.

```swift
import SwiftUI
import PagerKit

struct ContentView: View {
    @State private var currentPage = 0
    
    var body: some View {
        PKPagesView {
            PKPage { Text("Page 1") }
            PKPage { Text("Page 2") }
            PKPage { Text("Page 3") }
        }
        .pkCurrentPageIndex(index: $currentPage)
    }
}
```

## Key Modifiers

`PKPagesView` offers a wide range of modifiers to customize its appearance and behavior.

### Pager Behavior

- `.pkPageNavigationOrientation(_:)`: Sets the scroll direction to `.horizontal` or `.vertical`.
- `.pkPageOptions(_:)`: Provides a dictionary of `UIPageViewController.OptionsKey` for fine-tuning behavior on UIKit platforms (e.g., `[.interPageSpacing: 20]`).

### Page Indicator Customization

- **Visibility**:
    - `.pkPageControlIndicatorHidden(_:)`: Hides the indicator entirely.
    - `.pkPageControlIndicatorHidesForSignlePage(_:)`: Hides the indicator if there's only one page.
- **Positioning**:
    - `.pkPageControlIndicatorAlignment(_:)`: Sets the alignment of the indicator (e.g., `.top`, `.bottom`, `.leading`).
    - `.pkPageControlIndicatorAlignment(spacing:alignment:)`: Sets alignment with custom spacing from the edge.
- **Styling**:
    - `.pkPageControlIndicatorBackgroundStyle(_:)`: Sets the indicator's background style (`.automatic`, `.minimal`, `.prominent`).
    - `.pkPageControlIndicatorDirection(_:)`: Sets the layout direction of the dots (`.natural`, `.topToBottom`, etc.).
- **Color**:
    - `.pkPageControlIndicatorTintColor(_:)`: Sets the color for inactive dots.
    - `.pkPageControlIndicatorCurrentIndicatorTintColor(_:)`: Sets the color for the active dot.
- **Custom Images**:
    - `.pkPageControlIndicatorPreferredIndicatorImage(image:)`: Sets a default custom image for all inactive dots.
    - `.pkPageControlIndicatorPreferredCurrentPageIndicatorImage(image:)`: Sets a default custom image for the active dot.
    - `.pkPageControlIndicator(_:forPage:)`: Sets a custom image for the inactive dot of a *specific* page.
    - `.pkPageControlIndicatorCurrentIndicator(_:forPage:)`: Sets a custom image for the active dot of a *specific* page.

### Event Handling & State Binding

- `.pkCurrentPageIndex(index:)`: Creates a two-way binding to a `@State` variable that holds the current page index.
- `.pkOnManualPageChange(action:)`: A callback for when the user manually swipes or taps to change the page.
- `.pkOnAutoPageChange(action:)`: A callback for when the page changes automatically (e.g., using the `.pkPageDuration` modifier on a `PKPage`).
- `.pkOnTransitionStart(action:)`: A callback fired when a page transition begins.
- `.pkOnTransitionEnd(action:)`: A callback fired when a page transition completes.

## Best Practices

1.  **Use `@State` for the current page**: Bind the pager to a `@State` variable to control it programmatically or react to changes.
2.  **Combine modifiers**: Chain multiple modifiers to achieve the exact look and feel you want.
3.  **Use platform-specific modifiers**: Use `#if os(...)` to apply modifiers that are only available on certain platforms (like `pkPageOptions`).
4.  **Leverage event callbacks**: Use the `pkOn...` modifiers to add analytics, trigger haptic feedback, or perform other actions in response to navigation.

### references/PagerKit.md

# PagerKit

PagerKit is a SwiftUI package that provides a highly customizable page-based navigation component, extending SwiftUI’s native capabilities.

## Recommendation: Use PagerKit for Advanced Paging

**PagerKit is strongly recommended** for projects requiring advanced page-based navigation. It provides:
- Cross-platform consistency (iOS, iPadOS, macOS, tvOS, visionOS, watchOS)
- Extensive customization options
- Declarative syntax using a result builder

## PagerKit Basics

### Simple Pager

```swift
import SwiftUI
import PagerKit

struct ContentView: View {
    @State private var currentPage = 0

    var body: some View {
        PKPagesView {
            PKPage { Text("Page 1").font(.title) }
            PKPage { Text("Page 2").font(.title) }
            PKPage { Text("Page 3").font(.title) }
        }
        .pkCurrentPageIndex(index: $currentPage)
    }
}
```

**Key features**:
- `PKPagesView` is the main container for pages.
- `PKPage` represents a single page.
- `pkCurrentPageIndex` binds the current page to a state variable.

### Dynamic Pages with ForEach

```swift
struct ContentView: View {
    let colors: [Color] = [.red, .green, .blue, .yellow]
    var body: some View {
        PKPagesView {
            ForEach(colors, id: \.self) { color in
                PKPage {
                    color
                        .overlay(Text(String(describing: color)).bold())
                }
            }
        }
    }
}
```

## Customization

### Pager Styling

- `.pkPageNavigationOrientation(_:)`: Sets the scroll direction (`.horizontal` or `.vertical`).
- `.pkPageOptions(_:)`: Configures `UIPageViewController` options like inter-page spacing.

### Page Control Styling

- `.pkPageControlIndicatorAlignment(_:)`: Sets the position of the page indicator.
- `.pkPageControlIndicatorBackgroundStyle(_:)`: Style of the indicator's background (`.automatic`, `.minimal`, `.prominent`).
- `.pkPageControlIndicatorDirection(_:)`: Layout direction of the dots.
- `.pkPageControlIndicatorTintColor(_:)`: Color of the inactive indicator dots.
- `.pkPageControlIndicatorCurrentIndicatorTintColor(_:)`: Color of the active indicator dot.

### Custom Indicator Images

You can provide custom images for the page indicators.

```swift
PKPagesView {
    PKPage { Text("Page 1") }
        .pkPageIndicatorImage(image: Image(systemName: "heart"))
        .pkPageCurrentIndicatorImage(image: Image(systemName: "heart.fill"))
    PKPage { Text("Page 2") }
        .pkPageIndicatorImage(image: Image(systemName: "star"))
        .pkPageCurrentIndicatorImage(image: Image(systemName: "star.fill"))
}
.pkPageControlIndicatorTintColor(.gray)
```

## Event Handling

### Page Change Callbacks

- `.pkOnManualPageChange(action:)`: Called when the user manually changes the page.
- `.pkOnAutoPageChange(action:)`: Called when the page changes automatically (e.g., with a timer).

```swift
.pkOnManualPageChange { previousIndex, newIndex in
    print("Page changed from \(previousIndex) to \(newIndex)")
}
```

### Transition Events

- `.pkOnTransitionStart(action:)`: Called when a page transition begins.
- `.pkOnTransitionEnd(action:)`: Called when a page transition ends.

## Setup

1.  **Add Package Dependency**: In Xcode, add `https://github.com/SzpakKamil/PagerKit.git`.
2.  **Import**: `import PagerKit` in your SwiftUI files.

## Best Practices

1.  **Use `@State` for page index**: Manage the current page with a `@State` variable.
2.  **Leverage `ForEach` for dynamic content**: Build pages from your data models.
3.  **Customize appearance**: Use modifiers to match your app's design.
4.  **Handle events**: Use callbacks to react to page changes.
5.  **Provide custom footers**: Use `.pkPageFooter` to add custom views below the pager.

### references/_index.md

# PagerKit Reference Index

Quick navigation for all PagerKit topics.

## Overview

This index provides a comprehensive guide to the reference files for the PagerKit library. Use the tables and links below to quickly find the information you need.

## File Index

| File | Lines | Description |
|------|-------|-------------|
| `PagerKit.md` | 117 | The main overview of the PagerKit library, including setup and basic concepts. |
| `PKPagesView.md` | 69 | The core container view for creating a pager, with details on its many modifiers. |
| `PKPage.md` | 91 | The component for creating a single page, with its specific modifiers. |
| `ForEach.md` | 80 | How to dynamically generate pages from a data collection. |
| `PKPageBuilder.md` | 73 | The result builder that powers the declarative syntax of `PKPagesView`. |
| `PKPageControlBackgroundStyle.md` | 54 | Enum for customizing the indicator's background appearance. |
| `PKPageControlDirection.md` | 58 | Enum for controlling the layout direction of the indicator dots. |
| `PKPageDirection.md` | 49 | Enum that represents the direction of a page transition. |

## Core Components

| Topic | Description | See Also |
|-------|-------------|----------|
| **PagerKit** | The main entry point. Learn how to install and get started. | `PagerKit.md` |
| **PKPagesView** | The container that holds all your pages. This is where most customization is done. | `PKPagesView.md` |
| **PKPage** | Represents a single page within your `PKPagesView`. | `PKPage.md`|
| **ForEach** | Use this to create pages dynamically from a list of data. | `ForEach.md` |
| **PKPageBuilder** | The "magic" behind the scenes that lets you use `if` statements and `ForEach`. | `PKPageBuilder.md`|

## Customization Topics

| Topic | Description | See Also |
|-------|-------------|----------|
| **Indicator Background** | Change the visual style of the page indicator's background. | `PKPageControlBackgroundStyle.md` |
| **Indicator Direction** | Change the layout of the indicator dots (e.g., from horizontal to vertical). | `PKPageControlDirection.md` |
| **Transition Direction**| Understand the direction of a page change in event callbacks. | `PKPageDirection.md` |

## Quick Links by Problem

### "I need to..."

- **Get started with PagerKit** → `PagerKit.md`
- **Create a simple pager with a few pages** → `PKPagesView.md`, `PKPage.md`
- **Create pages from an array of data** → `ForEach.md`
- **Use `if` statements to conditionally show pages** → `PKPageBuilder.md`
- **Bind the current page to a `@State` variable** → `PKPagesView.md`
- **Handle page change events** → `PKPagesView.md`
- **Change the scroll direction (e.g., to vertical)** → `PKPagesView.md`
- **Customize the look of the indicator dots** (color, position, background) → `PKPagesView.md`, `PKPageControlBackgroundStyle.md`
- **Change the layout of the indicator dots to be vertical** → `PKPageControlDirection.md`
- **Customize a single page** (e.g., set a timer, or a custom dot image) → `PKPage.md`

### "I want to understand..."

- **The overall architecture of PagerKit** → `PagerKit.md`
- **The difference between `PKPage` and `PKPagesView`** → `PagerKit.md`, `PKPage.md`, `PKPagesView.md`
- **How the declarative syntax (`if`, `ForEach`) works** → `PKPageBuilder.md`
- **What the `PKPageDirection` in the callback means** → `PKPageDirection.md`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "szpakkamil",
  "slug": "pagerkit",
  "displayName": "PagerKit",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770035299352,
    "commit": "https://github.com/clawdbot/skills/commit/d4f9dac82a67560ab0fc96d1521cc7371815a988"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769183986978,
      "commit": "https://github.com/clawdbot/skills/commit/59c13c4d1a7a1b5c95b61c68a95e6a2a350fbb7d"
    }
  ]
}
```

