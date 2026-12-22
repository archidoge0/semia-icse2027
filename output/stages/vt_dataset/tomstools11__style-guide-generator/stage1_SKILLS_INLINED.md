---
name: style-guide-generator
description: Generate comprehensive website style guides and design systems from URLs, screenshots, and existing documentation. Use this skill when users ask to create a style guide, design system documentation, brand guidelines document, or design specification from a website, app, or existing materials. This skill produces professional PDF outputs following industry-standard style guide structure.
---

# Style Guide Generator

## Overview

Generate professionally formatted website style guides and design systems by analyzing provided URLs, screenshots, uploaded files, and user requirements. Output comprehensive PDF documents that serve as the single source of truth for design and development teams.

## Workflow Decision Tree

When a user requests a style guide, follow this decision tree:

1. **Gather Information**
   - If user provides URL → Use web_fetch to analyze the website
   - If user provides screenshots/images → Analyze visual elements
   - If user provides existing documentation → Extract and structure information
   - If user provides minimal information → Ask clarifying questions about brand, goals, and requirements

2. **Extract Design Elements**
   - Colors (primary, secondary, accent, text, background, success, warning, error)
   - Typography (fonts, weights, sizes, line heights)
   - Logo usage guidelines
   - Iconography style
   - Imagery preferences
   - UI component patterns
   - Layout and spacing systems
   - Accessibility requirements

3. **Structure Content**
   - Follow the standard template structure (see Template Structure section)
   - Organize extracted information into appropriate sections
   - Add mission/vision if provided or inferred
   - Document design principles
   - Create component specifications

4. **Generate PDF**
   - Use the PDF skill to create a professional document
   - Apply consistent formatting and typography
   - Include tables for color palettes, typography specs, and component states
   - Ensure accessibility with proper contrast ratios
   - Add version number and last updated date

## Standard Template Structure

Every style guide should follow this professional structure (based on industry best practices):

### 1.0 Introduction
- Version number and last updated date
- Purpose and scope statement
- Target audience (design and development teams)

### 1.1 Mission & Vision
- Company mission statement
- Company vision statement
- Strategic positioning

### 1.2 Design Principles
- 4-6 core principles that guide design decisions
- Each principle with name and description
- Examples: "Clarity Above All", "Empowerment Through Simplicity", "Consistency Builds Trust", "Human-Centered"

### 2.0 Brand Identity

#### 2.1 Logo Usage
- Primary logo specifications
- Clear space requirements
- Incorrect usage examples
- Minimum size requirements
- Color variations (full color, black, white)

#### 2.2 Color Palette
- Organized table with Role, Color Name, HEX, and RGB values
- Primary colors (1-2)
- Secondary colors (1-3)
- Accent colors
- Text colors
- Background colors
- System colors (Success, Warning, Error)
- Accessibility notes for each color combination

#### 2.3 Typography
- Heading font specifications (H1, H2, H3)
- Body text specifications
- Caption/small text specifications
- Font families, weights, sizes, and line heights in tabular format
- Web font loading considerations
- Fallback fonts

#### 2.4 Iconography
- Icon style guidelines (outlined, filled, line weight)
- Grid system specifications
- Size variants
- Usage examples
- Link to icon library

#### 2.5 Imagery
- Photography style guidelines
- Illustration style guidelines
- Image treatment specifications
- Do's and don'ts
- Quality requirements

### 3.0 Content Style Guide

#### 3.1 Voice and Tone
- Voice characteristics (consistent attributes)
- Tone variations (how voice adapts to context)
- Examples for different scenarios

#### 3.2 Grammar and Mechanics
- Punctuation rules
- Capitalization standards
- Voice preference (active/passive)
- Number formatting
- Date and time formatting

### 4.0 UI Components

#### 4.1 Buttons
- State variants (Primary, Secondary, Tertiary, Disabled)
- Size variants
- Usage guidelines
- Code snippets (HTML/CSS)
- Accessibility requirements

#### 4.2 Forms
- Input field specifications
- Label positioning
- Validation states
- Required field indicators
- Error message styling
- Help text formatting

#### 4.3 [Additional Components as needed]
- Cards
- Modals
- Navigation
- Tables
- Alerts/Notifications
- Tooltips
- Badges
- Progress indicators

