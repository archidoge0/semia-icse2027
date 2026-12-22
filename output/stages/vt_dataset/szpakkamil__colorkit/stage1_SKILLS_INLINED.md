---
name: ColorKit
description: 'Expert guidance on ColorKit, a Swift library for advanced color manipulation, conversion, and accessibility management. Use when developers mention: (1) CKColor, CKBlendMode, CKAPCA, (2) color space conversion (OKLAB, Display P3, sRGB), (3) WCAG or APCA contrast checks, (4) hex color initialization, (5) dynamic/adaptive colors for Dark Mode, (6) perceptual gamut mapping.'
---
# ColorKit Skill

## Overview

This skill provides expert guidance on `ColorKit`, a powerful, cross-platform Swift library for advanced color management. It covers advanced color creation (Hex, OKLAB, HSL), professional blending modes, precise color space transformations with perceptual gamut mapping, and comprehensive accessibility checks using WCAG and APCA standards. Use this skill to help developers implement sophisticated color logic and ensure UI accessibility across all Apple platforms.

## Agent Behavior (Follow These Rules)

1.  **Clarify Color Space Needs:** Always identify if the user needs standard sRGB or wide-gamut (Display P3, Adobe RGB) support before recommending conversion methods.
2.  **Prioritize CKColor:** Encourage the use of `CKColor` as the unified entry point for all color operations, as it handles platform-specific differences and color space metadata automatically.
3.  **Recommend Perceptual Mapping:** When converting between gamuts, suggest using `converted(to:iterations:)` for OKLAB-based perceptual mapping to preserve visual intent.
4.  **Emphasize Accessibility:** Proactively mention APCA (`isAPCAAccessible`) for modern typography contrast needs, alongside traditional WCAG ratios.
5.  **Dynamic Colors:** Always consider system appearance (Light/Dark mode) when suggesting color initializers, favoring those that support adaptive variants.
6.  **Contextual Bridges:** Provide clear examples of bridging `CKColor` to native types like `Color`, `UIColor`, or `NSColor` when UI integration is the goal.

## Project Settings

ColorKit's behavior is influenced by the project's deployment targets and Swift version.

-   **Deployment Targets:** iOS 13.0+, macOS 10.15+, tvOS 13.0+, watchOS 6.0+, and visionOS 1.0+.
-   **Swift Version:** Requires Swift 5.9+.

If these are unknown, ask the developer to confirm them, especially when discussing HDR or wide-gamut features.

## Quick Decision Tree

When a developer needs ColorKit guidance, follow this decision tree:

1.  **Creating a new color?**
    *   From Hex string/int → `references/CKColor.md`
    *   Using specific models (OKLAB, HSL, CMYK) → `references/ColorModels.md`
    *   Adaptive for Light/Dark mode → `references/CKColor.md`

2.  **Converting between color spaces?**
    *   Basic conversion or Perceptual Gamut Mapping → `references/ColorOperations.md`
    *   Handling wide-gamut (P3, Adobe RGB) → `references/ColorOperations.md`

3.  **Performing accessibility checks?**
    *   WCAG 2.1 Contrast Ratio → `references/Accessibility.md`
    *   APCA (WCAG 3.0) Perceptual Contrast → `references/Accessibility.md`
    *   Font-specific readability → `references/Accessibility.md`

4.  **Blending or modifying colors?**
    *   Photoshop-style blending (Multiply, Overlay, etc.) → `references/Blending.md`
    *   Adjusting opacity, lightness, or saturation → `references/ColorOperations.md`

5.  **Integrating with UI frameworks?**
    *   SwiftUI (`Color`, `ShapeStyle`) → `references/NativeBridges.md`
    *   UIKit/AppKit (`UIColor`, `NSColor`) → `references/NativeBridges.md`
    *   Core Graphics/Image (`CGColor`, `CIColor`) → `references/NativeBridges.md`

6.  **Storing or persisting colors?**
    *   Using `Codable` or `Sendable` → `references/CKColor.md`

## Triage-First Playbook

-   **"My colors look different after conversion."**
    *   Explain gamut clipping and recommend using `converted(to:iterations:)` for perceptual mapping. Refer to `references/ColorOperations.md`.
-   **"How do I support Dark Mode with custom colors?"**
    *   Show how to use `CKColor` initializers that take both light and dark variants. Refer to `references/CKColor.md`.
-   **"Is my text readable on this background?"**
    *   Guide them through using `isAPCAAccessible` with specific font size and weight. Refer to `references/Accessibility.md`.
-   **"I get a compiler error when using CKColor in SwiftUI."**
    *   Remind them that `CKColor` conforms to `ShapeStyle` directly, but they might need `.color` property for some modifiers. Refer to `references/NativeBridges.md`.

## Core Patterns Reference

### Basic Initialization & Usage

```swift
import ColorKit

// Hex initialization
let brand = CKColor(hexString: "#007AFF")

// Adaptive color
let adaptive = CKColor(hexString: "#007AFF", hexStringDark: "#0A84FF")

// Use in SwiftUI
Circle().fill(adaptive)
```

### Advanced Operations

```swift
// Perceptual conversion to sRGB
let p3 = CKColor(red: 1.0, green: 0.0, blue: 0.0, colorSpace: .displayP3)
let sRGB = p3.converted(to: .sRGB, iterations: 6)

// Blending
let blended = brand.blended(with: .black, mode: .multiply, opacity: 0.5)
```

### Accessibility Check

```swift
let bg = CKColor.white
let isAccessible = brand.isAPCAAccessible(on: bg, size: 16, weight: .regular)
```

## Integration Quick Guide

ColorKit is integrated via Swift Package Manager.

1.  **Add Package Dependency**: In Xcode, go to **File > Add Package Dependency** and enter `https://github.com/SzpakKamil/ColorKit.git`.
2.  **Import**: `import ColorKit` in your Swift files.
3.  **Deployment Targets**: iOS 13.0+, macOS 10.15+, tvOS 13.0+, watchOS 6.0+, visionOS 1.0+ (Swift 5.9+).

For detailed setup, see `references/Setup.md`.

## Reference Files

Load these files as needed for specific topics:

-   **`ColorKit.md`** - General overview and key capabilities.
-   **`Setup.md`** - Installation and project integration.
-   **`CKColor.md`** - Detailed documentation for the core `CKColor` struct, initializers, and persistence.
-   **`ColorOperations.md`** - Conversion, gamut mapping, and basic modifications.
-   **`ColorModels.md`** - Using specialized models like OKLAB, HSL, CMYK, etc.
-   **`NativeBridges.md`** - Integration with SwiftUI, UIKit, AppKit, and Core Graphics.
-   **`Accessibility.md`** - WCAG and APCA contrast calculations and readability checks.
-   **`Blending.md`** - Advanced blending modes and transparency handling.
-   **`_index.md`** - A comprehensive index for all ColorKit reference documentation.

## Best Practices Summary

1.  **Use CKColor Everywhere**: It serves as a universal color type that simplifies cross-platform logic.
2.  **Prefer APCA for Text**: APCA provides better perceptual accuracy for modern typography than traditional WCAG 2.1.
3.  **Always Map Gamuts**: Use perceptual mapping when moving from wide gamuts (P3) to narrow ones (sRGB) to avoid "dead" colors.
4.  **Leverage ShapeStyle**: Take advantage of `CKColor`'s direct conformance to `ShapeStyle` in SwiftUI for cleaner code.
5.  **Stay Adaptive**: Use adaptive initializers to ensure your UI looks great in both Light and Dark modes without extra logic.