### 5.0 Layout & Grid
- Grid system specifications (columns, gutters)
- Responsive breakpoints
- Spacing scale (base unit and multipliers)
- Container widths
- Margin and padding conventions

### 6.0 Accessibility (A11y)
- WCAG compliance level (2.1 AA standard)
- Color contrast requirements
- Alt text guidelines
- Keyboard navigation standards
- Screen reader considerations
- Focus indicators

### 7.0 Resources
- Links to design files (Figma, Sketch, Adobe XD)
- Icon library location
- Illustration library location
- Font files repository
- Code repository
- Additional documentation

### 8.0 Changelog
- Version history with dates
- Changes summary for each version

## Information Extraction Process

When analyzing provided materials, extract the following systematically:

### From URLs/Websites:
1. Fetch the website using web_fetch
2. Analyze HTML/CSS for:
   - Color values (background-color, color properties)
   - Font families and typography (font-family, font-size, font-weight)
   - Spacing patterns (margin, padding values)
   - Component structures
3. Take note of:
   - Visual hierarchy
   - Button styles and states
   - Form element treatments
   - Navigation patterns
   - Responsive behavior (if observable)

### From Screenshots/Images:
1. Identify color palette using visual analysis
2. Determine typography hierarchy
3. Note spacing and layout patterns
4. Identify UI component variants
5. Observe design principles in practice

### From Existing Documentation:
1. Extract mission/vision statements
2. Gather existing brand guidelines
3. Collect color specifications
4. Document current typography standards
5. Note any existing component libraries

## Creating Professional Tables

Use well-formatted tables for specifications. Example formats:

**Color Palette Table:**
```
| Role       | Color       | HEX     | RGB           |
|------------|-------------|---------|---------------|
| Primary    | Brand Blue  | #378DFF | 55, 141, 255  |
| Secondary  | Light Blue  | #A5CAFF | 165, 202, 255 |
```

**Typography Table:**
```
| Element | Font Family | Weight  | Size (px) | Line Height |
|---------|-------------|---------|-----------|-------------|
| H1      | Inter       | Bold    | 48        | 1.2         |
| H2      | Inter       | Bold    | 36        | 1.3         |
| Body    | Inter       | Regular | 16        | 1.5         |
```

**Button States Table:**
```
| State     | Appearance              | Usage                          |
|-----------|-------------------------|--------------------------------|
| Primary   | Solid fill, primary     | Main call to action on a page  |
| Secondary | Outline, primary color  | Secondary actions              |
| Tertiary  | Text only              | Less important actions         |
```

## PDF Generation Best Practices

1. **Professional Formatting:**
   - Use consistent heading hierarchy
   - Apply proper spacing between sections
   - Utilize tables for structured data
   - Include visual examples where possible

2. **Typography:**
   - Use professional fonts (Inter, Roboto, or system fonts)
   - Maintain consistent sizing hierarchy
   - Ensure sufficient line height for readability

3. **Color Usage:**
   - Show color swatches with hex codes
   - Ensure sufficient contrast for accessibility
   - Document color roles clearly

4. **Organization:**
   - Number sections clearly (1.0, 1.1, 2.0, etc.)
   - Include table of contents for longer guides
   - Use page breaks appropriately
   - Add page numbers

5. **Accessibility:**
   - Ensure document is screen-reader friendly
   - Use proper heading structure
   - Include alt text for images
   - Maintain minimum font size of 12pt

## Handling Incomplete Information

When information is missing or unclear:

1. **Make Reasonable Inferences:**
   - Extract colors from provided screenshots
   - Infer typography from website analysis
   - Estimate spacing based on visual patterns

2. **Use Placeholders:**
   - "[Insert company mission statement]" for unknown content
   - "[Link to design files]" for unavailable resources
   - "Version 1.0" and current date as defaults

3. **Ask Clarifying Questions:**
   - "What is your company's mission statement?"
   - "Do you have existing brand colors or should I extract them from the website?"
   - "Are there specific accessibility requirements beyond WCAG 2.1 AA?"

4. **Provide Templates:**
   - Include example text for sections that need user input
   - Show format for content they should provide
   - Give guidance on what information would be ideal

## Example User Interactions

**Example 1: URL-Based Request**
User: "Create a style guide for my website at example.com"
Process: 
1. Fetch website with web_fetch
2. Analyze HTML/CSS for design system
3. Extract colors, fonts, spacing
4. Structure into standard template
5. Generate professional PDF
6. Provide download link

**Example 2: Screenshot-Based Request**
User: "Here are screenshots of my app. Create a style guide." [uploads images]
Process:
1. Analyze images for visual elements
2. Extract color palette
3. Identify typography patterns
4. Document component styles
5. Fill in template structure
6. Generate PDF with findings
7. Provide download link

**Example 3: Comprehensive Request**
User: "Create a style guide using my website URL, these brand colors [list], and our mission statement [text]"
Process:
1. Combine all provided information
2. Fetch and analyze website
3. Integrate provided brand elements
4. Structure complete style guide
5. Generate professional PDF
6. Provide download link

## Quality Checklist

Before delivering the style guide PDF, verify:

- [ ] All sections are complete or marked as placeholders
- [ ] Color palette includes HEX and RGB values
- [ ] Typography specifications are detailed (family, weight, size, line height)
- [ ] Tables are properly formatted and aligned
- [ ] Accessibility requirements are documented
- [ ] Version number and date are included
- [ ] Resources section links are provided (even if placeholder)
- [ ] Changelog is started with version 1.0
- [ ] PDF is professionally formatted
- [ ] Document is ready for team distribution

## Resources

This skill uses the following bundled resources:

### assets/template.pdf
The base template PDF that demonstrates the professional structure and formatting that all generated style guides should follow. This file serves as a reference for structure, section organization, and formatting standards.

### scripts/analyze_website.py
Python script to extract design system information from websites, including colors, typography, and component patterns. Can be used to automatically gather design specifications from live URLs.

### references/design_system_examples.md
Reference document containing examples of well-structured design systems and style guides from leading companies. Use this for inspiration on content organization and presentation standards.

## [Additional Markdown]

### design_system_examples.md

# Design System Examples & Best Practices

This reference document provides examples of well-structured design systems and style guides from leading companies, along with best practices for organizing and presenting design system documentation.

## Industry-Leading Design Systems

### 1. Material Design (Google)
**Structure Highlights:**
- Clear hierarchy: Foundation → Styles → Components → Patterns
- Comprehensive component documentation with interactive examples
- Accessibility guidelines integrated throughout
- Design tokens for colors, spacing, and typography
- Multiple platform implementations (Web, Android, iOS)

**Key Sections:**
- Design principles
- Color system with semantic naming
- Typography scale
- Motion guidelines
- Component library with states and variants
- Layout grid system
- Accessibility standards

### 2. Human Interface Guidelines (Apple)
**Structure Highlights:**
- Platform-specific guidelines (iOS, macOS, watchOS, tvOS)
- Strong focus on user experience principles
- Detailed interaction patterns
- System components with usage guidelines
- Accessibility as first-class concern

**Key Sections:**
- Foundations (Color, Typography, Layout)
- Technologies integration
- Inputs (Gestures, Buttons, Controls)
- Visual design elements
- Platform-specific conventions

### 3. Atlassian Design System
**Structure Highlights:**
- Component-first organization
- Living documentation with code examples
- Design tokens for theming
- Contribution guidelines for teams
- Comprehensive accessibility documentation

**Key Sections:**
- Foundations (Brand, Color, Typography, Layout)
- Components (organized by function)
- Patterns (common solutions)
- Content guidelines
- Resources and tools

### 4. IBM Carbon Design System
**Structure Highlights:**
- Clear separation of design and code documentation
- Comprehensive theming system
- Data visualization guidelines
- Motion and animation principles
- Multiple framework support

**Key Sections:**
- Design principles
- Visual foundations
- Components
- Patterns
- Data visualization
- Content guidelines

## Essential Style Guide Components

### Must-Have Sections

#### 1. Brand Foundations
- Mission and vision statements
- Brand values and personality
- Design principles (4-6 core principles)
- Target audience definition