**Note**: This skill is based on the comprehensive documentation for ColorKit. For further details, visit the official documentation at [documentation.kamilszpak.com/documentation/colorkit/](https://documentation.kamilszpak.com/documentation/colorkit/) or the project website at [kamilszpak.com/pl/colorkit](https://kamilszpak.com/pl/colorkit).

## [Additional Markdown]

### references/Accessibility.md

# Accessibility & Contrast

ColorKit provides industry-leading tools for ensuring UI accessibility, supporting both legacy WCAG 2.1 and modern APCA (Advanced Perceptual Contrast Algorithm) standards.

## APCA (Modern Standard)

APCA is the recommended algorithm for text contrast in modern UI design (planned for WCAG 3.0). It accounts for font size, weight, and the non-linear way humans perceive light.

### `isAPCAAccessible(on:size:weight:)`
The most powerful way to check readability.
- **`on`**: The background color.
- **`size`**: Font size in points.
- **`weight`**: Font weight (e.g., `.regular`, `.bold`).

```swift
let text = CKColor.white
let bg = CKColor.blue

if text.isAPCAAccessible(on: bg, size: 16, weight: .regular) {
    print("Readable!")
}
```

### `apcaContrast(on:)`
Returns the raw Lc (lightness contrast) value.

## WCAG 2.1 (Legacy Standard)

Used for meeting current legal requirements (AA/AAA ratings).

### `contrastRatio(with:)`
Calculates the standard contrast ratio (from 1:1 to 21:1).

```swift
let ratio = text.contrastRatio(with: bg)
// AA Large: 3.0, AA: 4.5, AAA: 7.0
```

## Luminance Helpers

- **`wcagLuminance`**: Relative luminance as defined by WCAG (0.0 to 1.0).
- **`linearLuminance`**: Physical luminance, supporting HDR values above 1.0.

### references/Blending.md

# Blending & Compositing

ColorKit includes a professional blending engine that supports common Photoshop-style blend modes. These operations are performed in a device-independent color space to ensure consistent results.

## `CKBlendMode`

The following modes are supported via the `CKBlendMode` enum:

- **`.normal`**: Simple alpha compositing.
- **`.multiply`**: Multiplies the base and blend color. Always results in a darker color.
- **`.screen`**: Inverts, multiplies, and inverts again. Always results in a lighter color.
- **`.overlay`**: Combines Multiply and Screen. Preserves highlights and shadows.
- **`.darken` / `.lighten`**: Selects the darker or lighter of the two colors.
- **`.colorDodge` / `.colorBurn`**: Brightens or darkens the base color based on the blend color.
- **`.softLight` / `.hardLight`**: Variations of overlay for softer or harsher results.
- **`.difference` / `.exclusion`**: Subtracts one color from another, useful for finding variations.

## Usage

Use the `blended(with:mode:opacity:)` modifier on any `CKColor`.

```swift
let base = CKColor.gray
let highlight = CKColor.yellow.opacity(0.3)

let result = base.blended(with: highlight, mode: .overlay)
```

## Opacity & Alpha
ColorKit handles alpha correctly across all blend modes, ensuring that semi-transparent layers composite as expected.

### references/CKColor.md

# CKColor: The Core Container

`CKColor` is the primary struct in ColorKit, acting as a universal, platform-agnostic color type with advanced features.

## Initializers

### Hex Initialization
`CKColor` supports 3, 4, 6, and 8-digit hex strings, as well as integer hex values. It uniquely supports defining adaptive variants directly in the initializer.

```swift
// Basic hex
let color = CKColor(hexString: "#FF5733")

// Adaptive (Light & Dark)
let adaptive = CKColor(hexString: "#007AFF", hexStringDark: "#0A84FF")

// Full Adaptive (including High Contrast)
let full = CKColor(
    hexString: "#FFFFFF",
    hexStringDark: "#000000",
    hexStringHighContrast: "#FFFF00",
    hexStringHighContrastDark: "#00FFFF"
)
```

### Component Initialization
Initialize using standard models with optional color space and HDR headroom.

```swift
// RGB with Display P3
let p3 = CKColor(red: 1.0, green: 0.5, blue: 0.0, colorSpace: .displayP3)

// OKLAB
let oklab = CKColor(okL: 0.6, okA: 0.1, okB: 0.1)
```

## Persistence & Codable

`CKColor` is fully `Codable`. When encoded, it preserves all its dynamic variants and color space metadata. This makes it ideal for saving user preferences.

```swift
// Storing in AppStorage (via JSON encoding)
extension CKColor: RawRepresentable {
    public var rawValue: String {
        guard let data = try? JSONEncoder().encode(self),
              let result = String(data: data, encoding: .utf8) else { return "" }
        return result
    }

    public init?(rawValue: String) {
        guard let data = rawValue.data(using: .utf8),
              let result = try? JSONDecoder().decode(CKColor.self, from: data) else { return nil }
        self = result
    }
}
```

## Standard Colors

`CKColor` provides a set of standard colors that are semantically equivalent to system colors but available cross-platform:
`.red`, `.orange`, `.yellow`, `.green`, `.mint`, `.teal`, `.cyan`, `.blue`, `.indigo`, `.purple`, `.pink`, `.brown`, `.gray`, `.white`, `.black`.

## Properties

- **`color`**: Returns a SwiftUI `Color`.
- **`nativeColor`**: Returns `UIColor` (iOS/tvOS/watchOS) or `NSColor` (macOS).
- **`hexString`**: Returns the 8-digit hex representation (including alpha).
- **`isLight` / `isDark`**: Boolean checks for perceived brightness.

### references/ColorKit.md

# ColorKit Overview

The `ColorKit` package is a comprehensive Swift library designed for advanced color management across all Apple platforms. It extends beyond standard system colors to provide a unified API for wide-gamut color spaces, perceptual gamut mapping, HDR support, and advanced blending modes.

## Key Capabilities

- **Universal API**: A single `CKColor` type that works seamlessly across iOS, macOS, watchOS, tvOS, and visionOS.
- **Advanced Color Spaces**: Full support for sRGB, Display P3, Adobe RGB, ROMM RGB (ProPhoto), CIE L*a*b*, OKLAB, LCH, HSL, and CMYK.
- **Perceptual Accuracy**: Uses OKLAB-based gamut mapping to preserve hue and perceptual lightness when converting between wide and narrow gamuts.
- **Accessibility First**: Built-in support for WCAG 2.1 contrast ratios and the modern APCA (WCAG 3.0) algorithm for precise readability checks.
- **Dynamic & Semantic**: Define colors with variants for Light, Dark, and High Contrast modes in a single object.
- **Persistence Ready**: Full `Codable` and `Sendable` conformance for easy storage.
- **SwiftUI Integration**: Conforms to `ShapeStyle`, allowing direct use in SwiftUI views.

## Target Use Cases

- **Design Tools**: Precise color manipulation and professional blending modes.
- **Theming Systems**: Adaptive color themes that persist across user sessions.
- **Accessibility-Focused Apps**: Ensuring high standards of readability.
- **Cross-Platform Development**: Sharing color logic between iOS and macOS targets.

## Basic Example

```swift
import SwiftUI
import ColorKit

struct ColorExampleView: View {
    // A dynamic color that supports Light and Dark modes
    let brandColor = CKColor(hexString: "#007AFF", hexStringDark: "#0A84FF")
    
    var body: some View {
        VStack {
            Circle()
                .fill(brandColor) // CKColor works as a ShapeStyle
                .frame(width: 100, height: 100)
            
            Text("Perceptual Contrast")
                .foregroundColor(brandColor.color)
                .onAppear {
                    let bg = CKColor.white
                    let readable = brandColor.isAPCAAccessible(on: bg, size: 16, weight: .regular)
                    print("Is readable: \(readable)")
                }
        }
    }
}
```

### references/ColorModels.md

# Color Models

ColorKit supports a wide range of color models for creation and analysis. Each model is represented by a dedicated struct and has corresponding methods on `CKColor` to extract components.

## Supported Models

### RGBA
The standard Red, Green, Blue, and Alpha model.
- `CKColor/RGBA`
- `CKColor.rgbComponents()`

### HSL
Hue, Saturation, and Lightness.
- `CKColor/HSL`
- `CKColor.hslComponents()`

### OKLAB
A perceptually uniform color space designed for human vision. Highly recommended for gamut mapping and gradients.
- `CKColor/OKLAB`
- `CKColor.okLabComponents()`

### LAB (CIE L*a*b*)
The classic device-independent color space.
- `CKColor/LAB`
- `CKColor.labComponents()`

### LCH
Luminance, Chroma, and Hue. A more intuitive way to work with LAB/OKLAB.
- `CKColor/LCH`
- `CKColor.lchComponents()`

### CMYK
Cyan, Magenta, Yellow, and Key (Black). Useful for print-related calculations.
- `CKColor/CMYK`
- `CKColor.cmykComponents()`

## Usage Example

```swift
let color = CKColor.blue

// Extract HSL components
let hsl = color.hslComponents()
print("Hue: \(hsl.hue), Saturation: \(hsl.saturation), Lightness: \(hsl.lightness)")

// Create from OKLAB
let softPink = CKColor(okL: 0.8, okA: 0.1, okB: 0.05)
```

### references/ColorOperations.md

# Color Operations

`ColorKit` provides a comprehensive suite of operations for manipulating and analyzing colors, primarily via the `CKColor` struct.

## Conversions & Gamut Mapping

### `converted(to:iterations:)`
Converts a color to a target color space with optional perceptual gamut mapping.
- **`to`**: Target `CKColor.ColorSpace`.
- **`iterations`**: Number of iterations for the OKLAB-based perceptual mapping (default is 0 for simple clipping, 6+ recommended for mapping).

```swift
let p3Color = CKColor(red: 1.0, green: 0.0, blue: 0.0, colorSpace: .displayP3)
let sRGB = p3Color.converted(to: .sRGB, iterations: 8) // Perceptual mapping
```

## Blending

### `blended(with:mode:opacity:)`
Blends the current color with another using a specified `CKBlendMode`.
- **`with`**: The color to blend over the current color.
- **`mode`**: One of the many Photoshop-style modes (e.g., `.multiply`, `.overlay`, `.screen`).
- **`opacity`**: Optional alpha for the layer being blended (0.0 to 1.0).

```swift
let blended = base.blended(with: highlight, mode: .overlay, opacity: 0.8)
```

## Luminance & Lightness

- **`linearLuminance`**: Returns the linear luminance (Y) using Rec. 709 coefficients. HDR-compatible.
- **`wcagLuminance`**: Returns the relative luminance clamped to the SDR range (0-1).
- **`opacity(_:)`**: Returns a new color with the specified alpha component.

## Basic Modifications

- **`inverted()`**: Returns the color with inverted RGB components.
- **`grayscale()`**: Returns a grayscale version of the color.

### references/NativeBridges.md

# Native Bridges & UI Integration

ColorKit is designed to be the "glue" between your color logic and Apple's UI frameworks.

## SwiftUI Integration

### `ShapeStyle` Conformance
On supported platforms (iOS 15+, macOS 12+), `CKColor` conforms to `ShapeStyle` and `HierarchicalShapeStyle`. You can use it directly in `.fill()`, `.foregroundStyle()`, etc.

```swift
Circle()
    .fill(CKColor.blue)
```

### SwiftUI `Color`
Use the `.color` property to get a native SwiftUI `Color` object.

```swift
Text("Hello")
    .foregroundColor(myCKColor.color)
```

## UIKit & AppKit

### `nativeColor`
Returns the platform-specific color type: `UIColor` on iOS/tvOS/watchOS and `NSColor` on macOS.

```swift
view.backgroundColor = myCKColor.nativeColor
```

## Core Graphics & Core Image

- **`cgColor`**: Returns a `CGColor` representation.
- **`ciColor`**: Returns a `CIColor` representation.

```swift
let layer = CALayer()
layer.backgroundColor = myCKColor.cgColor
```

## Native Color Extension
You can also initialize a `CKColor` from any native color:

```swift
let fromSwiftUI = CKColor(Color.red)
let fromUIKit = CKColor(uiColor: .systemBlue)
```

### references/Setup.md

# Setting Up ColorKit

Learn how to integrate the `ColorKit` package into your Swift project.

## Installation

### Swift Package Manager (Recommended)

1. In Xcode, go to **File > Add Package Dependency**.
2. Enter the package URL: `https://github.com/SzpakKamil/ColorKit.git`.
3. Select a version (e.g., `1.0.0` or later) or use the `main` branch.
4. Ensure your project uses Swift 5.9+ and targets compatible OS versions.
5. Import the module:
   ```swift
   import ColorKit
   ```

## Supported Platforms

- **iOS** 13.0+
- **macOS** 10.15+
- **tvOS** 13.0+
- **watchOS** 6.0+
- **visionOS** 1.0+

## Installing Agent Skill

You can install the ColorKit skill for your CLI agent to get expert guidance directly in your terminal:

```bash
npx skills add https://github.com/SzpakKamil/AgentSkills --skill ColorKit
```

## Example Integration

```swift
import SwiftUI
import ColorKit

struct ContentView: View {
    let accent = CKColor(hexString: "#FF5733")
    
    var body: some View {
        VStack {
            Text("Advanced Color")
                .font(.largeTitle)
                .foregroundStyle(accent)
            
            RoundedRectangle(cornerRadius: 12)
                .fill(accent.blended(with: .black, mode: .multiply))
                .frame(width: 200, height: 100)
        }
    }
}
```

### references/_index.md

# ColorKit Reference Index

Welcome to the comprehensive reference for the ColorKit package. Use the links below to navigate the documentation.

## Essentials
- [ColorKit Overview](ColorKit.md) - General introduction and capabilities.
- [Setup & Installation](Setup.md) - How to add ColorKit to your project.
- [Color Operations](ColorOperations.md) - Conversions, gamut mapping, and basic modifications.

## Core API
- [CKColor](CKColor.md) - The main struct, initializers, and persistence.
- [Color Models](ColorModels.md) - Working with OKLAB, HSL, CMYK, etc.
- [Blending & Compositing](Blending.md) - Photoshop-style blend modes.

## Integration & Accessibility
- [Native Bridges](NativeBridges.md) - Integration with SwiftUI, UIKit, AppKit, and Core Graphics.
- [Accessibility](Accessibility.md) - WCAG and APCA contrast checks.

---
[Official Documentation](https://documentation.kamilszpak.com/documentation/colorkit/) | [Project Website](https://kamilszpak.com/pl/colorkit)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "szpakkamil",
  "slug": "colorkit",
  "displayName": "ColorKit",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770823852447,
    "commit": "https://github.com/openclaw/skills/commit/b4f2d7e1e6760382969dea56ff11faf2f5c0861c"
  },
  "history": []
}
```