#### 2. Visual Identity
- Logo specifications and usage rules
- Color palette with accessibility ratings
- Typography system (headings, body, special uses)
- Iconography guidelines
- Imagery and photography style

#### 3. UI Components
- Buttons (all states and variants)
- Form elements (inputs, selects, checkboxes, radio buttons)
- Navigation components
- Cards and containers
- Modals and dialogs
- Alerts and notifications
- Tables and data display
- Loading states and progress indicators

#### 4. Layout & Spacing
- Grid system specifications
- Responsive breakpoints
- Spacing scale (base unit methodology)
- Container and content widths
- Safe zones and padding

#### 5. Content Guidelines
- Voice and tone
- Writing style
- Grammar and mechanics
- Terminology and vocabulary
- Localization considerations

#### 6. Accessibility
- WCAG compliance level
- Color contrast requirements
- Keyboard navigation standards
- Screen reader support
- Focus management
- Alternative text guidelines

### Recommended Sections

#### 7. Motion & Animation
- Animation principles
- Duration and easing standards
- Transition patterns
- Loading animations
- Micro-interactions

#### 8. Data Visualization
- Chart types and usage
- Color application in charts
- Label and legend standards
- Responsive data display

#### 9. Implementation
- Code standards
- Framework-specific guidelines
- Performance considerations
- Browser support matrix

#### 10. Governance
- Contribution guidelines
- Review and approval process
- Version control strategy
- Deprecation policy

## Component Documentation Best Practices

### Anatomy of Good Component Documentation

Each UI component should include:

1. **Overview**
   - Brief description of the component
   - When to use (and when not to use)
   - Related components

2. **Visual Examples**
   - Default state
   - All interactive states (hover, focus, active, disabled)
   - Size variants (small, medium, large)
   - Style variants (primary, secondary, tertiary)

3. **Specifications**
   - Dimensions and spacing
   - Typography details
   - Color usage
   - Border and shadow values
   - Icon sizing and positioning

4. **Usage Guidelines**
   - Best practices
   - Common mistakes to avoid
   - Content guidelines (character limits, etc.)
   - Accessibility requirements

5. **Code Examples**
   - HTML structure
   - CSS classes
   - JavaScript behavior (if applicable)
   - Framework-specific implementations

### Example: Button Component Documentation

**Overview:**
Buttons trigger actions or navigate users to different pages. Use buttons for important actions that require user interaction.

**Variants:**
- Primary: Main call-to-action
- Secondary: Supporting actions
- Tertiary: Subtle actions
- Destructive: Delete or remove actions

**States:**
- Default
- Hover
- Focus
- Active
- Disabled
- Loading

**Specifications:**
| Property | Value |
|----------|-------|
| Height | 40px |
| Padding | 12px 24px |
| Border Radius | 4px |
| Font Size | 16px |
| Font Weight | 600 |
| Line Height | 1.5 |

**Accessibility:**
- Minimum touch target: 44x44px
- Keyboard accessible via Tab
- Focus indicator visible
- Descriptive text (avoid "Click here")
- ARIA labels for icon-only buttons

## Color System Best Practices

### Semantic Color Naming

Instead of literal names, use semantic naming:

**Good:**
- `color-primary`
- `color-text-body`
- `color-background-elevated`
- `color-border-interactive`
- `color-status-success`

**Avoid:**
- `blue-500`
- `dark-gray`
- `light-background`

### Color Palette Organization

**Base Colors:**
- Primary brand color (1-2 shades)
- Secondary brand color (optional)
- Neutral grays (5-7 shades)

**Semantic Colors:**
- Success (green)
- Warning (yellow/orange)
- Error (red)
- Info (blue)

**Application Colors:**
- Text colors (primary, secondary, disabled)
- Background colors (default, elevated, overlay)
- Border colors (default, hover, focus)
- Interactive colors (link, hover, active)

### Accessibility Requirements

Document contrast ratios for all color combinations:
- Normal text: minimum 4.5:1
- Large text (18pt+): minimum 3:1
- UI components: minimum 3:1

## Typography System Best Practices

### Type Scale

Use a modular scale for consistency:
- Scale ratio: 1.250 (Major Third) or 1.333 (Perfect Fourth)
- Base size: 16px
- Scale: 12px, 14px, 16px, 20px, 24px, 30px, 36px, 48px

### Font Loading Strategy

Document how fonts should be loaded:
- System fonts vs. web fonts
- Font loading approach (FOUT, FOIT, FOFT)
- Fallback font stack
- Variable font usage (if applicable)

### Responsive Typography

Specify how typography scales:
- Fluid typography (CSS clamp)
- Breakpoint-based sizing
- Line length considerations (45-75 characters optimal)

## Layout & Spacing Best Practices

### 8-Point Grid System

Use multiples of 8 for spacing:
- 4px: Minimal spacing (between closely related elements)
- 8px: Default spacing
- 16px: Section spacing
- 24px: Component spacing
- 32px: Large spacing
- 48px: Section breaks
- 64px: Major section breaks

### Responsive Grid

Document grid behavior:
- Column count per breakpoint
- Gutter width
- Margin width
- Content max-width
- Grid nesting rules

## Versioning & Changelog Best Practices

### Semantic Versioning

Use semantic versioning for design systems:
- Major (1.0.0): Breaking changes
- Minor (1.1.0): New features, backward compatible
- Patch (1.1.1): Bug fixes

### Changelog Format

Document all changes:
```markdown
## Version 1.2.0 - 2024-01-15

### Added
- New toast notification component
- Dark mode support for all components

### Changed
- Updated button focus states for better accessibility
- Refined color palette with improved contrast ratios

### Deprecated
- Old modal component (use Dialog instead)

### Fixed
- Input field placeholder text color contrast
- Card shadow rendering on mobile devices
```

## Documentation Format Best Practices

### Writing Style

- Use active voice
- Be concise and specific
- Include examples
- Explain the "why" not just the "what"
- Provide do's and don'ts
- Consider international audiences

### Visual Documentation

- Include screenshots or mockups
- Show before/after comparisons
- Illustrate spacing with visual markers
- Display color swatches with values
- Demonstrate responsive behavior

### Code Examples

- Syntax highlight code blocks
- Show complete, working examples
- Include comments for clarity
- Provide copy button for easy use
- Support multiple frameworks when relevant

## Tools & Resources

### Design Tools
- Figma (collaborative design, components, design tokens)
- Sketch (Mac-based design tool)
- Adobe XD (design and prototyping)

### Documentation Platforms
- Storybook (component documentation)
- Zeroheight (design system documentation)
- Notion (knowledge management)
- GitBook (technical documentation)

### Design Token Management
- Style Dictionary (token transformation)
- Theo (design token tooling)
- Design Tokens Community Group format

### Testing & Validation
- Chromatic (visual regression testing)
- Axe DevTools (accessibility testing)
- Contrast checker tools
- Typography tester tools

## Common Pitfalls to Avoid

1. **Over-specification:** Don't document every pixel. Focus on principles and key measurements.

2. **Under-maintenance:** Keep documentation current. Outdated docs are worse than no docs.

3. **Ignoring accessibility:** Build accessibility in from the start, not as an afterthought.

4. **Poor organization:** Use clear hierarchy and navigation. Make content easy to find.

5. **No governance:** Establish who maintains the system and how changes are proposed.

6. **Platform-specific only:** Consider cross-platform needs if relevant.

7. **Missing context:** Always explain why, not just what and how.

8. **No examples:** Show, don't just tell. Include visual and code examples.

9. **Inconsistent naming:** Use consistent terminology throughout the system.

10. **Forgetting users:** Design documentation for your actual users (designers and developers).

## Further Reading

- **"Design Systems" by Alla Kholmatova** - Comprehensive guide to creating design systems
- **"Atomic Design" by Brad Frost** - Methodology for creating design systems
- **Material Design Documentation** - Google's comprehensive design system
- **Inclusive Components by Heydon Pickering** - Accessible component patterns
- **Design Systems Repo** - Collection of design system examples and resources


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomstools11",
  "slug": "style-guide-generator",
  "displayName": "Style Guide Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769384186494,
    "commit": "https://github.com/clawdbot/skills/commit/9df98a25a705b70c238652e3b5f1e5061a5645e1"
  },
  "history": []
}
```

