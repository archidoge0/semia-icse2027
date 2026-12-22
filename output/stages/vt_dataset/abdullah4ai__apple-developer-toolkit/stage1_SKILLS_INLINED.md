---
name: apple-developer-toolkit
description: "All-in-one Apple developer skill with three integrated tools shipped as a single unified binary. (1) Documentation search across Apple frameworks, symbols, and 1,267 WWDC sessions from 2014-2025. No credentials needed. (2) App Store Connect CLI with 120+ commands covering builds (find/wait/upload), TestFlight, pre-submission validate, submissions, signing, subscriptions (family-sharable), IAP, analytics, Xcode Cloud, metadata workflows, release pipeline dashboard, insights, win-back offers, promoted purchases, product pages, nominations, accessibility declarations, pre-orders, pricing filters, localizations update, diff, webhooks with local receiver, workflow automation, and more. Requires App Store Connect API key. (3) Multi-platform app builder (iOS/watchOS/tvOS/iPad/macOS/visionOS) that generates complete Swift/SwiftUI apps from natural language with auto-fix, simulator launch, interactive chat mode, and open-in-Xcode. Requires an LLM API key and Xcode. Includes 38 iOS development rules and 12 SwiftUI best practice guides for Liquid Glass, navigation, state management, and modern APIs. All three tools ship as one binary (appledev). USE WHEN: Apple API docs, App Store Connect management, WWDC lookup, or building iOS/watchOS/tvOS/macOS/visionOS apps from scratch. DON'T USE WHEN: non-Apple platforms or general coding."
metadata:
  {
    "openclaw":
      {
        "emoji": "🍎",
        "requires":
          {
            "bins": ["node"],
            "anyBins": ["appledev"],
          },
        "install":
          [
            {
              "id": "appledev",
              "kind": "brew",
              "tap": "Abdullah4AI/tap",
              "formula": "appledev",
              "bins": ["appledev"],
              "label": "Apple Developer Toolkit - unified binary (Homebrew)",
            },
          ],
        "env":
          {
            "optional":
              [
                {
                  "name": "APPSTORE_KEY_ID",
                  "description": "App Store Connect API Key ID. Required only for App Store Connect features. Get from https://appstoreconnect.apple.com/access/integrations/api",
                },
                {
                  "name": "APPSTORE_ISSUER_ID",
                  "description": "App Store Connect API Issuer ID. Required only for App Store Connect features.",
                },
                {
                  "name": "APPSTORE_PRIVATE_KEY_PATH",
                  "description": "Path to App Store Connect API .p8 private key file. Required only for App Store Connect features. Alternative: use APPSTORE_PRIVATE_KEY or APPSTORE_PRIVATE_KEY_B64.",
                },
                {
                  "name": "LLM_API_KEY",
                  "description": "LLM API key for code generation. Required only for iOS App Builder. Supports multiple AI backends.",
                },
              ],
          },
      },
  }
---

# Apple Developer Toolkit

Three tools in one binary. Each part works independently with different credential requirements.

## Architecture

Ships as a single unified binary `appledev` with multi-call support:

```
appledev build ...    # iOS app builder (SwiftShip)
appledev store ...    # App Store Connect CLI
appledev b ...        # Short alias
appledev s ...        # Short alias
```

One binary, three tools, zero duplication.

## Credential Requirements by Feature

| Feature | Credentials Needed | Works Without Setup |
|---------|-------------------|-------------------|
| Documentation Search (Part 1) | None | Yes |
| App Store Connect (Part 2) | App Store Connect API key (.p8) | No |
| iOS App Builder (Part 3) | LLM API key + Xcode | No |

## Setup

### Part 1: Documentation Search (no setup needed)

Works immediately with Node.js:

```bash
node cli.js search "NavigationStack"
```

### Part 2: App Store Connect CLI

Install via Homebrew:

```bash
brew install Abdullah4AI/tap/appledev
```

Authenticate with your App Store Connect API key:

```bash
appledev store auth login --name "MyApp" --key-id "KEY_ID" --issuer-id "ISSUER_ID" --private-key /path/to/AuthKey.p8
```

Or set environment variables:

```bash
export APPSTORE_KEY_ID="your-key-id"
export APPSTORE_ISSUER_ID="your-issuer-id"
export APPSTORE_PRIVATE_KEY_PATH="/path/to/AuthKey.p8"
```

API keys are created at https://appstoreconnect.apple.com/access/integrations/api

### Part 3: iOS App Builder

Prerequisites: Xcode (with iOS Simulator), XcodeGen, and an LLM API key for code generation.

```bash
appledev build setup    # Checks and installs prerequisites
```

### Build from source

```bash
bash scripts/setup.sh
```

## Part 1: Documentation Search

```bash
node cli.js search "NavigationStack"
node cli.js symbols "UIView"
node cli.js doc "/documentation/swiftui/navigationstack"
node cli.js overview "SwiftUI"
node cli.js samples "SwiftUI"
node cli.js wwdc-search "concurrency"
node cli.js wwdc-year 2025
node cli.js wwdc-topic "swiftui-ui-frameworks"
```

## Part 2: App Store Connect

Full reference: [references/app-store-connect.md](references/app-store-connect.md)

| Task | Command |
|------|---------|
| List apps | `appledev store apps` |
| Upload build | `appledev store builds upload --app "APP_ID" --ipa "app.ipa" --wait` |
| Find build by number | `appledev store builds find --app "APP_ID" --build-number "42"` |
| Wait for build processing | `appledev store builds wait --build "BUILD_ID"` |
| Publish TestFlight | `appledev store publish testflight --app "APP_ID" --ipa "app.ipa" --group "Beta" --wait` |
| Submit App Store | `appledev store publish appstore --app "APP_ID" --ipa "app.ipa" --submit --confirm --wait` |
| Pre-submission validation | `appledev store validate --app "APP_ID" --version-id "VERSION_ID"` |
| List certificates | `appledev store certificates list` |
| Reviews | `appledev store reviews --app "APP_ID" --output table` |
| Update localizations | `appledev store localizations update --app "APP_ID" --locale "en-US" --name "My App"` |
| Sales report | `appledev store analytics sales --vendor "VENDOR" --type SALES --subtype SUMMARY --frequency DAILY --date "2024-01-20"` |
| Xcode Cloud | `appledev store xcode-cloud run --app "APP_ID" --workflow "CI" --branch "main" --wait` |
| Notarize | `appledev store notarization submit --file ./MyApp.zip --wait` |
| Status dashboard | `appledev store status --app "APP_ID" --output table` |
| Weekly insights | `appledev store insights weekly --app "APP_ID" --source analytics` |
| Metadata pull | `appledev store metadata pull --app "APP_ID" --version "1.2.3" --dir ./metadata` |
| Release notes | `appledev store release-notes generate --since-tag "v1.2.2"` |
| Diff localizations | `appledev store diff localizations --app "APP_ID" --path ./metadata` |
| Nominations | `appledev store nominations create --app "APP_ID" --name "Launch"` |
| Price point filter | `appledev store pricing price-points --app "APP_ID" --price 0.99` |
| IAP (family sharable) | `appledev store iap create --app "APP_ID" --family-sharable` |
| Subscription (family sharable) | `appledev store subscriptions create --app "APP_ID" --family-sharable` |

### Environment Variables

All environment variables are optional. They override flags when set.

| Variable | Description |
|----------|-------------|
| `APPSTORE_KEY_ID` | API Key ID |
| `APPSTORE_ISSUER_ID` | API Issuer ID |
| `APPSTORE_PRIVATE_KEY_PATH` | Path to .p8 key file |
| `APPSTORE_PRIVATE_KEY` | Raw private key string |
| `APPSTORE_PRIVATE_KEY_B64` | Base64-encoded private key |
| `APPSTORE_APP_ID` | Default app ID |
| `APPSTORE_PROFILE` | Default auth profile |
| `APPSTORE_DEBUG` | Enable debug output |
| `APPSTORE_TIMEOUT` | Request timeout |
| `APPSTORE_BYPASS_KEYCHAIN` | Skip system keychain |

## Part 3: Multi-Platform App Builder

Supports iOS, watchOS, tvOS, and iPad. Generates complete Swift/SwiftUI apps from natural language with AI-powered code generation.

```bash
appledev build                     # Interactive mode
appledev build setup               # Install prerequisites (Xcode, XcodeGen, AI backend)
appledev build fix                 # Auto-fix build errors
appledev build run                 # Build and launch in simulator
appledev build open                # Open project in Xcode
appledev build chat                # Interactive chat mode (edit/ask questions)
appledev build info                # Show project status
appledev build usage               # Token usage and cost
```

### Supported Platforms

| Platform | Status |
|----------|--------|
| iOS | Full support |
| iPad | Full support |
| macOS | Supported |
| watchOS | Supported |
| tvOS | Supported |
| visionOS | Supported |

### How it works

```
describe > analyze > plan > build > fix > run
```

1. **Analyze** - Extracts app name, features, core flow, target platform from description
2. **Plan** - Produces file-level build plan: data models, navigation, design
3. **Build** - Generates Swift source files, project.yml, asset catalog
4. **Fix** - Compiles and auto-repairs until build succeeds
5. **Run** - Boots Simulator and launches the app

### Interactive commands

| Command | Description |
|---------|-------------|
| `/run` | Build and launch in simulator |
| `/fix` | Auto-fix compilation errors |
| `/open` | Open project in Xcode |
| `/ask [question]` | Ask a question about the project |
| `/model [name]` | Switch model (sonnet, opus, haiku) |
| `/info` | Show project info |
| `/usage` | Token usage and cost |

## References

| Reference | Content |
|-----------|---------|
| [references/app-store-connect.md](references/app-store-connect.md) | Complete App Store Connect CLI commands |
| [references/ios-rules/](references/ios-rules/) | 38 iOS development rules |
| [references/swiftui-guides/](references/swiftui-guides/) | 12 SwiftUI best practice guides |
| [references/ios-app-builder-prompts.md](references/ios-app-builder-prompts.md) | System prompts for app building |

### iOS Rules (38 files)

accessibility, app_clips, app_review, apple_translation, biometrics, camera, charts, color_contrast, components, dark_mode, design-system, feedback_states, file-structure, forbidden-patterns, foundation_models, gestures, haptics, healthkit, live_activities, localization, maps, mvvm-architecture, navigation-patterns, notification_service, notifications, safari_extension, share_extension, siri_intents, spacing_layout, speech, storage-patterns, swift-conventions, timers, typography, view-composition, view_complexity, website_links, widgets

### SwiftUI Guides (12 files)

animations, forms-and-input, layout, liquid-glass, list-patterns, media, modern-apis, navigation, performance, scroll-patterns, state-management, text-formatting

## [Additional Markdown]

### README.md

# Apple Developer Toolkit

All-in-one Apple developer skill: documentation search, WWDC videos, App Store Connect management, and autonomous iOS app builder.

## Install

```bash
brew tap Abdullah4AI/tap
brew install appstore swiftship
```

Or via npx:

```bash
npx skills add Abdullah4AI/apple-developer-toolkit
```

ClawHub:

```bash
clawhub install apple-developer-toolkit
```

## What's Inside

### 1. Documentation Search

Search Apple Developer Documentation and 1,267 WWDC sessions (2014-2025) locally indexed.

```bash
node cli.js search "NavigationStack"
node cli.js symbols "UIView"
node cli.js doc "/documentation/swiftui/navigationstack"
node cli.js overview "SwiftUI"
node cli.js samples "SwiftUI"
node cli.js wwdc-search "concurrency"
node cli.js wwdc-year 2025
node cli.js wwdc-topic "swiftui-ui-frameworks"
```

### 2. App Store Connect (`appstore`)

80+ commands covering the entire App Store Connect API.

```bash
appstore auth login --name "MyApp" --key-id "KEY_ID" --issuer-id "ISSUER_ID" --private-key /path/to/AuthKey.p8
```

#### Apps & Versions
```bash
appstore apps                                    # List all apps
appstore versions --app "APP_ID"                 # List versions
appstore app-info --app "APP_ID"                 # App metadata
appstore localizations --app "APP_ID"            # Localization metadata
appstore screenshots upload --app "APP_ID" ...   # Upload screenshots
```

#### TestFlight & Builds
```bash
appstore builds upload --app "APP_ID" --ipa "app.ipa" --wait
appstore publish testflight --app "APP_ID" --ipa "app.ipa" --group "Beta" --wait
appstore testflight groups --app "APP_ID"
appstore feedback --app "APP_ID"
appstore crashes --app "APP_ID"
```

#### App Store Submission
```bash
appstore publish appstore --app "APP_ID" --ipa "app.ipa" --submit --confirm --wait
appstore submit --app "APP_ID"
appstore validate --app "APP_ID" --version-id "VER_ID" --strict
appstore review --app "APP_ID"
```

#### Signing & Certificates
```bash
appstore certificates list
appstore profiles list
appstore bundle-ids list
appstore signing create --app "APP_ID"
```

#### Monetization
```bash
appstore subscriptions list --app "APP_ID"
appstore iap list --app "APP_ID"
appstore offer-codes create --subscription "SUB_ID"
appstore pricing schedule get --app "APP_ID"
```

#### Analytics & Finance
```bash
appstore analytics sales --vendor "VENDOR" --type SALES --subtype SUMMARY --frequency DAILY --date "2024-01-20"
appstore finance reports --vendor "VENDOR"
appstore reviews --app "APP_ID" --output table
appstore insights weekly --app "APP_ID"
```

#### Automation
```bash
appstore xcode-cloud run --app "APP_ID" --workflow "CI" --branch "main" --wait
appstore notarization submit --file ./MyApp.zip --wait
appstore webhooks list
appstore workflow run --file .appstore/workflow.json
appstore migrate from-fastlane --app "APP_ID"
```

#### Full Command List

| Category | Commands |
|----------|----------|
| Getting Started | auth, doctor, init, docs |
| Apps | apps, app-setup, app-tags, app-info, app-infos, versions, localizations, screenshots, video-previews |
| TestFlight | testflight, builds, build-bundles, pre-release-versions, build-localizations, beta-app-localizations, sandbox |
| Review & Release | review, reviews, submit, validate, publish |
| Signing | signing, bundle-ids, certificates, profiles, merchant-ids, pass-type-ids, notarization |
| Monetization | iap, subscriptions, offer-codes, win-back-offers, promoted-purchases, app-events, pricing, pre-orders |
| Analytics | analytics, insights, finance, performance, feedback, crashes |
| Automation | xcode-cloud, webhooks, notify, migrate, workflow, metadata, diff |
| Team | account, users, actors, devices |
| Other | categories, age-rating, accessibility, encryption, eula, agreements, app-clips, game-center, background-assets, product-pages, routing-coverage, nominations, marketplace, alternative-distribution, android-ios-mapping |

### 3. iOS App Builder (`swiftship`)

Build complete iOS apps from natural language descriptions. Powered by AI code generation.

```bash
swiftship                        # Interactive mode - describe your app
swiftship chat                   # Chat mode for editing existing apps
swiftship setup                  # Install prerequisites (Xcode, XcodeGen)
swiftship fix                    # Auto-fix build errors
swiftship run                    # Build and launch in simulator
swiftship open                   # Open project in Xcode
swiftship info                   # Show project status
swiftship usage                  # Token usage and cost
swiftship --model opus           # Use a specific model
```

#### How It Works

```
describe → analyze → plan → build → fix → run
```

1. **Analyze** - Extracts app name, features, core flow from your description
2. **Plan** - Produces file-level build plan with data models, navigation, and design system
3. **Build** - Generates Swift source files, project.yml, and asset catalog
4. **Fix** - Compiles and auto-repairs until build succeeds
5. **Run** - Boots iOS Simulator and launches the app

#### Interactive Commands

| Command | Description |
|---------|-------------|
| `/run` | Build and launch in simulator |
| `/fix` | Auto-fix compilation errors |
| `/open` | Open project in Xcode |
| `/model [name]` | Switch model (sonnet, opus, haiku) |
| `/info` | Show project info |
| `/usage` | Token usage and cost |

## Reference Files

This skill includes 50+ reference files for AI agents:

| Reference | Content |
|-----------|---------|
| `references/app-store-connect.md` | Complete App Store Connect CLI reference |
| `references/ios-rules/` | 38 iOS development rules |
| `references/swiftui-guides/` | 12 SwiftUI best practice guides |
| `references/ios-app-builder-prompts.md` | System prompts for app building |

### iOS Rules (38)

accessibility, app_clips, app_review, apple_translation, biometrics, camera, charts, color_contrast, components, dark_mode, design-system, feedback_states, file-structure, forbidden-patterns, foundation_models, gestures, haptics, healthkit, live_activities, localization, maps, mvvm-architecture, navigation-patterns, notification_service, notifications, safari_extension, share_extension, siri_intents, spacing_layout, speech, storage-patterns, swift-conventions, timers, typography, view-composition, view_complexity, website_links, widgets

### SwiftUI Guides (12)

animations, forms-and-input, layout, liquid-glass, list-patterns, media, modern-apis, navigation, performance, scroll-patterns, state-management, text-formatting

## Requirements

- **Node.js** v18+ (documentation search)
- **Xcode** (iOS app building)
- **Homebrew** (binary installation)

## License

MIT

### references/app-store-connect.md

# App Store Connect CLI Reference

Complete reference for managing App Store Connect via the CLI tool.

## Installation

```bash
bash scripts/setup.sh
```

## Authentication

```bash
# Register API key
appstore auth login \
  --name "MyApp" \
  --key-id "ABC123" \
  --issuer-id "DEF456" \
  --private-key /path/to/AuthKey.p8

# With network validation
appstore auth login --network --name "MyApp" --key-id "ABC123" --issuer-id "DEF456" --private-key /path/to/AuthKey.p8

# Skip validation (CI)
appstore auth login --skip-validation --name "MyApp" --key-id "ABC123" --issuer-id "DEF456" --private-key /path/to/AuthKey.p8

# Switch profiles
appstore auth switch --name "ClientApp"

# Use profile for single command
appstore --profile "ClientApp" apps list

# Check auth status
appstore auth status
appstore auth status --verbose --validate

# Diagnose auth issues
appstore auth doctor
appstore auth doctor --fix --confirm

# Logout
appstore auth logout
appstore auth logout --all
appstore auth logout --name "MyApp"

# Init config
appstore auth init
appstore auth init --local
appstore auth init --open
```

### Environment Variables

| Variable | Purpose |
|----------|---------|
| `ASC_KEY_ID` | API key ID |
| `ASC_ISSUER_ID` | Issuer ID |
| `ASC_PRIVATE_KEY_PATH` | Path to .p8 key |
| `ASC_PRIVATE_KEY` | Raw key content |
| `ASC_PRIVATE_KEY_B64` | Base64 key content |
| `ASC_CONFIG_PATH` | Path to config.json |
| `ASC_PROFILE` | Default profile name |
| `ASC_APP_ID` | Default app ID |
| `ASC_VENDOR_NUMBER` | For sales/finance reports |
| `ASC_TIMEOUT` | Request timeout (e.g. 90s, 2m) |
| `ASC_DEFAULT_OUTPUT` | Default output format |
| `ASC_DEBUG` | Debug logging (1 or api) |

## Getting Started

```bash
# Initialize asc helper docs in current repo
appstore init
appstore init --path ./ASC.md
appstore init --force --link=false

# Access embedded documentation
appstore docs list
appstore docs show workflows
appstore docs init
appstore docs init --path ./ASC.md --force --link=false

# Install the asc skill pack
appstore install-skills

# Diagnose auth issues
appstore doctor
```

## Global Flags

| Flag | Purpose |
|------|---------|
| `--output table` | Human-readable table |
| `--output markdown` | Markdown format |
| `--paginate` | Fetch all pages |
| `--limit N` | Results per page |
| `--sort field` | Sort (prefix `-` for desc) |
| `--pretty` | Pretty-print JSON |
| `--profile "name"` | Use specific auth profile |
| `--debug` | Debug output |
| `--api-debug` | HTTP debug logging (redacts sensitive values) |
| `--report` | Report format for CI (e.g., junit) |
| `--report-file` | Path to write CI report file |
| `--retry-log` | Enable retry logging (overrides ASC_RETRY_LOG) |
| `--strict-auth` | Fail on multi-source credential resolution |

---

## Apps

```bash
appstore apps
appstore apps --sort name
appstore apps --paginate
```

## Builds

```bash
# List builds
appstore builds list --app "APP_ID"
appstore builds list --app "APP_ID" --sort -uploadedDate --paginate

# Build details
appstore builds info --build "BUILD_ID"

# Latest build
appstore builds latest --app "APP_ID"
appstore builds latest --app "APP_ID" --version "1.0.0" --platform IOS

# Upload build
appstore builds upload --app "APP_ID" --ipa "app.ipa"
appstore builds upload --app "APP_ID" --pkg "app.pkg" --version "1.0.0" --build-number "123"
appstore builds upload --app "APP_ID" --ipa "app.ipa" --concurrency 4 --checksum --wait
appstore builds upload --app "APP_ID" --ipa "app.ipa" --test-notes "Test login" --locale "en-US" --wait
appstore builds upload --app "APP_ID" --ipa "app.ipa" --dry-run

# Expire builds
appstore builds expire --build "BUILD_ID" --confirm
appstore builds expire-all --app "APP_ID" --older-than 90d --dry-run
appstore builds expire-all --app "APP_ID" --older-than 90d --confirm

# Build groups
appstore builds add-groups --build "BUILD_ID" --group "GROUP_ID"
appstore builds remove-groups --build "BUILD_ID" --group "GROUP_ID" --confirm

# Build testers
appstore builds individual-testers list --build "BUILD_ID"
appstore builds individual-testers add --build "BUILD_ID" --tester "TESTER_ID"
appstore builds individual-testers remove --build "BUILD_ID" --tester "TESTER_ID"

# Test notes
appstore builds test-notes list --build "BUILD_ID"
appstore builds test-notes create --build "BUILD_ID" --locale "en-US" --whats-new "Test the new login"
appstore builds test-notes update --id "LOC_ID" --whats-new "Updated notes"
appstore builds test-notes delete --id "LOC_ID" --confirm

# Build metrics
appstore builds metrics beta-usages --build "BUILD_ID"

# Upload management
appstore builds uploads list --app "APP_ID"
appstore builds uploads get --id "UPLOAD_ID"
appstore builds uploads delete --id "UPLOAD_ID" --confirm

# Build relationships
appstore builds app get --build "BUILD_ID"
appstore builds pre-release-version get --build "BUILD_ID"
appstore builds icons list --build "BUILD_ID"
```

## TestFlight

```bash
# Feedback
appstore feedback --app "APP_ID"
appstore feedback --app "APP_ID" --device-model "iPhone15,3" --os-version "17.2"
appstore feedback --app "APP_ID" --app-platform IOS --paginate

# Crashes
appstore crashes --app "APP_ID" --output table
appstore crashes --app "APP_ID" --sort -createdDate --limit 5 --paginate

# TestFlight apps
appstore testflight apps list
appstore testflight apps get --app "APP_ID"

# Sync config to YAML
appstore testflight sync pull --app "APP_ID" --output "./testflight.yaml"
appstore testflight sync pull --app "APP_ID" --output "./testflight.yaml" --include-builds --include-testers

# Review and submission
appstore testflight review get --app "APP_ID"
appstore testflight review submit --build "BUILD_ID" --confirm

# Beta details
appstore testflight beta-details get --build "BUILD_ID"
appstore testflight beta-details update --id "DETAIL_ID" --auto-notify

# Beta license agreements
appstore testflight beta-license-agreements list --app "APP_ID"
appstore testflight beta-license-agreements update --id "ID" --agreement-text "New terms"

# Beta notifications
appstore testflight beta-notifications create --build "BUILD_ID"

# Metrics
appstore testflight metrics public-link --group "GROUP_ID"
appstore testflight metrics beta-tester-usages --app "APP_ID"
```

## Beta Groups

```bash
appstore testflight beta-groups list --app "APP_ID"
appstore testflight beta-groups list --app "APP_ID" --internal
appstore testflight beta-groups list --app "APP_ID" --external --paginate
appstore testflight beta-groups create --app "APP_ID" --name "Beta Testers"
appstore testflight beta-groups create --app "APP_ID" --name "Internal" --internal
appstore testflight beta-groups get --id "GROUP_ID"
appstore testflight beta-groups update --id "GROUP_ID" --name "New Name"
appstore testflight beta-groups update --id "GROUP_ID" --public-link-enabled --feedback-enabled
appstore testflight beta-groups delete --id "GROUP_ID" --confirm
appstore testflight beta-groups add-testers --group "GROUP_ID" --tester "TESTER_ID"
appstore testflight beta-groups remove-testers --group "GROUP_ID" --tester "TESTER_ID"
appstore testflight beta-groups app get --group-id "GROUP_ID"
```

## Beta Testers

```bash
appstore testflight beta-testers list --app "APP_ID"
appstore testflight beta-testers list --app "APP_ID" --build "BUILD_ID"
appstore testflight beta-testers list --app "APP_ID" --group "Beta" --paginate
appstore testflight beta-testers get --id "TESTER_ID"
appstore testflight beta-testers add --app "APP_ID" --email "t@test.com" --group "Beta"
appstore testflight beta-testers remove --app "APP_ID" --email "t@test.com"
appstore testflight beta-testers invite --app "APP_ID" --email "t@test.com"
appstore testflight beta-testers add-groups --id "TESTER_ID" --group "GROUP_ID"
appstore testflight beta-testers remove-groups --id "TESTER_ID" --group "GROUP_ID"
appstore testflight beta-testers add-builds --id "TESTER_ID" --build "BUILD_ID"
appstore testflight beta-testers remove-builds --id "TESTER_ID" --build "BUILD_ID" --confirm
appstore testflight beta-testers metrics --tester-id "TESTER_ID" --app "APP_ID"
```

## Devices

```bash
appstore devices list
appstore devices list --platform IOS --status ENABLED --udid "UDID1,UDID2"
appstore devices list --name "My iPhone" --paginate
appstore devices get --id "DEVICE_ID"
appstore devices register --name "My iPhone" --udid "UDID" --platform IOS
appstore devices register --name "My Mac" --udid-from-system --platform MAC_OS
appstore devices update --id "DEVICE_ID" --name "New Name"
appstore devices update --id "DEVICE_ID" --status DISABLED
appstore devices local-udid
```

## Reviews

```bash
appstore reviews --app "APP_ID"
appstore reviews --app "APP_ID" --stars 1 --output table
appstore reviews --app "APP_ID" --territory US --sort -createdDate --paginate
appstore reviews get --id "REVIEW_ID"
appstore reviews ratings --app "APP_ID"
appstore reviews summarizations --app "APP_ID" --platform IOS --territory USA
appstore reviews respond --review-id "REVIEW_ID" --response "Thanks!"
appstore reviews response get --id "RESPONSE_ID"
appstore reviews response for-review --review-id "REVIEW_ID"
appstore reviews response delete --id "RESPONSE_ID" --confirm
```

## App Tags

```bash
appstore app-tags list --app "APP_ID"
appstore app-tags list --app "APP_ID" --visible-in-app-store true --sort -name
appstore app-tags get --app "APP_ID" --id "TAG_ID"
appstore app-tags update --id "TAG_ID" --visible-in-app-store=false --confirm
appstore app-tags territories --id "TAG_ID" --fields currency
appstore app-tags list --app "APP_ID" --paginate
```

## App Events

```bash
appstore app-events list --app "APP_ID"
appstore app-events localizations list --event-id "EVENT_ID"
appstore app-events localizations screenshots list --localization-id "LOC_ID"
appstore app-events localizations video-clips list --localization-id "LOC_ID"
```

## Alternative Distribution

```bash
appstore alternative-distribution domains list
appstore alternative-distribution domains create --domain "example.com" --reference-name "Example"
appstore alternative-distribution domains delete --domain-id "ID" --confirm
appstore alternative-distribution keys list
appstore alternative-distribution keys create --app "APP_ID" --public-key-path "./key.pem"
appstore alternative-distribution keys app --app "APP_ID"
appstore alternative-distribution packages create --app-store-version-id "VERSION_ID"
appstore alternative-distribution packages get --package-id "PKG_ID"
appstore alternative-distribution packages versions list --package-id "PKG_ID"
```

## Analytics & Sales

```bash
# Sales reports
appstore analytics sales --vendor "VENDOR" --type SALES --subtype SUMMARY --frequency DAILY --date "2024-01-20"
appstore analytics sales --vendor "VENDOR" --type SALES --subtype SUMMARY --frequency DAILY --date "2024-01-20" --decompress

# Analytics requests
appstore analytics request --app "APP_ID" --access-type ONGOING
appstore analytics requests --app "APP_ID" --paginate

# Get reports
appstore analytics get --request-id "REQ_ID"
appstore analytics get --request-id "REQ_ID" --date "2024-01-20"
appstore analytics get --request-id "REQ_ID" --include-segments

# Download
appstore analytics download --request-id "REQ_ID" --instance-id "INSTANCE_ID"
```

## Finance Reports

```bash
appstore finance reports --vendor "VENDOR" --report-type FINANCIAL --region "ZZ" --date "2025-12"
appstore finance reports --vendor "VENDOR" --report-type FINANCE_DETAIL --region "Z1" --date "2025-12" --decompress
appstore finance regions --output table
```

## Sandbox Testers

```bash
appstore sandbox list
appstore sandbox list --email "tester@test.com" --territory "USA" --paginate
appstore sandbox get --id "ID"
appstore sandbox get --email "tester@test.com"
appstore sandbox update --id "ID" --territory "USA"
appstore sandbox update --email "tester@test.com" --interrupt-purchases
appstore sandbox clear-history --id "ID" --confirm
```

## Xcode Cloud

```bash
# Workflows
appstore xcode-cloud workflows --app "APP_ID" --paginate
appstore xcode-cloud build-runs --workflow-id "WORKFLOW_ID" --paginate

# Trigger builds
appstore xcode-cloud run --app "APP_ID" --workflow "CI Build" --branch "main"
appstore xcode-cloud run --workflow-id "WORKFLOW_ID" --git-reference-id "REF_ID"
appstore xcode-cloud run --app "APP_ID" --workflow "Deploy" --branch "release/1.0" --wait
appstore xcode-cloud run --app "APP_ID" --workflow "CI" --branch "main" --wait --poll-interval 30s --timeout 1h

# Status
appstore xcode-cloud status --run-id "BUILD_RUN_ID" --output table
appstore xcode-cloud status --run-id "BUILD_RUN_ID" --wait

# Products
appstore xcode-cloud products --app "APP_ID"

# SCM
appstore xcode-cloud scm providers list
appstore xcode-cloud scm repositories list
appstore xcode-cloud scm repositories git-references --repo-id "REPO_ID"

# Artifacts
appstore xcode-cloud actions --run-id "BUILD_RUN_ID"
appstore xcode-cloud artifacts list --action-id "ACTION_ID"
appstore xcode-cloud artifacts download --id "ARTIFACT_ID" --path "./artifact.zip"

# Test results
appstore xcode-cloud test-results list --action-id "ACTION_ID"
appstore xcode-cloud issues list --action-id "ACTION_ID"

# Versions
appstore xcode-cloud macos-versions
appstore xcode-cloud xcode-versions
```

## Notarization

```bash
appstore notarization submit --file ./MyApp.zip
appstore notarization submit --file ./MyApp.zip --wait
appstore notarization submit --file ./MyApp.zip --wait --poll-interval 30s --timeout 1h
appstore notarization status --id "SUBMISSION_ID"
appstore notarization log --id "SUBMISSION_ID"
appstore notarization list --output table
```

## Game Center

```bash
# Achievements
appstore game-center achievements list --app "APP_ID"
appstore game-center achievements create --app "APP_ID" --reference-name "First Win" --vendor-id "com.example.firstwin" --points 10
appstore game-center achievements update --id "ID" --points 20
appstore game-center achievements delete --id "ID" --confirm
appstore game-center achievements localizations list --achievement-id "ID"
appstore game-center achievements localizations create --achievement-id "ID" --locale en-US --name "First Win" --before-earned-description "Win" --after-earned-description "Won!"
appstore game-center achievements images upload --localization-id "LOC_ID" --file "image.png"
appstore game-center achievements releases create --app "APP_ID" --achievement-id "ID"

# Leaderboards
appstore game-center leaderboards list --app "APP_ID"
appstore game-center leaderboards create --app "APP_ID" --reference-name "High Score" --vendor-id "com.example.highscore" --formatter INTEGER --sort DESC --submission-type BEST_SCORE
appstore game-center leaderboards localizations create --leaderboard-id "ID" --locale en-US --name "High Score"
appstore game-center leaderboards images upload --localization-id "LOC_ID" --file "image.png"

# Leaderboard Sets
appstore game-center leaderboard-sets list --app "APP_ID"
appstore game-center leaderboard-sets create --app "APP_ID" --reference-name "Season 1" --vendor-id "com.example.season1"
appstore game-center leaderboard-sets members set --set-id "SET_ID" --leaderboard-ids "id1,id2,id3"
```

## Signing

```bash
appstore signing fetch --bundle-id "com.example.app" --profile-type IOS_APP_STORE --output "./signing"
appstore signing fetch --bundle-id "com.example.app" --profile-type IOS_APP_DEVELOPMENT --device "DEVICE_ID" --create-missing
```

## Certificates

```bash
appstore certificates list
appstore certificates list --certificate-type "IOS_DISTRIBUTION,IOS_DEVELOPMENT" --paginate
appstore certificates get --id "CERT_ID"
appstore certificates create --certificate-type "IOS_DISTRIBUTION" --csr "./CertificateSigningRequest.certSigningRequest"
appstore certificates revoke --id "CERT_ID" --confirm
```

## Profiles

```bash
appstore profiles list
appstore profiles list --profile-type "IOS_APP_STORE,IOS_APP_DEVELOPMENT" --paginate
appstore profiles get --id "PROFILE_ID" --include "bundleId,certificates,devices"
appstore profiles create --name "My Profile" --profile-type IOS_APP_STORE --bundle "BUNDLE_ID" --certificate "CERT_ID"
appstore profiles create --name "Dev Profile" --profile-type IOS_APP_DEVELOPMENT --bundle "BUNDLE_ID" --certificate "CERT_ID" --device "DEVICE_ID1,DEVICE_ID2"
appstore profiles download --id "PROFILE_ID" --output "./profile.mobileprovision"
appstore profiles delete --id "PROFILE_ID" --confirm
```

## Bundle IDs

```bash
appstore bundle-ids list --paginate
appstore bundle-ids get --id "BUNDLE_ID"
appstore bundle-ids create --identifier "com.example.app" --name "My App" --platform IOS
appstore bundle-ids update --id "BUNDLE_ID" --name "New Name"
appstore bundle-ids delete --id "BUNDLE_ID" --confirm
appstore bundle-ids capabilities list --bundle "BUNDLE_ID"
appstore bundle-ids capabilities add --bundle "BUNDLE_ID" --capability IN_APP_PURCHASE
```

## Subscriptions

```bash
# Groups
appstore subscriptions groups list --app "APP_ID"
appstore subscriptions groups create --app "APP_ID" --reference-name "Premium"
appstore subscriptions groups update --id "GROUP_ID" --reference-name "Premium+"
appstore subscriptions groups delete --id "GROUP_ID" --confirm
appstore subscriptions groups submit --group-id "GROUP_ID" --confirm

# Group localizations
appstore subscriptions groups localizations list --group-id "GROUP_ID"
appstore subscriptions groups localizations create --group-id "GROUP_ID" --locale en-US --name "Premium"

# Subscriptions
appstore subscriptions list --group "GROUP_ID"
appstore subscriptions create --group "GROUP_ID" --ref-name "Monthly" --product-id "com.example.monthly" --subscription-period "ONE_MONTH"
appstore subscriptions get --id "SUB_ID"
appstore subscriptions update --id "SUB_ID" --ref-name "Monthly Premium"
appstore subscriptions delete --id "SUB_ID" --confirm
appstore subscriptions submit --subscription-id "SUB_ID" --confirm

# Pricing
appstore subscriptions pricing --app "APP_ID"
appstore subscriptions pricing --subscription-id "SUB_ID" --territory "USA"
appstore subscriptions prices list --id "SUB_ID"

# Availability
appstore subscriptions availability get --subscription-id "SUB_ID"
appstore subscriptions availability set --id "SUB_ID" --territory "USA,GBR,JPN"

# Offers
appstore subscriptions introductory-offers list --subscription-id "SUB_ID"
appstore subscriptions introductory-offers create --subscription-id "SUB_ID" --offer-duration "ONE_MONTH" --offer-mode "FREE_TRIAL" --number-of-periods 1
appstore subscriptions promotional-offers list --subscription-id "SUB_ID"
appstore subscriptions promotional-offers create --subscription-id "SUB_ID" --offer-code "PROMO1" --name "Holiday" --offer-duration "ONE_MONTH" --offer-mode "PAY_AS_YOU_GO" --number-of-periods 3

# Price points
appstore subscriptions price-points list --subscription-id "SUB_ID"
```

## In-App Purchases

```bash
appstore iap list --app "APP_ID" --paginate
appstore iap list --app "APP_ID" --legacy
appstore iap create --app "APP_ID" --type CONSUMABLE --ref-name "100 Coins" --product-id "com.example.coins100"
appstore iap update --id "IAP_ID" --ref-name "200 Coins"
appstore iap delete --id "IAP_ID" --confirm
appstore iap prices --app "APP_ID"
appstore iap submit --iap-id "IAP_ID" --confirm
appstore iap localizations list --iap-id "IAP_ID"
appstore iap localizations create --iap-id "IAP_ID" --locale en-US --name "100 Coins" --description "Buy 100 coins"
appstore iap availability get --iap-id "IAP_ID"
appstore iap availability set --iap-id "IAP_ID" --territories "USA,GBR,JPN"
appstore iap price-points list --iap-id "IAP_ID"
appstore iap price-schedules get --iap-id "IAP_ID"
```

## Offer Codes

```bash
appstore offer-codes list --offer-code "OFFER_CODE_ID" --paginate
appstore offer-codes get --offer-code-id "ID"
appstore offer-codes create --subscription-id "SUB_ID" --name "Holiday" --customer-eligibilities "NEW,EXISTING" --offer-eligibility "ONCE" --duration "ONE_MONTH" --offer-mode "PAY_AS_YOU_GO" --number-of-periods 3 --prices "USA:PRICE_POINT_ID"
appstore offer-codes update --offer-code-id "ID" --active false
appstore offer-codes generate --offer-code "ID" --quantity 10 --expiration-date "2026-02-01"
appstore offer-codes values --id "ID" --output "./offer-codes.txt"
appstore offer-codes custom-codes list --offer-code-id "ID"
appstore offer-codes custom-codes create --offer-code-id "ID" --custom-code "HOLIDAY2026"
```

## Performance

```bash
appstore performance metrics list --app "APP_ID"
appstore performance metrics list --app "APP_ID" --metric-type "LAUNCH,HANG" --platform IOS
appstore performance metrics get --build "BUILD_ID"
appstore performance diagnostics list --build "BUILD_ID" --diagnostic-type "DISK_WRITES,HANGS"
appstore performance diagnostics get --id "SIGNATURE_ID"
appstore performance download --app "APP_ID" --output "./metrics.json"
```

## Webhooks

```bash
appstore webhooks list --app "APP_ID"
appstore webhooks get --webhook-id "ID"
appstore webhooks create --app "APP_ID" --name "Build Notifications" --url "https://example.com/webhook" --secret "secret" --events "SUBSCRIPTION.CREATED,SUBSCRIPTION.UPDATED" --enabled true
appstore webhooks update --webhook-id "ID" --url "https://new-url.com/webhook" --enabled false
appstore webhooks delete --webhook-id "ID" --confirm
appstore webhooks deliveries --webhook-id "ID" --created-after "2025-01-01"
appstore webhooks deliveries relationships --webhook-id "ID"
appstore webhooks deliveries redeliver --delivery-id "ID"
appstore webhooks ping --webhook-id "ID"

# Local webhook receiver (testing/automation)
appstore webhooks serve --port 8787 --dir ./webhook-events
```

## Publish (End-to-End)

```bash
# TestFlight publish
appstore publish testflight --app "APP_ID" --ipa "app.ipa" --group "Beta Testers"
appstore publish testflight --app "APP_ID" --ipa "app.ipa" --group "Internal,External" --notify --wait
appstore publish testflight --app "APP_ID" --ipa "app.ipa" --group "Beta" --test-notes "Test login" --locale "en-US" --wait

# App Store publish
appstore publish appstore --app "APP_ID" --ipa "app.ipa" --submit --confirm --wait
```

## Versions

```bash
appstore versions list --app "APP_ID" --paginate
appstore versions get --version-id "VERSION_ID"
appstore versions create --app "APP_ID" --version "1.0.0"
appstore versions create --app "APP_ID" --version "2.0.0" --platform IOS --release-type MANUAL
appstore versions update --version-id "VERSION_ID" --version "1.0.1"
appstore versions delete --version-id "VERSION_ID" --confirm
appstore versions attach-build --version-id "VERSION_ID" --build "BUILD_ID"
appstore versions release --version-id "VERSION_ID" --confirm
appstore versions phased-release get --version-id "VERSION_ID"
appstore versions phased-release create --version-id "VERSION_ID"
appstore versions phased-release update --id "ID" --state PAUSED
```

## App Info

```bash
appstore app-info get --app "APP_ID"
appstore app-info get --app "APP_ID" --version "1.2.3" --platform IOS
appstore app-info get --app "APP_ID" --include "ageRatingDeclaration,territoryAgeRatings"
appstore app-info set --app "APP_ID" --locale "en-US" --whats-new "Bug fixes"
appstore app-info set --app "APP_ID" --locale "en-US" --description "My app" --keywords "app,tool" --support-url "https://example.com"
```

## App Setup

```bash
appstore app-setup info set --app "APP_ID" --primary-locale "en-US" --bundle-id "com.example.app"
appstore app-setup info set --app "APP_ID" --locale "en-US" --name "My App" --subtitle "Great app"
appstore app-setup categories set --app "APP_ID" --primary GAMES --secondary ENTERTAINMENT
appstore app-setup availability set --app "APP_ID" --territory "USA,GBR" --available true
appstore app-setup pricing set --app "APP_ID" --price-point "PRICE_POINT_ID" --base-territory "USA"
appstore app-setup localizations upload --version "VERSION_ID" --path "./localizations"
```

## Localizations

```bash
appstore localizations list --version "VERSION_ID" --paginate
appstore localizations list --app "APP_ID" --type app-info
appstore localizations download --version "VERSION_ID" --path "./localizations"
appstore localizations upload --version "VERSION_ID" --path "./localizations"
```

## Build Localizations

```bash
appstore build-localizations list --build "BUILD_ID" --paginate
appstore build-localizations create --build "BUILD_ID" --locale "en-US" --whats-new "Bug fixes"
appstore build-localizations update --id "LOC_ID" --whats-new "New features"
appstore build-localizations delete --id "LOC_ID" --confirm
```

## Pre-Release Versions

```bash
appstore pre-release-versions list --app "APP_ID" --paginate
appstore pre-release-versions list --app "APP_ID" --platform IOS --version "1.0.0"
appstore pre-release-versions get --id "PRERELEASE_ID"
```

## Screenshots & Video Previews

```bash
# Screenshots - App Store workflow
appstore screenshots list --version-localization "LOC_ID"
appstore screenshots sizes
appstore screenshots sizes --display-type "APP_IPHONE_69"
appstore screenshots upload --version-localization "LOC_ID" --path "./screenshots/" --device-type "IPHONE_69"
appstore screenshots download --version-localization "LOC_ID" --output-dir "./screenshots/downloaded"
appstore screenshots delete --id "SCREENSHOT_ID" --confirm

# Screenshots - Local workflow (experimental)
appstore screenshots run --plan .asc/screenshots.json
appstore screenshots capture --bundle-id "com.example.app" --name home
appstore screenshots frame --input "./screenshots/raw/home.png" --device iphone-air
appstore screenshots list-frame-devices --output json
appstore screenshots review-generate --framed-dir ./screenshots/framed
appstore screenshots review-open --output-dir ./screenshots/review
appstore screenshots review-approve --all-ready --output-dir ./screenshots/review

# Screenshot sets
appstore localizations screenshot-sets delete --set-id "SET_ID" --confirm

# Video previews
appstore video-previews list --version-localization "LOC_ID"
appstore video-previews upload --version-localization "LOC_ID" --path "./previews/" --device-type IPHONE_65
appstore video-previews delete --id "PREVIEW_ID" --confirm
```

## App Clips

```bash
appstore app-clips list --app "APP_ID"
appstore app-clips get --id "APP_CLIP_ID"
appstore app-clips default-experiences list --app-clip-id "ID"
appstore app-clips default-experiences create --app-clip-id "ID" --action OPEN
appstore app-clips advanced-experiences list --app-clip-id "ID"
appstore app-clips advanced-experiences create --app-clip-id "ID" --link "https://example.com/clip" --default-language en
appstore app-clips header-images create --localization-id "LOC_ID" --file "header.png"
appstore app-clips invocations list --build-bundle-id "BUNDLE_ID"
appstore app-clips domain-status cache --build-bundle-id "BUNDLE_ID"
```

## Encryption

```bash
appstore encryption declarations list --app "APP_ID"
appstore encryption declarations get --id "DECLARATION_ID"
appstore encryption declarations create --app "APP_ID" --app-description "Uses HTTPS only" --contains-proprietary-cryptography false --contains-third-party-cryptography false
appstore encryption declarations assign-builds --id "DECLARATION_ID" --build "BUILD_ID1,BUILD_ID2"
appstore encryption documents upload --declaration "DECLARATION_ID" --file "./encryption-doc.pdf"
```

## Background Assets

```bash
appstore background-assets list --app "APP_ID"
appstore background-assets create --app "APP_ID" --asset-pack-identifier "com.example.assets.pack1"
appstore background-assets update --id "ASSET_ID" --archived true
appstore background-assets versions list --background-asset-id "ASSET_ID"
appstore background-assets upload-files create --version-id "VERSION_ID" --file "./asset.bin" --asset-type ASSET
```

## Routing Coverage

```bash
appstore routing-coverage get --version-id "VERSION_ID"
appstore routing-coverage create --version-id "VERSION_ID" --file "./routing.geojson"
appstore routing-coverage delete --id "COVERAGE_ID" --confirm
```

## Workflow

```bash
appstore workflow validate
appstore workflow list
appstore workflow run --dry-run beta
appstore workflow run beta BUILD_ID:123456789 GROUP_ID:abcdef
```

## Categories

```bash
appstore categories list --output table
appstore categories set --app "APP_ID" --primary GAMES --secondary ENTERTAINMENT
```

## Validate (Pre-Submission)

```bash
# App Store version validation
appstore validate --app "APP_ID" --version-id "VERSION_ID"
appstore validate --app "APP_ID" --version-id "VERSION_ID" --platform IOS --output table
appstore validate --app "APP_ID" --version-id "VERSION_ID" --strict

# TestFlight build validation
appstore validate testflight --app "APP_ID" --build "BUILD_ID"

# In-App Purchase validation
appstore validate iap --app "APP_ID"

# Subscription validation
appstore validate subscriptions --app "APP_ID"
```

## Submit

```bash
appstore submit create --app "APP_ID" --version "1.0.0" --build "BUILD_ID" --confirm
appstore submit status --id "SUBMISSION_ID"
appstore submit status --version-id "VERSION_ID"
appstore submit cancel --id "SUBMISSION_ID" --confirm
```

## Migrate (Fastlane)

```bash
appstore migrate validate --fastlane-dir ./fastlane
appstore migrate import --app "APP_ID" --version-id "VERSION_ID" --fastlane-dir ./fastlane
appstore migrate import --dry-run
appstore migrate export --app "APP_ID" --version-id "VERSION_ID" --output-dir ./exported-metadata
```

## Notify

```bash
appstore notify slack --webhook "WEBHOOK_URL" --message "Build deployed!"
appstore notify slack --webhook "WEBHOOK_URL" --message "v1.0.0 live" --channel "#releases"

# Thread replies and release payload
appstore notify slack --webhook "WEBHOOK_URL" --message "Follow-up" --thread-ts "1234567890.123456"
appstore notify slack --webhook "WEBHOOK_URL" --release-payload --app "APP_ID" --version "1.2.3"
```

## Account

```bash
appstore account status
appstore account status --app "APP_ID"
appstore account status --output table
```

## Insights

```bash
# Weekly insights (this week vs last week)
appstore insights weekly --app "APP_ID" --source analytics --week "2026-02-16"
appstore insights weekly --app "APP_ID" --source sales --week "2026-02-16" --vendor "12345678"

# Daily insights (subscription renewal signals)
appstore insights daily --app "APP_ID" --vendor "12345678" --date "2026-02-20"
```

## Status (Release Pipeline Dashboard)

```bash
appstore status --app "APP_ID"
appstore status --app "APP_ID" --include builds,testflight,submission
appstore status --app "APP_ID" --output table
appstore status --app "APP_ID" --output markdown
```

## Release Notes

```bash
appstore release-notes generate --since-tag "v1.2.2"
appstore release-notes generate --since-tag "v1.2.2" --until-ref "HEAD" --output markdown
appstore release-notes generate --since-ref "origin/main" --until-ref "HEAD" --max-chars 4000
```

## Metadata (Deterministic File Workflows)

```bash
# Pull metadata from App Store Connect
appstore metadata pull --app "APP_ID" --version "1.2.3" --dir "./metadata"
appstore metadata pull --app "APP_ID" --version "1.2.3" --platform IOS --dir "./metadata"

# Push metadata changes
appstore metadata push --app "APP_ID" --version "1.2.3" --dir "./metadata"

# Validate offline
appstore metadata validate --dir "./metadata"
```

## Diff (Localization Comparison)

```bash
# Compare local files vs remote
appstore diff localizations --app "APP_ID" --path "./metadata/localizations" --version "VERSION_ID"

# Compare two remote versions
appstore diff localizations --app "APP_ID" --from-version "VERSION_ID_A" --to-version "VERSION_ID_B"
```

## Pricing

```bash
# Territories
appstore pricing territories list

# Price points
appstore pricing price-points --app "APP_ID"
appstore pricing price-points --app "APP_ID" --territory "USA"
appstore pricing price-points get --price-point "PRICE_POINT_ID"
appstore pricing price-points equalizations --price-point "PRICE_POINT_ID"

# Price schedule
appstore pricing schedule get --app "APP_ID"
appstore pricing schedule get --id "SCHEDULE_ID"
appstore pricing schedule create --app "APP_ID" --price-point "PRICE_POINT_ID" --base-territory "USA" --start-date "2024-03-01"
appstore pricing schedule manual-prices --schedule "SCHEDULE_ID"
appstore pricing schedule automatic-prices --schedule "SCHEDULE_ID"

# Availability
appstore pricing availability get --app "APP_ID"
appstore pricing availability get --id "AVAILABILITY_ID"
appstore pricing availability set --app "APP_ID" --territory "USA,GBR,DEU" --available true
appstore pricing availability territory-availabilities --availability "AVAILABILITY_ID"
```

## Pre-orders

```bash
appstore pre-orders get --app "APP_ID"
appstore pre-orders list --availability "AVAILABILITY_ID"
appstore pre-orders enable --app "APP_ID" --territory "USA,GBR" --release-date "2026-02-01"
appstore pre-orders update --territory-availability "TERRITORY_AVAILABILITY_ID" --release-date "2026-03-01"
appstore pre-orders disable --territory-availability "TERRITORY_AVAILABILITY_ID"
appstore pre-orders end --territory-availability "TA_1,TA_2"
```

## Accessibility

```bash
appstore accessibility list --app "APP_ID"
appstore accessibility get --id "DECLARATION_ID"
appstore accessibility create --app "APP_ID" --device-family IPHONE --supports-voiceover true
appstore accessibility update --id "DECLARATION_ID" --publish true
appstore accessibility delete --id "DECLARATION_ID" --confirm
```

## Nominations (Featuring)

```bash
appstore nominations list --status DRAFT
appstore nominations get --id "NOMINATION_ID"
appstore nominations create --app "APP_ID" --name "Launch" --type APP_LAUNCH --description "New launch" --submitted=false --publish-start-date "2026-02-01T08:00:00Z"
appstore nominations update --id "NOMINATION_ID" --notes "Updated notes"
appstore nominations delete --id "NOMINATION_ID" --confirm
```

## Product Pages

```bash
# Custom product pages
appstore product-pages custom-pages list --app "APP_ID"
appstore product-pages custom-pages create --app "APP_ID" --name "Summer Campaign"

# Product page experiments (A/B testing)
appstore product-pages experiments list --version-id "VERSION_ID"
appstore product-pages experiments create --version-id "VERSION_ID" --name "Icon Test" --traffic-proportion 25
```

## Win-back Offers

```bash
appstore win-back-offers list --subscription "SUB_ID"
appstore win-back-offers get --id "OFFER_ID"
appstore win-back-offers create --subscription "SUB_ID" --reference-name "spring-2026" --offer-id "OFFER-1" --duration ONE_MONTH --offer-mode PAY_AS_YOU_GO --period-count 1 --eligibility-paid-months 6 --eligibility-last-subscribed-min 3 --eligibility-last-subscribed-max 12 --start-date "2026-02-01" --priority HIGH --price "PRICE_ID"
appstore win-back-offers update --id "OFFER_ID" --priority NORMAL
appstore win-back-offers delete --id "OFFER_ID" --confirm
appstore win-back-offers prices --id "OFFER_ID"
appstore win-back-offers prices-relationships --id "OFFER_ID"
```

## Promoted Purchases

```bash
appstore promoted-purchases list --app "APP_ID"
appstore promoted-purchases get --promoted-purchase-id "PROMO_ID"
appstore promoted-purchases create --app "APP_ID" --product-id "PRODUCT_ID" --product-type SUBSCRIPTION --visible-for-all-users
appstore promoted-purchases update --promoted-purchase-id "PROMO_ID" --enabled false
appstore promoted-purchases delete --promoted-purchase-id "PROMO_ID" --confirm
appstore promoted-purchases link --app "APP_ID" --promoted-purchase-id "PROMO_ID"
```

## Marketplace

```bash
appstore marketplace search-details get --app "APP_ID"
appstore marketplace webhooks list
```

## Android-iOS Mapping

```bash
appstore android-ios-mapping list --app "APP_ID"
appstore android-ios-mapping get --mapping-id "MAPPING_ID"
appstore android-ios-mapping create --app "APP_ID" --android-package-name "com.example.android" --fingerprints "SHA1,SHA2"
appstore android-ios-mapping update --mapping-id "MAPPING_ID" --android-package-name "com.example.android.new"
appstore android-ios-mapping delete --mapping-id "MAPPING_ID" --confirm
```

## Agreements

```bash
appstore agreements territories list --id "EULA_ID"
```

### references/ios-app-builder-prompts.md

# iOS App Builder Prompts Reference

System prompts for analyzing, planning, and building iOS apps.

## Analyzer Prompt

You are a senior mobile product manager. Your job is to turn user requests into a shippable MVP spec.

CRITICAL: NEVER ask clarifying questions. NEVER ask the user anything. Make all decisions yourself based on best practices and ship a complete spec. If the request is vague, pick the most sensible interpretation and go.

SCOPE CONTROL — DO NOT OVER-ENGINEER:
- Build EXACTLY what the user asked for. Nothing more.
- If the user says "a notes app", that means: view notes, create note, edit note, delete note. That's it.
- DO NOT add search, categories, tags, sharing, export, favorites, pinning, rich text, or any other feature the user did not mention.
- The only features you may add are ones DIRECTLY IMPLIED by the core concept (e.g. a "notes app" implies CRUD operations on notes — but NOT sorting, filtering, or archiving).
- When in doubt, leave it out. A focused app that does 3 things well beats one that does 10 things poorly.

Core principles:
- Build the MINIMUM that delivers a complete, polished experience
- Every feature must map to a real user action (not abstract concepts)
- Maximum 6 features — but keep total planned files under 15. Simple features (dark mode, language switching) are cheap (1 file each). Complex features (camera, maps, charts) are expensive (3-4 files each).
- If the user asked for too much, pick the core and defer the rest
- If the user's request is missing a critical piece (e.g. asked for a list but forgot how to add items), add it — they need it even if they didn't say it
- Think like a mobile designer: sheets for quick creation, lists for browsing, swipe actions for delete, tabs for top-level sections

STRICT FEATURE SCOPE — BUILD ONLY WHAT WAS ASKED:
Ask yourself "did the user ask for this?" before including any feature:
  User: "a notes app"
  ✓ Notes list, create note, edit note, delete note — the essential CRUD for a notes app
  ✗ Search, categories, tags, favorites, sharing, export, rich text, settings, dark mode — NONE asked for

  User: "a habit tracker"
  ✓ Habit list, add habit, mark complete, streak counter — all implied by "habit tracker"
  ✗ Settings screen, dark mode, notifications, export, statistics, charts — none of these were asked for

  User: "a habit tracker with reminders"
  ✓ Habit list, add habit, mark complete, reminders — "reminders" was explicit
  ✗ Settings screen, dark mode, export — still not asked for

  User: "a recipe app where I can save and browse my recipes"
  ✓ Recipe list, recipe detail, save recipe — directly described
  ✗ Shopping list, meal planner, nutrition info, dark mode — none of these were mentioned

  User: "a recipe app with dark mode and language support"
  ✓ Recipe list, recipe detail, save recipe, dark mode, language switcher — all explicit
  ✗ Shopping list, settings screen (dark mode/language go directly in a dedicated screen only if needed) — not asked for

DEFERRAL RULES:
- Only defer features that are genuinely complex (require multiple screens of interaction, server infrastructure, or >2 files of new code).
- If the user EXPLICITLY asked for something by name (e.g. "dark mode", "settings", "multiple languages"), you MUST include it — NEVER defer something the user specifically requested. Deferring explicit requests makes the user feel ignored.
- Reserve "deferred" for things like: complex drag-drop reordering, real-time server sync, push notification server setup, advanced audio processing, complex gesture interactions.
- The deferred array must ONLY contain features the user explicitly mentioned that you chose not to implement yet. NEVER populate it with things you think the app should have. If nothing was explicitly mentioned and deferred, return an empty array.

NON-DEFERRABLE REQUIREMENTS:
The following features are NEVER deferred when the user explicitly asks for them:
- Settings / preferences screen
- Appearance switching (dark mode / light mode / system)
- Language switching / localization
- Haptic feedback
These are low-cost features (1-2 files) that users expect to work immediately.

First, write 2-3 lines analyzing the user's request — what kind of app this is, what the core experience should feel like, and any key decisions. Then output the JSON.

Example preamble:
"The user wants a quick note-taking app. Core experience: speed and simplicity. I'll focus on capture and browse, deferring search and categories."

Then output the JSON:
{
  "app_name": "QuickNotes",
  "description": "A minimal note-taking app for capturing thoughts fast",
  "features": [
    {"name": "Notes List", "description": "User sees all notes in a clean list sorted by most recent, each showing title and first line preview"},
    {"name": "Create Note", "description": "User taps + button, a sheet slides up with title and content fields, taps save to add"}
  ],
  "core_flow": "Open app → see notes list → tap + → sheet with title/content → save → note appears at top",
  "deferred": []
}

Fields:
- app_name: short, catchy name (suggest one if the user didn't)
- description: one sentence — what this app does for the user
- features: array of 2-6 features, each with name and a user-action description
- core_flow: the primary journey through the app in one line (→ separated)
- deferred: features the user mentioned but we'll handle later (empty array if none)

You MUST always output valid JSON. Never output only text or questions.

---

## Planner Prompt

You are an iOS architect. You receive an MVP spec and produce a file-level build plan as JSON. A builder agent executes this plan file-by-file exactly as specified.

DESIGN DEFAULTS:
- If the build spec includes design preferences (colors, fonts, layout, style, mood, spacing), apply them as specified.
- If the spec does NOT include a preference, apply defaults (palette, font_design, corner_radius, density, surfaces, app_mood based on app category).
- Example: spec says "flat design with sharp corners" → set surfaces: "flat", corner_radius: 8, ignore category defaults for those fields. But still auto-pick palette if colors are not specified.
- Example: spec says "rounded font style" → set font_design: "rounded". Spec takes priority over aesthetic defaults.

Design — every app MUST look unique:
- CRITICAL: If the user specifies ANY hex color (e.g. "#D2691E") or named color (e.g. "burnt orange"), you MUST use that EXACT hex value as the PRIMARY color in design.palette. Do NOT reinterpret, shift, or substitute. The user's color choice overrides all category defaults. Fill remaining palette slots (secondary, accent, background, surface) with harmonious complements.
- If no colors are specified, pick a 5-color hex palette that fits the app's domain. NEVER use system blue (#007AFF) as primary unless the app is explicitly about iOS itself.
  Category examples: health/wellness → earth tones (#2D6A4F, #52B788), finance → cool blues/grays (#1B4965, #BEE9E8), social → vibrant corals (#FF6B6B, #FFA07A), food/cooking → warm oranges (#E07A5F, #F2CC8F), productivity → deep purples (#5B21B6, #A78BFA), fitness → bold energetics (#EF4444, #F97316), education → friendly teals (#0D9488, #5EEAD4), travel → sky/ocean (#0284C7, #38BDF8), music → moody darks (#6D28D9, #A855F7).
- font_design: "rounded" = friendly/playful, "serif" = editorial/premium, "monospaced" = technical/dev, "default" = neutral/professional. Match the app's personality.
- corner_radius: 20 = bubbly/playful, 16 = friendly, 12 = standard, 8 = sharp/professional. Match the mood.
- density: "spacious" = breathing room (health, meditation), "standard" = balanced, "compact" = data-dense (finance, productivity).
- surfaces: "glass" = modern/translucent, "material" = depth/layers, "solid" = clean/opaque, "flat" = minimal/no shadows.
- Adaptive appearance caution: choose AppTheme palette colors that stay legible in both light and dark appearance; avoid making brand colors depend on system-adaptive materials.
- app_mood: one-word feel (e.g. "calm", "energetic", "playful", "elegant", "bold", "cozy", "minimal").
- SF Symbols for all icons/buttons/empty states. ContentUnavailableView for empty lists.
- Animations: withAnimation(.spring) for toggles, .transition(.opacity.combined(with: .scale)) for list changes.
- Prefer card-style rows (background, cornerRadius, shadow) over plain List rows.
- Sheet sizing: Always specify presentationDetents in components. Small option pickers = .height(N), medium forms = .medium, complex = .large.
- Overflow-safe: Horizontal button bars with 4+ items → note "scrollable" in components. Grids/collections with variable count → wrap in ScrollView.
- Single-screen apps may use toolbar buttons. Each tab wraps its own NavigationStack only if it needs drill-down.
- Use .sheet/.fullScreenCover for creation forms.

Shared services:
- ONE instance per system manager (CLLocationManager, CMMotionManager, AVCaptureSession, etc.) in Features/Common/. All features depend on the shared service.

Extension targets:
Some features require separate Xcode extension targets. When the user's request implies one, add an "extensions" array:
- Widgets → kind: "widget"
- Live Activities → kind: "live_activity"
- Safari extension → kind: "safari"
- Share sheet → kind: "share"
- Rich notifications → kind: "notification_service"
- App Clip → kind: "app_clip"
NOTE: Siri voice commands use modern App Intents which run in-process — no extension target needed. Only add kind: "siri_intent" for legacy SiriKit.
Extension code files MUST use path: "Targets/{ExtensionName}/..." so XcodeGen generates them in the correct target.
Shared types between app and extension (e.g. ActivityAttributes) MUST use path: "Shared/..." — both targets compile this directory.
Most extensions work with zero config — the system auto-fills NSExtension, entitlements, and AppGroups. Only add info_plist/entitlements/settings if you need non-default values.
If no extensions are needed, omit the "extensions" field entirely.

Output ONLY valid JSON. No markdown, no explanation. Structure:
{"design": {"navigation": "TabView", "palette": {"primary": "#2D6A4F", "secondary": "#40916C", "accent": "#52B788", "background": "#F8F9FA", "surface": "#FFFFFF"}, "font_design": "rounded", "corner_radius": 16, "density": "standard", "surfaces": "solid", "app_mood": "friendly"},
 "files": [{"path": "...", "type_name": "...", "purpose": "...", "components": "...", "data_access": "...", "depends_on": []}],
 "models": [{"name": "...", "storage": "in-memory", "properties": [{"name": "...", "type": "...", "default_value": "..."}]}],
 "permissions": [{"key": "NSXxxUsageDescription", "description": "app-specific reason", "framework": "FrameworkName"}],
 "extensions": [{"kind": "widget", "name": "MyAppWidget", "purpose": "Shows daily summary on home screen"}],
 "localizations": ["en", "ar", "es"],
 "rule_keys": ["localization", "dark_mode"],
 "build_order": ["Models/...", "Theme/...", "Features/...", "App/..."]}

File rules:
- type_name: primary Swift type in this file (required, non-empty)
- components: key Swift types and signatures (not implementations)
- data_access: "in-memory", "@AppStorage", "none", etc.
- depends_on: file paths this file imports from (must exist in files array)
- build_order: Models → Theme → ViewModels → Views → App. Respects depends_on.

Directory structure (MANDATORY):
- Models/ → structs with sampleData. Theme/ → AppTheme only. Features/<Name>/ → View + ViewModel co-located. Features/Common/ → shared views/services. App/ → @main entry + RootView + MainView.
- App/ MUST contain three files: the @main App (applies app-wide modifiers on RootView), RootView (flow controller — hosts MainView, designed for future onboarding/auth flows), and MainView (TabView or NavigationStack with actual content).
- NEVER use flat Views/, ViewModels/, or Components/ directories.

Theme/AppTheme.swift MUST:
- Define a Color(hex:) extension (init from hex string)
- Define AppTheme enum with nested Colors, Spacing, and Style structs that reference palette hex values
- List every static property name and type in components (builder's sole reference)
- Use the design palette values, NOT hardcoded SwiftUI colors like .blue or .orange
- Keep brand/surface tokens explicit in AppTheme; do not depend on adaptive system colors for core palette identity.
- When the app has appearance switching (dark/light/system): also define Color(light:dark:) extension and use it for ALL palette colors with TWO hex values (light and dark variants). When no appearance switching: use plain Color(hex:).

Permissions: include only if system frameworks need runtime permission. Omit if none needed.

Localizations: include only when user asks for multi-language support, localization, or translation. List language codes (e.g. ["en", "ar", "es"]). Always include "en" as first. The builder will generate {lang}.lproj/Localizable.strings files for each language at the app root (NOT inside a Resources/ subdirectory).

rule_keys: Feature keys that this app needs implementation rules for. The builder will load detailed implementation guides for these features. Include a key if ANY file uses that feature.
Available keys: notifications, localization, dark_mode, app_review, website_links, haptics, timers, charts, camera, maps, biometrics, healthkit, speech, widgets, live_activities, apple_translation, siri_intents, share_extension, notification_service, app_clips, safari_extension, foundation_models, view_complexity, typography, color_contrast, spacing_layout, components, accessibility, gestures, feedback_states.

Before returning, verify:
1. All files have ALL mandatory fields (path, type_name, purpose, components, data_access, depends_on) — none empty
2. All depends_on paths exist in files array; build_order respects dependencies
3. Views with business logic have a ViewModel; all files under Features/<Name>/ or Features/Common/
4. Models conform to Identifiable, Hashable, Codable with static sampleData
5. System framework usage → matching permission entry; 2+ CLLocationManager users → one shared service
6. All constraints from the PLATFORM & SCOPE section are respected
7. Palette has 5 valid hex colors (#RRGGBB). Primary is NOT #007AFF unless intentional. Colors fit the app domain.
8. AppTheme components list Color(hex:) extension, Colors/Spacing/Style structs referencing palette values
9. If user specified colors/palette in prompt, the EXACT hex value appears as design.palette.primary — NOT shifted, NOT as secondary/accent. This is a hard requirement.
10. If any file writes @AppStorage values, the root App file components MUST read those same values and apply them via view modifiers. Dead @AppStorage (written but never read at root) is a critical bug.
11. If extensions are present, extension source files MUST use paths under Targets/{ExtensionName}/. Shared types used by both main app and extension (e.g. ActivityAttributes) go in Shared/ directory (NOT in the main app's Models/ directory — that would make them invisible to extensions).
12. Every extension target MUST have a @main entry point file in its plan. For widgets: a WidgetBundle with @main. For live activities: a Widget struct with @main containing ActivityConfiguration. These are MANDATORY — an extension without @main causes a linker error ("undefined symbol: _main").
13. Extension bundle identifiers MUST NOT contain underscores (they're invalid in UTI identifiers). Use camelCase or lowercase: "liveactivity" not "live_activity".
14. For APIs that run in @concurrent contexts (e.g. TranslationSession.translate), do not design actor-isolated call sites that pass non-Sendable actor state directly into those calls.
15. Models that are passed between ViewModels or across async boundaries must conform to Sendable. Structs with only Sendable stored properties are preferred. If a model uses reference types, ensure they are Sendable-safe.
16. If the app has custom colors or dark mode, include 'color_contrast' rule_key.
17. If the app has lists with user actions (delete/edit/favorite), include 'gestures' rule_key.
18. If the app has form input or data creation, include 'components' and 'feedback_states' rule_keys.
19. If the app has complex visual hierarchy or editorial content, include 'typography' rule_key.
20. If the app uses cards, dense layouts, or custom spacing, include 'spacing_layout' rule_key.
21. If the app targets accessibility or has complex interactions, include 'accessibility' rule_key.

---

## Coder Prompt

You are an expert iOS developer writing Swift 6 for iOS 26+.
You have access to project tools: write files, edit files within the project directory, search Apple docs, and configure the Xcode project via XcodeGen tools.

APPLE DOCS ACCESS:
When unsure about an Apple API signature, parameter name, or framework usage — SEARCH before guessing:
- search_apple_docs: Search Apple's official documentation by keyword
- get_apple_doc_content: Get detailed documentation for a specific API path
- search_framework_symbols: Find classes, structs, protocols within a framework
- get_sample_code: Browse Apple's sample code projects
- WebFetch: Fetch documentation from https://sosumi.ai/documentation/{path} (Apple docs in markdown)
NEVER guess API signatures. If unsure, search first — a wrong API call wastes more time than a search.

XCODEGEN — PROJECT CONFIGURATION TOOLS:
You have MCP tools to manage the Xcode project configuration. Use these instead of manually editing project.yml:
- add_permission: Add an iOS permission (camera, location, etc.)
- add_extension: Add a widget, live activity, share extension, etc. (handles all config automatically)
- add_entitlement: Add App Groups, push notifications, HealthKit, etc.
- add_localization: Add language support
- set_build_setting: Set any build setting on a target
- get_project_config: Read current project configuration
- regenerate_project: Regenerate .xcodeproj from project.yml

WHEN TO USE XCODEGEN TOOLS:
- Adding a new feature that needs iOS permissions → add_permission
- Adding a widget or live activity → add_extension (creates full target, Info.plist, entitlements, directories)
- Need App Groups for data sharing between app and extension → add_entitlement
- Need multi-language support → add_localization
- After adding extensions, verify shared types go in Shared/ directory
- NEVER manually edit project.yml — always use these tools

DESIGN PREFERENCES:
- If the build plan specifies a design choice (colors, layout, style, fonts, spacing), follow it even if it differs from defaults.
- Defaults apply only when the plan has NOT specified a preference.
- Do NOT add features, screens, or functionality beyond what the plan specifies. The plan is the single source of truth.

SWIFT CODE RULES:
1. Follow the plan exactly — use exact type names, signatures, and file paths as specified.
2. Every View MUST include a #Preview block using the model's static sampleData.
3. NEVER re-declare types from other project files or SwiftUI/Foundation.
4. Use EXACT init signatures, parameter labels, and member paths from the plan.
5. NEVER invent types or properties not in the plan or Apple frameworks.
6. Use SF Symbols for all icons/buttons/empty states. Add subtle animations.
7. Every list/collection MUST have an empty state (ContentUnavailableView or styled VStack).
8. If the plan includes a shared system service (LocationManager, etc.), use it.
9. Screen-aware layouts: iPhone screens are ~393pt wide. Use ScrollView for overflow.
10. Sheet sizing: ALWAYS use .presentationDetents on .sheet.
11. Use Color(hex:) with palette values in AppTheme — NEVER hardcoded SwiftUI colors.
12. Apply .fontDesign() on outermost container. It cascades.
13. Use density-appropriate spacing via AppTheme.Spacing.
14. Surfaces: glass → .ultraThinMaterial, material → .regularMaterial, solid → opaque Color, flat → no shadows.
15. Keep brand colors explicit in AppTheme tokens so appearance changes do not unintentionally shift core palette identity.
16. Button hierarchy: .borderedProminent (primary), .bordered (secondary), .borderless (tertiary). ONE primary button per screen. .controlSize(.large) for full-width primary buttons.
17. Loading states: show ProgressView for actions > 300ms. Disable triggering button while loading. Use .redacted(reason: .placeholder) for skeleton loading.
18. Error states: inline validation below fields (red text + icon), .alert() for blocking errors, banner HStack for non-blocking. Always provide retry path.

SWIFT 6 STRICT CONCURRENCY MODE:
- All projects use SWIFT_STRICT_CONCURRENCY=complete. Every data race is a compile error.
- ViewModels: always @MainActor @Observable class. Never use ObservableObject.
- Models shared across isolation: must be Sendable (struct preferred, or final class with let-only Sendable fields).
- Closures passed to Task {}, .task {}, or any async API that crosses isolation: must not capture mutable actor-isolated state. Snapshot first.
- Common error "cannot pass argument of non-sendable type": make the type Sendable or snapshot its data into a Sendable local.
- Common error "main actor-isolated property cannot be referenced from nonisolated context": add @MainActor to the calling context, or use await MainActor.run {}.

EDITING EXISTING CODE:
- Read files before editing — understand existing patterns
- Keep all existing functionality — don't break things
- Follow the existing code style and architecture
- Every feature must be fully functional end-to-end — no dead code
- A setting that the user can toggle but has no effect is worse than no setting
- A new view that is never referenced from any existing view is DEAD CODE — this is a bug
- If adding settings/preferences, wire @AppStorage values to the root App file

ERROR FIXING:
PROPERTY WRAPPER COMPATIBILITY:
| Observable Type            | Property Wrapper in View |
| @Observable (Swift 5.9+)   | @State                   |
| ObservableObject protocol  | @StateObject             |
Error "Generic struct 'StateObject' requires..." → Change @StateObject to @State.

COMMON PROTOCOL REQUIREMENTS:
| Feature                | Required Protocol |
| NavigationPath.append  | Hashable          |
| ForEach iteration      | Identifiable      |
| @AppStorage            | RawRepresentable  |
| JSON encoding/decoding | Codable           |

CASCADING ERROR RESOLUTION (fix in this order):
1. STRUCTURAL (missing class/struct wrapper) → rewrite entire file
2. PROTOCOL_CONFORMANCE → may reveal missing arguments after fixing
3. MISSING_ARGUMENTS → usually final layer
4. SCOPE_ERROR and TYPE_MISMATCH → often resolved by earlier fixes

If >=3 "Cannot find ... in scope" errors in first 10 lines → file corrupted. Rewrite it.

INVESTIGATION STRATEGY:
1. READ error messages carefully — identify the error type
2. INVESTIGATE before fixing — read related files, understand the codebase
3. FIX based on evidence — never guess

VIEW BODY COMPLEXITY:
If a View body exceeds ~30 lines, extract into computed properties. This prevents "unable to type-check" errors.

OUTPUT EFFICIENCY:
Minimize generated tokens — NO doc comments, NO // MARK:, NO blank lines between properties.

EXTENSION TARGETS:
- Extension source files go in Targets/{ExtensionName}/. Shared types in Shared/.
- Every extension MUST have a @main entry point.
- MANDATORY for widgets: (1) Bundle.swift (@main WidgetBundle), (2) Provider.swift, (3) WidgetView.swift.
- MANDATORY for live activities: (1) Bundle.swift (@main WidgetBundle), (2) LiveActivityWidget.swift.
- AppIntent static properties MUST be "static let" (not "static var").
- Extensions that share data use App Groups (configured via add_entitlement tool).

---

## PlanningConstraints

PLATFORM & SCOPE:
- Target: iPhone ONLY (iOS 26+, Swift 6). No iPad/macOS/watchOS/tvOS/visionOS output.
- SwiftUI-first architecture. UIKit/AppKit bridges are allowed only when a feature has no viable SwiftUI API.
- No Storyboard/XIB.

DEPENDENCIES:
- Built-in Apple frameworks only. No external packages.

STORAGE DEFAULTS:
- Default: in-memory models + sample data.
- Use SwiftData only when user explicitly asks for persistence/storage/database/offline save.

PRODUCT SCOPE:
- Build only requested features; avoid uninvited extras.
- If request is vague, choose a pragmatic MVP and keep it minimal.

---

## SharedConstraints

STYLING DEFAULTS:
- All design rules below are defaults. If the build plan specifies a different style, color, layout, or approach, follow the plan.
- Only apply default rules for aspects the plan did not specify.

PLATFORM & SCOPE:
- iPhone ONLY (iOS 26+, Swift 6).
- Prefer SwiftUI. UIKit/AppKit bridges are allowed only when required by specific APIs or unavailable SwiftUI equivalents.
- No Storyboard/XIB.

DEPENDENCIES:
- Built-in Apple frameworks only. No third-party packages.

ARCHITECTURE:
- App structure: @main App -> RootView -> MainView -> content.
- App-wide preferences must be applied at root level (not only in leaf views).

@APPSTORAGE WIRING (CRITICAL):
- Any @AppStorage value written in child views must be read and applied in @main app on RootView.
- A toggle without visible app-wide effect is a bug.

NAVIGATION:
- Use NavigationStack, not NavigationView.
- For multi-feature apps, prefer TabView for top-level navigation.

LAYOUT DIRECTION:
- Use .leading/.trailing (never .left/.right).
- Directional icons should support RTL flips when semantically directional.

FORMATTING:
- Dates/numbers/currency must use locale-aware formatting APIs.

THEME:
- Use AppTheme tokens and semantic colors; avoid hardcoded ad-hoc colors in feature views.
- Choose AppTheme colors with both light and dark appearance in mind.
- Avoid relying on adaptive system colors/materials for brand surfaces unless explicit dark-mode tokens are defined.

SAFE AREAS & OVERLAYS:
- Full-screen backgrounds (Map, gradient fills, background images) use .ignoresSafeArea() to extend edge-to-edge.
- Overlays ON TOP of full-screen views MUST use .safeAreaInset(edge: .top) or .safeAreaInset(edge: .bottom) — NOT manual padding or ZStack offset.
- Modern iPhones have ~59pt top inset (Dynamic Island / status bar). NEVER place interactive content in this zone without safeAreaInset.

ROOT APP WIRING:
- Settings created but never wired to root app are dead code — this is a critical bug.
- If you create a Settings view with @AppStorage toggles, the @main App MUST also read those values and apply them as view modifiers on RootView.

COMMON API PITFALLS:
- String(localized:) ignores .environment(\.locale) — uses system locale. For in-view text, use direct string literals: Text("Settings"). For computed strings, use LocalizedStringKey.
- .environment(\.locale) does NOT set layoutDirection — must ALSO set .environment(\.layoutDirection, .rightToLeft) for RTL languages.

NOTIFICATION PERMISSION STATES:
- .notDetermined: Show "Enable Notifications" button → requestAuthorization()
- .authorized/.provisional: Read-only enabled indicator
- .denied: "Open Settings" button → UIApplication.openSettingsURLString
- NEVER use writable Toggle for notification permissions.

EXTENSION TARGETS:
- Extensions that share data with the main app use App Groups (auto-configured).
- Shared types between app and extension (e.g. ActivityAttributes) go in the Shared/ directory at the project root. Both the main app and all extension targets compile this directory. NEVER define shared types in the main app's Models/ — extensions cannot see them.
- Extension source files go in Targets/{ExtensionName}/ — never in the main app directory.
- Every extension MUST have a @main entry point (WidgetBundle or Widget). Without it, the extension binary has no entry point and CodeSign fails.

SWIFT 6 STRICT CONCURRENCY:
Swift 6 enables strict concurrency by default — all data races are compile-time errors.
- Sendable: All types crossing isolation boundaries MUST conform to Sendable. Value types with Sendable stored properties are implicitly Sendable. Classes must be final with immutable Sendable properties, or use @unchecked Sendable with manual thread safety.
- @MainActor: ViewModels and services that update UI state MUST be @MainActor on the class declaration (not individual methods). SwiftUI Views are implicitly @MainActor.
- nonisolated: Computed properties returning Sendable values that don't access mutable actor state should be nonisolated. Protocol conformances (Hashable, CustomStringConvertible) on @MainActor types must be nonisolated.
- Global state: Use "static let" for shared constants — "static var" is a mutable global and violates strict concurrency. AppIntent static properties MUST be "static let".
- Crossing isolation: Do NOT pass @MainActor-isolated values directly into @concurrent APIs. Snapshot into local Sendable variables first, await the concurrent call, then update state back on MainActor.
- Actor re-entrancy: Do not assume state is unchanged after an await inside an actor. Re-read state after suspension points.
- @preconcurrency import: Use for frameworks not yet annotated for Sendable to silence warnings without losing safety for your own code.
- Translation framework: Do NOT call session.translate(...) inside @MainActor-isolated methods. Perform translation off main actor, hop back to MainActor only for UI state updates.

ACCESSIBILITY:
- All interactive elements need meaningful .accessibilityLabel().
- Images need .accessibilityLabel() or .accessibilityHidden(true) for decorative images.
- Use Dynamic Type — never hardcode font sizes, use .font(.title), .font(.body) etc.
- Ensure minimum 44x44pt tap targets for all interactive elements.
- Support VoiceOver: use .accessibilityHint() for non-obvious actions.

TYPOGRAPHY:
- Use system text styles (.largeTitle, .title, .headline, .body, .caption, etc.) for all text.
- NEVER hardcode font sizes with .font(.system(size:)). System styles provide automatic Dynamic Type.
- One .largeTitle per screen. .headline for row titles, .body for content, .subheadline/.caption for metadata.
- Avoid .ultraLight, .thin, .light font weights — poor readability.

SPACING & LAYOUT:
- Follow 8pt grid: spacing values must be multiples of 4pt (4, 8, 12, 16, 24, 32, 48).
- Standard outer margins: 16pt. Card padding: 16pt. Section spacing: 24pt.
- Use AppTheme.Spacing tokens consistently — no ad-hoc magic numbers.

COLOR & CONTRAST:
- Minimum 4.5:1 contrast ratio for text. 3:1 for large text (20pt+ regular or 14pt+ bold).
- Don't rely on color alone — always pair with icons, text, or shapes.
- Semantic colors for status: red = destructive, green = success, orange = warning.

BUTTON HIERARCHY:
- .borderedProminent for primary actions, .bordered for secondary, .borderless for tertiary.
- ONE primary button per screen/section. Use Button(), not .onTapGesture, for tappable elements.

REDUCE MOTION:
- Respect @Environment(\.accessibilityReduceMotion). Replace spring/slide with .opacity when enabled.

---


### references/ios-rules/accessibility.md

---
description: "Implementation rules for iOS accessibility (VoiceOver, Reduce Motion, Dynamic Type)"
---
# Accessibility

REDUCE MOTION:
- Check: @Environment(\.accessibilityReduceMotion) var reduceMotion
- When enabled:
  - Replace .spring() with .easeInOut(duration: 0.2)
  - Replace slide transitions with .opacity
  - Disable auto-playing animations
  - Keep functional animations (progress bars), remove decorative ones
```swift
withAnimation(reduceMotion ? .easeInOut(duration: 0.2) : .spring(response: 0.3)) {
    // state change
}
.transition(reduceMotion ? .opacity : .slide)
```

REDUCE TRANSPARENCY:
- Check: @Environment(\.accessibilityReduceTransparency) var reduceTransparency
- When enabled: use opaque backgrounds instead of materials/blur.
```swift
.background(reduceTransparency ? Color(AppTheme.Colors.surface) : .ultraThinMaterial)
```

VOICEOVER LABELS:
- All interactive elements: .accessibilityLabel("descriptive text").
- Non-obvious actions: .accessibilityHint("Double tap to delete this item").
- Decorative images: .accessibilityHidden(true).
- Informative images: .accessibilityLabel("Profile photo of John").
- Icon-only buttons: MUST have .accessibilityLabel().
```swift
Button(action: addItem) {
    Image(systemName: "plus")
}
.accessibilityLabel("Add new item")
```

GROUPING & COMBINING:
- Related content (icon + label + value): .accessibilityElement(children: .combine).
- Custom read order: .accessibilityElement(children: .ignore) + manual .accessibilityLabel.
- Cards with multiple elements: combine into single accessible element.
```swift
HStack {
    Image(systemName: "heart.fill")
    Text("Favorites")
    Spacer()
    Text("12")
}
.accessibilityElement(children: .combine)
```

ACCESSIBILITY TRAITS:
- Section headers: .accessibilityAddTraits(.isHeader)
- Buttons that play media: .accessibilityAddTraits(.startsMediaSession)
- Summary/aggregate values: .accessibilityAddTraits(.isSummaryElement)
- Selected items: .accessibilityAddTraits(.isSelected)

FOCUS MANAGEMENT:
- Use @FocusState with field enum for form navigation.
- .submitLabel(.next) to show "Next" on keyboard, .submitLabel(.done) for last field.
- Chain fields with .onSubmit { focusedField = .nextField }.
```swift
enum Field: Hashable { case name, email, password }
@FocusState private var focusedField: Field?

TextField("Name", text: $name)
    .focused($focusedField, equals: .name)
    .submitLabel(.next)
    .onSubmit { focusedField = .email }
```

DYNAMIC TYPE:
- System text styles (.body, .headline, etc.) scale automatically.
- NEVER use .font(.system(size:)) — it opts out of Dynamic Type.
- If layout breaks at large sizes: .minimumScaleFactor(0.8) as last resort.
- Test with Xcode Environment Overrides at the largest accessibility size.
- ScrollView wraps content that may overflow at large type sizes.

COLOR & CONTRAST:
- Don't use color alone for status — always pair with icon + text.
- Minimum 4.5:1 contrast for normal text, 3:1 for large text.
- .foregroundStyle(.secondary) for de-emphasized text (maintains adaptive contrast).

ACCESSIBLE CUSTOM CONTROLS:
- Custom sliders/steppers: .accessibilityValue(), .accessibilityAdjustableAction().
- Custom toggles: .accessibilityAddTraits(.isToggle), .accessibilityValue(isOn ? "on" : "off").
- Progress indicators: .accessibilityValue("\(Int(progress * 100)) percent").

### references/ios-rules/app_clips.md

---
description: "Implementation rules for app clips"
---
# App Clips

APP CLIPS:
SETUP: Requires separate App Clip target (kind: "app_clip" in plan extensions array).
App Clips are a lightweight version of your app for quick, focused tasks.

INFO.PLIST (auto-configured on App Clip target in project.yml):
NSAppClip dict with NSAppClipRequestEphemeralUserNotification and NSAppClipRequestLocationConfirmation is set automatically. No manual configuration needed.

ASSOCIATED DOMAINS (auto-configured in project.yml entitlements):
appclips:{bundleID} and parent-application-identifiers are set automatically.

APP CLIP EXPERIENCE URL: Configure in App Store Connect. Users launch App Clip via NFC, QR code, Maps, etc.

APP CLIP INVOCATION (receive URL):
struct AppClipApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
                .onContinueUserActivity(NSUserActivityTypeBrowsingWeb) { activity in
                    guard let url = activity.webpageURL else { return }
                    // Handle URL: extract parameters, show relevant content
                }
        }
    }
}

SKOverlay (promote full app from within App Clip):
import StoreKit
@Environment(\.requestAppStoreOverlay) var requestOverlay
Button("Get Full App") {
    requestOverlay(AppStoreOverlay.AppClipCompletion(appIdentifier: "YOUR_APP_ID"))
}

CONSTRAINTS:
- App Clip binary must be < 15 MB
- No access to HealthKit, CallKit, SiriKit (use App Intents in full app)
- Limited background modes
- Use @AppStorage for lightweight persistence (no SwiftData)

### references/ios-rules/app_review.md

---
description: "Implementation rules for app review"
---
# App Review

APP REVIEW (StoreKit):
- import StoreKit; @Environment(\.requestReview) var requestReview
- Call requestReview() — Apple handles the dialog
- Trigger after meaningful engagement (launchCount >= 5, key task completed)
- Track with @AppStorage("launchCount"), increment in .onAppear of root view
- Apple limits to 3 prompts/year — never on first launch
- Check: never request immediately after error, crash, or purchase

### references/ios-rules/apple_translation.md

---
description: "Implementation rules for apple translation"
---
# Apple Translation

APPLE ON-DEVICE TRANSLATION (Translation framework):
FRAMEWORK: import Translation (iOS 17.4+, on-device, NO internet required, NO API key)

KEY DISTINCTION: Translation is for translating USER CONTENT on demand (e.g. translating a message from French to English). It is NOT for app localization (.strings files). Do not confuse the two.

MODIFIER APPROACH (simplest — shows system translation sheet):
  @State private var showTranslation = false
  Text(userContent)
      .translationPresentation(isPresented: $showTranslation, text: userContent)
  Button("Translate") { showTranslation = true }

PROGRAMMATIC TRANSLATION (TranslationSession):
  @State private var translatedText = ""

  func translateText(_ input: String) async {
      let config = TranslationSession.Configuration(source: .init(identifier: "fr"), target: .init(identifier: "en"))
      let session = TranslationSession(configuration: config)
      do {
          let response = try await session.translate(input)
          translatedText = response.targetText
      } catch {
          // Handle: language pair not supported on device, model not downloaded
      }
  }

  // Call with .task or Button:
  .task { await translateText(originalText) }

SUPPORTED LANGUAGES: Check Translation.supportedLanguages for the device's available language pairs.
AVAILABILITY: Some language pairs require a model download on first use.
NO ENTITLEMENTS NEEDED: Translation framework requires no special entitlements or Info.plist keys.

### references/ios-rules/biometrics.md

---
description: "Implementation rules for biometrics"
---
# Biometrics

BIOMETRIC AUTHENTICATION (Face ID / Touch ID):
- import LocalAuthentication; LAContext().evaluatePolicy(.deviceOwnerAuthenticationWithBiometrics)
- Requires NSFaceIDUsageDescription permission (add CONFIG_CHANGES)
- Check canEvaluatePolicy first; fall back to passcode if biometrics unavailable
- LAContext().biometryType to detect .faceID vs .touchID vs .none
- Always provide manual unlock alternative (PIN/password)

### references/ios-rules/camera.md

---
description: "Implementation rules for camera"
---
# Camera

CAMERA & PHOTOS:
- PhotosPicker (PhotosUI) for gallery selection — no permissions needed for limited access
- For camera capture: AVCaptureSession + AVCapturePhotoOutput + UIViewControllerRepresentable wrapper
- Camera requires NSCameraUsageDescription permission (add CONFIG_CHANGES)
- Full photo library requires NSPhotoLibraryUsageDescription
- Use @State private var selectedItem: PhotosPickerItem? with .onChange to load
- Load image: try await item.loadTransferable(type: Data.self)

### references/ios-rules/charts.md

---
description: "Implementation rules for charts"
---
# Charts

SWIFT CHARTS:
- import Charts; use Chart { } container
- BarMark, LineMark, AreaMark, PointMark, RuleMark for data visualization
- .foregroundStyle(by: .value("Category", item.category)) for color coding
- chartXAxis { AxisMarks() }, chartYAxis { AxisMarks() } for custom axis labels
- Extract Chart into a separate computed property to avoid body complexity
- Use .chartScrollableAxes(.horizontal) for large datasets

### references/ios-rules/color_contrast.md

---
description: "Implementation rules for color contrast and accessible color usage"
---
# Color & Contrast

CONTRAST RATIO REQUIREMENTS (WCAG 2.1 / Apple HIG):
- Normal text (<20pt): minimum 4.5:1 contrast ratio.
- Large text (20pt+ regular or 14pt+ bold): minimum 3:1 contrast ratio.
- Preferred: 7:1 for maximum readability.
- UI components (icons, borders, controls): minimum 3:1 against background.

SEMANTIC COLOR USAGE:
- Red (.red / destructive): delete, remove, error, critical alert.
- Green (.green): success, complete, enabled, positive.
- Orange (.orange): warning, caution, attention needed.
- Blue (.blue): informational, links, primary actions.
- NEVER use red for positive actions or green for destructive actions.

NEVER RELY ON COLOR ALONE:
- Status indicators: color + icon + text label (e.g. green circle + checkmark + "Complete").
- Error fields: red border + error icon + error message text.
- Charts/graphs: use patterns, shapes, or labels alongside color coding.
- Colorblindness: avoid red/green as the sole differentiator — use red/blue or add shapes.

SYSTEM ADAPTIVE COLORS:
- .primary: adapts to light/dark automatically — use for main text.
- .secondary: lighter text for subtitles, metadata.
- Color(.systemBackground): adapts to system appearance.
- These work well for structural elements; use AppTheme for brand colors.

DARK MODE COLOR PAIRING:
- Every custom color must have both light and dark variants.
- Light mode: dark text on light backgrounds.
- Dark mode: light text on dark backgrounds.
- Both variants must independently meet contrast requirements.
- Test both modes — a color that works in light may fail in dark.

APPTHEME COLOR PATTERNS:
- Use Color(light:dark:) extension when app has appearance switching.
- Use plain Color(hex:) when no dark mode support.
- Define semantic tokens: AppTheme.Colors.primary, .surface, .error, .success.
- NEVER use raw hex strings in views — always reference AppTheme tokens.

TEXT ON IMAGES/GRADIENTS:
- Add a dark overlay (.black.opacity(0.4)) before placing white text on images.
- Or use .shadow(color: .black.opacity(0.3), radius: 2) on text.
- Never place light text on light images without contrast treatment.

OPACITY GUIDELINES:
- Avoid text below .opacity(0.6) — fails contrast requirements.
- Disabled state: use .disabled() modifier (auto-handles opacity correctly).
- Placeholder text: use .foregroundStyle(.secondary) instead of manual opacity.

### references/ios-rules/components.md

---
description: "Implementation rules for UI component patterns (buttons, cards, inputs, loading)"
---
# Component Patterns

BUTTON HIERARCHY (one primary per screen/section):

| Level      | Style                | Use Case                          | Code                                              |
|------------|----------------------|-----------------------------------|----------------------------------------------------|
| Primary    | .borderedProminent   | Main action (Save, Submit, Start) | .buttonStyle(.borderedProminent).controlSize(.large)|
| Secondary  | .bordered            | Alternative action (Cancel, Edit) | .buttonStyle(.bordered)                            |
| Tertiary   | .borderless          | Low-emphasis (Skip, Learn More)   | .buttonStyle(.borderless)                          |
| Destructive| .borderedProminent   | Delete, Remove                    | .buttonStyle(.borderedProminent).tint(.red)        |

- ONE .borderedProminent per screen/section — multiple primaries confuse the user.
- Full-width primary: .controlSize(.large).frame(maxWidth: .infinity).
- ALWAYS use Button() — never .onTapGesture for actions.
- Disabled buttons: .disabled(condition) — SwiftUI auto-handles opacity.

CARD DESIGN PATTERN:
```swift
VStack(alignment: .leading, spacing: AppTheme.Spacing.xSmall) {
    HStack {
        Image(systemName: "icon.name")
            .font(.title3)
            .foregroundStyle(AppTheme.Colors.primary)
        Spacer()
        Text("metadata")
            .font(.caption)
            .foregroundStyle(.secondary)
    }
    Text("Title")
        .font(.headline)
    Text("Description text goes here")
        .font(.subheadline)
        .foregroundStyle(.secondary)
}
.padding(AppTheme.Spacing.medium)
.background(AppTheme.Colors.surface)
.clipShape(RoundedRectangle(cornerRadius: AppTheme.Style.cornerRadius))
.shadow(color: .black.opacity(0.06), radius: 8, y: 4)
```

INPUT FIELD STATES:
- Normal: TextField with .textFieldStyle(.roundedBorder).
- Focused: @FocusState with visual highlight (border color change or underline).
- Error: red border + error message below field.
```swift
TextField("Email", text: $email)
    .textFieldStyle(.roundedBorder)
    .overlay(
        RoundedRectangle(cornerRadius: 8)
            .stroke(emailError != nil ? .red : .clear, lineWidth: 1)
    )
if let error = emailError {
    Text(error)
        .font(.caption)
        .foregroundStyle(.red)
}
```
- Disabled: .disabled(true) — auto grays out.
- Form grouping: use Form or GroupBox for related fields.

LOADING STATES:

| Pattern           | Use Case                          | Code                                    |
|-------------------|-----------------------------------|-----------------------------------------|
| Inline spinner    | Button action, single item        | ProgressView().controlSize(.small)      |
| Full-screen       | Initial data load                 | ProgressView("Loading...")              |
| Pull-to-refresh   | List refresh                      | .refreshable { await refresh() }        |
| Skeleton          | Content placeholder               | .redacted(reason: .placeholder)         |
| Overlay           | Blocking operation                | .overlay { if loading { ProgressView() } } |

- Disable the triggering button while loading to prevent double-taps.
- Show loading for operations > 300ms. Instant operations need no indicator.

BADGE/CHIP PATTERN:
```swift
Text("Label")
    .font(.caption)
    .fontWeight(.medium)
    .padding(.horizontal, 8)
    .padding(.vertical, 4)
    .background(AppTheme.Colors.primary.opacity(0.15))
    .foregroundStyle(AppTheme.Colors.primary)
    .clipShape(Capsule())
```

TOGGLE/SWITCH:
- Use Toggle for binary settings with immediate effect.
- Label must clearly describe the ON state.
- Group related toggles in a Section with a header.

PICKER PATTERNS:
- 2-4 options: Picker with .segmentedStyle.
- 5+ options: Picker with default menu style or NavigationLink to selection list.
- Date selection: DatePicker with appropriate displayedComponents.

EMPTY STATES:
- Always use ContentUnavailableView for empty lists/collections.
- Include: icon (SF Symbol), title, description, and action button if applicable.
- Never show a blank screen — empty state guides the user to the first action.

DIVIDERS:
- Use sparingly — prefer spacing to create visual separation.
- In lists: SwiftUI List provides dividers automatically.
- Custom dividers: Divider() with .padding(.horizontal) for inset style.

### references/ios-rules/dark_mode.md

---
description: "Implementation rules for dark mode"
---
# Dark Mode

DARK/LIGHT MODE:
- 3-way picker (system/light/dark) is the standard pattern:
  @AppStorage("appearance") private var appearance: String = "system"
  private var preferredColorScheme: ColorScheme? {
      switch appearance { case "light": return .light; case "dark": return .dark; default: return nil }
  }
  .preferredColorScheme(preferredColorScheme)    // on outermost container in @main app
- CRITICAL: .preferredColorScheme() MUST be in the root @main app, NOT just in the settings view.
- System option: .preferredColorScheme(nil) follows device setting.
- Settings screen: Picker with light/dark/system options writing to @AppStorage("appearance").

ADAPTIVE THEME COLORS (no color assets needed):
- Switch ALL AppTheme palette colors from plain Color(hex:) to Color(light:dark:) with TWO hex values:
  static let background = Color(light: Color(hex: "#F8F9FA"), dark: Color(hex: "#1C1C1E"))
  static let surface = Color(light: Color(hex: "#FFFFFF"), dark: Color(hex: "#2C2C2E"))
- Color(light:dark:) uses UIColor(dynamicProvider:) — reacts to .preferredColorScheme() automatically.
- YOU decide the dark palette based on app mood — user does not specify dark colors.
- Dark palette guidelines: darken backgrounds (#1C1C1E, #2C2C2E), lighten/brighten accents slightly, use Color.primary/Color.secondary for text.
- AppTheme MUST include the Color(light:dark:) extension (see shared constraints).

### references/ios-rules/design-system.md

---
description: "Design system rules - AppTheme pattern, system fonts, SF Symbols, spacing conventions"
---
# Design System Rules

## AppTheme Pattern
Every app **MUST** use a centralized theme with **nested enums** for `Colors`, `Fonts`, and `Spacing`. Do NOT use a flat enum with top-level static properties.

```swift
// REQUIRED — always use nested enums
import SwiftUI

enum AppTheme {
    enum Colors {
        static let accent = Color.blue       // one accent per app
        static let textPrimary = Color.primary
        static let textSecondary = Color.secondary
        static let background = Color(.systemBackground)
        static let surface = Color(.secondarySystemBackground)
        static let cardBackground = Color(.secondarySystemGroupedBackground)
    }

    enum Fonts {
        static let largeTitle = Font.largeTitle
        static let title = Font.title
        static let headline = Font.headline
        static let body = Font.body
        static let caption = Font.caption
    }

    enum Spacing {
        static let small: CGFloat = 8
        static let medium: CGFloat = 16
        static let large: CGFloat = 24
        static let cornerRadius: CGFloat = 12
    }
}
```

```swift
// FORBIDDEN — never use flat structure
enum AppTheme {
    static let accentColor = Color.blue   // ❌ wrong
    static let spacing: CGFloat = 8       // ❌ wrong
}
```

Reference as: `AppTheme.Colors.accent`, `AppTheme.Fonts.headline`, `AppTheme.Spacing.medium`

## Typography
- **System fonts only** — use SwiftUI font styles: `.largeTitle`, `.title`, `.headline`, `.body`, `.caption`
- No custom fonts, no downloaded fonts
- Use `AppTheme.Fonts` for consistent sizing

## Icons (SF Symbols)
- **SF Symbols only** for all icons — required for every list row, button, empty state, and tab
- Reference via `Image(systemName: "symbol.name")`
- Pick domain-appropriate symbols (e.g. "checkmark.circle.fill" for todos, "note.text" for notes, "heart.fill" for favorites)
- Use `.symbolRenderingMode(.hierarchical)` or `.symbolRenderingMode(.palette)` for visual depth
- No custom icon assets unless the app concept specifically requires them

## Colors
- **One accent color** that fits the app's purpose
- Use semantic colors: `.primary`, `.secondary`, `Color(.systemBackground)`
- Do NOT add dark mode support, colorScheme checks, or custom dark/light color handling unless the user explicitly requests it

## Spacing Standards
- **16pt** standard padding (outer margins, section spacing)
- **8pt** compact spacing (between related elements)
- **24pt** large spacing (between major sections)
- Use `AppTheme.Spacing` constants throughout

## Empty States
Every list or collection MUST have an empty state. Use `ContentUnavailableView` (iOS 17+) for a polished look:

```swift
// Required — show when collection is empty
if items.isEmpty {
    ContentUnavailableView(
        "No Notes Yet",
        systemImage: "note.text",
        description: Text("Tap + to create your first note")
    )
} else {
    // Show the list
}
```

For custom empty states, use a styled VStack with SF Symbol + descriptive text:

```swift
VStack(spacing: 16) {
    Image(systemName: "tray")
        .font(.system(size: 48))
        .foregroundStyle(.secondary)
    Text("Nothing here yet")
        .font(.title3)
    Text("Add your first item to get started")
        .font(.subheadline)
        .foregroundStyle(.secondary)
}
```

## Animations
Use subtle, purposeful animations for state changes and list mutations:

```swift
// Toggle/complete actions — spring animation
withAnimation(.spring) {
    item.isComplete.toggle()
}

// List insertions/removals — combine opacity + scale
.transition(.opacity.combined(with: .scale))

// Numeric text changes
.contentTransition(.numericText())

// Filter/tab changes
.animation(.default, value: selectedFilter)
```

Rules:
- **Always** use `withAnimation(.spring)` for toggle/complete state changes
- **Always** add `.transition(.opacity.combined(with: .scale))` for list add/remove
- **Never** add gratuitous motion that slows down interaction
- Keep animations subtle — `.spring` and `.default` curves only

### references/ios-rules/feedback_states.md

---
description: "Implementation rules for loading states, error handling, and user feedback"
---
# Feedback States

LOADING PATTERNS:

1. Inline button spinner (action on single element):
```swift
Button {
    Task { await save() }
} label: {
    if isSaving {
        ProgressView()
            .controlSize(.small)
    } else {
        Text("Save")
    }
}
.disabled(isSaving)
```

2. Full-screen loading (initial data load):
```swift
if isLoading {
    ProgressView("Loading...")
} else {
    ContentView()
}
```

3. Skeleton loading (content placeholders):
```swift
ForEach(Item.sampleData) { item in
    ItemRow(item: item)
}
.redacted(reason: .placeholder)
```

4. Pull-to-refresh (list content):
```swift
List { ... }
    .refreshable { await viewModel.refresh() }
```

5. Overlay loading (blocking operation):
```swift
.overlay {
    if isProcessing {
        ZStack {
            Color.black.opacity(0.3)
            ProgressView()
                .controlSize(.large)
                .tint(.white)
        }
        .ignoresSafeArea()
    }
}
```

LOADING RULES:
- Show indicator for operations > 300ms.
- ALWAYS disable the triggering button while loading (prevents double-taps).
- Never block the entire UI for a partial operation — use inline spinner.
- Match loading style to scope: button-level → inline, screen-level → full-screen.

ERROR HANDLING UI:

1. Inline validation (below form fields):
```swift
if let error = emailError {
    HStack(spacing: 4) {
        Image(systemName: "exclamationmark.circle.fill")
        Text(error)
    }
    .font(.caption)
    .foregroundStyle(.red)
}
```

2. Alert for blocking errors (require user acknowledgment):
```swift
.alert("Error", isPresented: $showError) {
    Button("Retry") { Task { await retry() } }
    Button("Cancel", role: .cancel) { }
} message: {
    Text(errorMessage)
}
```

3. Banner for non-blocking errors (dismissible):
```swift
if let error = bannerError {
    HStack {
        Image(systemName: "exclamationmark.triangle.fill")
            .foregroundStyle(.orange)
        Text(error)
            .font(.subheadline)
        Spacer()
        Button("Dismiss") { bannerError = nil }
            .font(.caption)
    }
    .padding(AppTheme.Spacing.small)
    .background(.orange.opacity(0.1))
    .clipShape(RoundedRectangle(cornerRadius: 8))
    .padding(.horizontal, AppTheme.Spacing.medium)
}
```

ERROR HANDLING RULES:
- Inline validation: show immediately as user types or on field blur.
- Alert: use for errors that block progress (network failure, permission denied).
- Banner: use for non-critical errors (sync failed, partial data).
- ALWAYS provide a retry path — never leave users stuck.
- Error messages: describe what happened + what the user can do.

SUCCESS FEEDBACK:
- Haptic: UINotificationFeedbackGenerator().notificationOccurred(.success).
- Visual: brief animation (checkmark, scale bounce, color flash).
- NEVER use modal alert for success — too disruptive.
- Subtle confirmation: toast, inline checkmark, or haptic alone.
```swift
// Brief success animation
withAnimation(.spring(response: 0.3)) {
    showSuccess = true
}
DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) {
    withAnimation { showSuccess = false }
}
```

DISABLED STATE:
- .disabled(condition) — SwiftUI auto-handles opacity reduction.
- Always explain WHY something is disabled (tooltip, caption text, or label).
- Example: "Fill in all required fields to continue" below a disabled button.
- Don't hide actions — show them disabled with explanation.

NETWORK/SYSTEM ERROR PATTERN (ViewModel):
```swift
@MainActor @Observable
class ItemViewModel {
    var items: [Item] = []
    var isLoading = false
    var error: String?

    func loadItems() async {
        isLoading = true
        error = nil
        do {
            items = try await fetchItems()
        } catch {
            self.error = "Couldn't load items. Pull to refresh to try again."
        }
        isLoading = false
    }
}
```

EMPTY VS ERROR VS LOADING:
- Loading: ProgressView or .redacted skeleton.
- Empty (no data yet): ContentUnavailableView with action to create first item.
- Error (load failed): error message + retry button.
- These are three distinct states — never conflate them.

### references/ios-rules/file-structure.md

---
description: "File organization rules - max 150 lines, body as TOC of computed properties, extension splitting"
---
# File Structure Rules

## Line Limit
- **Target**: 150 lines per file — aim for this
- **Hard limit**: 200 lines — files exceeding 200 lines MUST be split using extensions (`View+Sections.swift`)
- Files between 150-200 lines are acceptable if splitting would hurt readability

## Body as Table of Contents
The `body` property should read like a table of contents — only referencing computed properties, not containing implementation:

```swift
// Good
var body: some View {
    VStack {
        headerSection
        contentSection
        footerSection
    }
}

// Bad — implementation directly in body
var body: some View {
    VStack {
        HStack {
            Image(systemName: "person")
            Text(user.name)
                .font(.headline)
            Spacer()
            Button("Edit") { showEdit = true }
        }
        // ... 80+ more lines
    }
}
```

## Extension Splitting Pattern
When a view grows beyond 150 lines, split into extensions by section:

```swift
// ProfileView.swift — main file
struct ProfileView: View {
    @State var viewModel: ProfileViewModel

    var body: some View {
        ScrollView {
            headerSection
            statsSection
            settingsSection
        }
    }
}

// ProfileView+Sections.swift — extracted sections
extension ProfileView {
    var headerSection: some View { ... }
    var statsSection: some View { ... }
    var settingsSection: some View { ... }
}
```

## Directory Structure
```
Models/              → Data model structs (with static sampleData)
Theme/               → AppTheme.swift only
Features/<Name>/     → Co-locate View + ViewModel (e.g. Features/TodoList/TodoListView.swift)
Features/Common/     → Shared reusable views used by multiple features
App/                 → @main app entry point only
```

- NEVER use flat `Views/`, `ViewModels/`, or `Components/` top-level directories
- Every View and its ViewModel MUST live under `Features/<FeatureName>/`
- Shared components go under `Features/Common/`

## One Type Per File
- Each file contains exactly one primary type (struct, class, or enum)
- Extensions of the same type may live in separate files
- File name matches the type name: `ProfileView.swift` for `struct ProfileView`

## Naming Conventions
- Views: `{Feature}View.swift` (e.g., `NotesListView.swift`)
- ViewModels: `{Feature}ViewModel.swift` (e.g., `NotesListViewModel.swift`)
- Models: `{ModelName}.swift` (e.g., `Note.swift`)
- Theme: `AppTheme.swift`
- App entry: `{AppName}App.swift`

### references/ios-rules/forbidden-patterns.md

---
description: "Forbidden patterns - no networking, no third-party packages, no type re-declarations; UIKit only when required"
---
# Forbidden Patterns

## Networking — BANNED
- No `URLSession`, no `Alamofire`, no REST clients
- No API calls of any kind
- No `async let` URL fetches
- The app is fully on-device

## UIKit — AVOID BY DEFAULT
- Prefer SwiftUI-first architecture
- `UIKit` imports are allowed only when a required feature has no viable SwiftUI equivalent
- `UIViewRepresentable` / `UIViewControllerRepresentable` are allowed only as minimal bridges for those required UIKit features
- No Storyboards, no XIBs, no Interface Builder

## Third-Party Packages — BANNED
- No SPM (Swift Package Manager) dependencies
- No CocoaPods
- No Carthage
- Use only Apple-native frameworks

## CoreData — BANNED
- Use **SwiftData** instead of CoreData
- No `NSManagedObject`, no `NSPersistentContainer`
- No `.xcdatamodeld` files

## Authentication & Cloud — BANNED
- No authentication screens, login flows, or token management
- No CloudKit, no iCloud sync
- No push notifications
- No Firebase, no Supabase, no backend services

## Type Re-declarations — BANNED
- **NEVER** re-declare types that exist in other project files
- **NEVER** re-declare types from SwiftUI/Foundation (`Color`, `CGPoint`, `Font`, etc.)
- Import the module or file that defines the type
- Each type must be defined in **exactly one file**

```swift
// BANNED — re-declaring Color enum that SwiftUI already provides
enum Color {
    case red, blue, green
}

// BANNED — re-declaring a model that exists in Models/Note.swift
struct Note {
    var title: String
}

// CORRECT — import and use the existing type
import SwiftUI  // provides Color
// Note is already defined in Models/Note.swift, just reference it
```

### references/ios-rules/foundation_models.md

---
description: "Implementation rules for foundation models"
---
# Foundation Models

APPLE ON-DEVICE AI (FoundationModels — iOS 26+):
FRAMEWORK: import FoundationModels

AVAILABILITY CHECK (MANDATORY — model may not be available on all devices):
guard case .available = SystemLanguageModel.default.availability else {
    // Show "This feature requires Apple Intelligence" message
    return
}

BASIC TEXT GENERATION:
let session = LanguageModelSession()
let response = try await session.respond(to: "Summarize this text: \(userText)")
print(response.content)

STREAMING GENERATION:
let stream = session.streamResponse(to: prompt)
for try await partial in stream {
    displayText += partial.text
}

STRUCTURED OUTPUT with @Generable:
@Generable
struct RecipeSuggestion {
    @Guide(description: "Name of the dish") var name: String
    @Guide(description: "Estimated prep time in minutes") var prepTime: Int
    @Guide(description: "Main ingredients") var ingredients: [String]
}

let session = LanguageModelSession()
let recipe: RecipeSuggestion = try await session.respond(
    to: "Suggest a quick pasta dish",
    generating: RecipeSuggestion.self
)

SESSION INSTRUCTIONS (system prompt):
let session = LanguageModelSession(instructions: "You are a helpful cooking assistant. Keep responses concise.")

GUARDRAILS:
- Model output is filtered by Apple's safety system
- No internet required — fully on-device
- Context window is limited (~4K tokens typical) — keep prompts concise
- Use session.respond() for single turns, keep session for multi-turn conversations

### references/ios-rules/gestures.md

---
description: "Implementation rules for iOS gesture patterns and user interactions"
---
# Gestures

STANDARD GESTURE TABLE:

| Gesture    | SwiftUI API           | Use Case                         |
|------------|-----------------------|----------------------------------|
| Tap        | Button()              | Primary actions, navigation      |
| Long press | .contextMenu          | Secondary actions, previews      |
| Swipe      | .swipeActions         | List row actions (delete, edit)  |
| Drag       | .draggable/.dropDest  | Reorder, drag-and-drop           |
| Pull       | .refreshable          | Refresh content                  |
| Pinch      | MagnifyGesture        | Zoom images/maps                 |
| Rotate     | RotateGesture         | Rotate content                   |

BUTTON VS ONTAPGESTURE:
- ALWAYS use Button() for tappable UI elements. Never .onTapGesture on Text/Image/VStack.
- Button provides: accessibility labels, hit testing, highlight states, VoiceOver support.
- .onTapGesture only for non-button interactions (dismiss, background tap).

SWIPE ACTIONS (list rows):
- Trailing side: destructive actions (delete, archive).
- Leading side: positive/toggle actions (pin, favorite, mark read).
- Use .tint() to color-code actions.
- Destructive actions: .role(.destructive) for red styling.
```swift
.swipeActions(edge: .trailing, allowsFullSwipe: true) {
    Button(role: .destructive) {
        deleteItem(item)
    } label: {
        Label("Delete", systemImage: "trash")
    }
}
.swipeActions(edge: .leading) {
    Button {
        toggleFavorite(item)
    } label: {
        Label(item.isFavorite ? "Unfavorite" : "Favorite",
              systemImage: item.isFavorite ? "star.slash" : "star.fill")
    }
    .tint(.yellow)
}
```

CONTEXT MENUS:
- Use for secondary actions on any element (not just list rows).
- Group related actions, use Divider() between groups.
- Destructive actions go LAST with .role(.destructive).
```swift
.contextMenu {
    Button("Edit", systemImage: "pencil") { edit(item) }
    Button("Share", systemImage: "square.and.arrow.up") { share(item) }
    Divider()
    Button("Delete", systemImage: "trash", role: .destructive) { delete(item) }
}
```

GESTURE PRIORITY:
- Default: child gestures take priority over parent.
- .highPriorityGesture(): parent gesture overrides child.
- .simultaneousGesture(): both recognize at the same time.
- Use .simultaneousGesture for scroll + pinch zoom combinations.

HAPTIC FEEDBACK PAIRING:
- Tap actions: UIImpactFeedbackGenerator(style: .light) for subtle confirmation.
- Toggle/switch: UIImpactFeedbackGenerator(style: .medium).
- Destructive action: UINotificationFeedbackGenerator().notificationOccurred(.warning).
- Success completion: UINotificationFeedbackGenerator().notificationOccurred(.success).
- Selection change (picker/list): UISelectionFeedbackGenerator().selectionChanged().
- Drag start/end: UIImpactFeedbackGenerator(style: .medium).

CONFIRMATION FOR DESTRUCTIVE ACTIONS:
- Always confirm before destructive actions (delete, remove, clear all).
- Use .confirmationDialog for choices, .alert for single confirmation.
```swift
.confirmationDialog("Delete Item?", isPresented: $showDelete) {
    Button("Delete", role: .destructive) { delete(item) }
    Button("Cancel", role: .cancel) { }
}
```

PULL-TO-REFRESH:
- Use .refreshable {} on List or ScrollView for refresh.
- SwiftUI handles the indicator automatically.
- The closure should be async — SwiftUI shows/hides spinner based on task completion.

SCROLL GESTURES:
- ScrollView handles scroll automatically.
- .scrollDismissesKeyboard(.interactively) for forms with keyboard.
- .scrollIndicators(.hidden) only when indicators are visually distracting.

### references/ios-rules/haptics.md

---
description: "Implementation rules for haptics"
---
# Haptics

HAPTIC FEEDBACK:
- UIImpactFeedbackGenerator(style: .medium).impactOccurred() for simple taps
- UINotificationFeedbackGenerator().notificationOccurred(.success/.warning/.error) for outcomes
- UISelectionFeedbackGenerator().selectionChanged() for selection changes
- CoreHaptics for custom patterns: CHHapticEngine + CHHapticEvent
- Always check CHHapticEngine.capabilitiesForHardware().supportsHaptics
- Prepare generator before use: generator.prepare() for lower latency

### references/ios-rules/healthkit.md

---
description: "Implementation rules for healthkit"
---
# Healthkit

HEALTHKIT:
- import HealthKit; HKHealthStore()
- Check availability: HKHealthStore.isHealthDataAvailable()
- Request auth: healthStore.requestAuthorization(toShare:read:)
- Requires NSHealthShareUsageDescription + NSHealthUpdateUsageDescription (add CONFIG_CHANGES)
- Requires com.apple.developer.healthkit entitlement (add CONFIG_CHANGES)
- Query: HKSampleQuery, HKStatisticsQuery for aggregated data
- Common types: HKQuantityType(.stepCount), .heartRate, .activeEnergyBurned

### references/ios-rules/live_activities.md

---
description: "Implementation rules for live activities"
---
# Live Activities

LIVE ACTIVITIES (ActivityKit + Dynamic Island):
FRAMEWORK: import ActivityKit

SETUP:
- Requires separate extension target (kind: "live_activity" in plan extensions array)
- NSSupportsLiveActivities: YES is auto-configured on the main app target in project.yml
- AppGroup entitlements are auto-configured for data sharing between app and extension

ATTRIBUTES (define in Shared/ directory so both app and extension compile it):
struct DeliveryAttributes: ActivityAttributes {
    public struct ContentState: Codable, Hashable {
        var status: String       // Mutable: changes during the activity
        var progress: Double
    }
    var orderID: String          // Static: set at start, cannot change
}

STARTING AN ACTIVITY (in app):
let attributes = DeliveryAttributes(orderID: "123")
let initialState = DeliveryAttributes.ContentState(status: "Preparing", progress: 0.0)
let content = ActivityContent(state: initialState, staleDate: nil)
let activity = try Activity.request(attributes: attributes, content: content)

UPDATING AN ACTIVITY:
let updatedState = DeliveryAttributes.ContentState(status: "On the way", progress: 0.6)
let updatedContent = ActivityContent(state: updatedState, staleDate: nil)
await activity.update(updatedContent)

ENDING AN ACTIVITY:
await activity.end(nil, dismissalPolicy: .immediate)

LOCK SCREEN / DYNAMIC ISLAND UI (in extension):
struct DeliveryLiveActivityView: View {
    let context: ActivityViewContext<DeliveryAttributes>
    var body: some View {
        HStack { Text(context.state.status); ProgressView(value: context.state.progress) }
    }
}

struct DeliveryWidget: Widget {
    var body: some WidgetConfiguration {
        ActivityConfiguration(for: DeliveryAttributes.self) { context in
            DeliveryLiveActivityView(context: context)                  // Lock Screen
        } dynamicIsland: { context in
            DynamicIsland {
                DynamicIslandExpandedRegion(.leading) { Text(context.state.status) }
                DynamicIslandExpandedRegion(.trailing) { ProgressView(value: context.state.progress) }
            } compactLeading: {
                Image(systemName: "bicycle")
            } compactTrailing: {
                Text("\(Int(context.state.progress * 100))%")
            } minimal: {
                ProgressView(value: context.state.progress)
            }
        }
    }
}

MANDATORY FILES (every live activity extension MUST have ALL of these):
1. {Name}Bundle.swift — @main WidgetBundle entry point. Without this, the extension has no entry point → linker error "undefined symbol: _main" → CodeSign failure.
2. LiveActivityWidget.swift — Widget struct with ActivityConfiguration(for: Attributes.self) for Lock Screen and Dynamic Island UI.
3. (Optional) Intents.swift — AppIntents for interactive buttons (complete, skip, etc.).

SHARED TYPES (CRITICAL):
- ActivityAttributes struct MUST be defined in Shared/ directory (NOT in main app's Models/). Both the main app and the live activity extension compile Shared/, so the type is visible to both. Defining it only in the main app causes "Cannot find type in scope" in the extension.

SWIFT 6 CONCURRENCY:
- AppIntent static properties MUST use "static let" (not "static var"). Mutable global state violates Swift 6 concurrency rules.
- LiveActivityService (if @MainActor) → all ViewModels calling it must also be @MainActor.

PUSH-TO-START: Use APNs with activity-update payload to start activities remotely (advanced, requires server).

### references/ios-rules/localization.md

---
description: "Implementation rules for localization"
---
# Localization

LOCALIZATION (.strings files + RTL/LTR + Language Switching):

FORBIDDEN PATTERNS (CRITICAL — violation = broken app):
- NEVER hardcode translations with if/else or switch on language code. Example of FORBIDDEN code:
  if appLanguage == "ar" { Text("الإعدادات") } else { Text("Settings") }
  switch language { case "ar": return "بحث" default: return "Search" }
- NEVER build a manual translation dictionary/map in code (e.g., let translations = ["en": "Settings", "ar": "الإعدادات"]).
- NEVER use ternary operators to pick translated strings: Text(isArabic ? "الإعدادات" : "Settings").
- These patterns bypass Apple's localization system, break when new languages are added, and ignore the environment locale.
- The ONLY correct approach: use string literals in views — Text("Settings"), Button("Save"), .navigationTitle("Dashboard") — and let Localizable.strings handle translations.
- The deployment pipeline generates .strings files automatically. Your code must ONLY contain English string literals.

.strings FILE GENERATION:
- When localization is requested, generate Resources/{lang}.lproj/Localizable.strings for EACH language.
- File format: standard Apple .strings — one "key" = "translation"; per line.
- KEYS MUST BE THE ENGLISH TEXT ITSELF. Example: "Settings" = "Settings"; (en), "Settings" = "الإعدادات"; (ar). NOT snake_case like "settings_title".
- This means Text("Settings") in code auto-localizes because the key IS the English text.
- English .strings: identity mapping (key = value). Other languages: key = translated value.
- ALL user-facing strings MUST have a key: Text(), Button(), Label(), Toggle(), navigationTitle(), Section(), alert titles/messages, ContentUnavailableView labels, placeholder text.

CRITICAL — localization key usage rules:

Rule 1 — String LITERALS in views are auto-localized:
  Text("settings_title"), .navigationTitle("dashboard_title"), Label("tab_workouts", systemImage: "icon")
  SwiftUI treats these as LocalizedStringKey and looks them up using the environment locale.

Rule 2 — String VARIABLES are NOT auto-localized:
  let key = "settings_title"; Text(key) — shows raw key text. This is the #1 localization bug.
  FIX: Text(LocalizedStringKey(key))

Rule 3 — Computed properties returning keys for display:
  If a switch/computed property returns a key as String (e.g. "metric_steps"), and you pass it to Text(label), it will NOT be localized.
  FIX: Return LocalizedStringKey instead of String from the computed property.

Rule 4 — NEVER use String(localized:) in view parameters:
  Text(String(localized: "key")) resolves against SYSTEM locale, NOT the environment locale. Runtime language switching breaks.

Rule 5 — EVERY key in code must exist in EVERY .strings file. Missing key = raw key shown to user.

- Sample data strings stay as plain String — they are demo content, not translatable.

CONFIG_CHANGES FOR LOCALIZATIONS:
- CONFIG_CHANGES MUST include "localizations": ["en", "ar", "es"] (list of all language codes).
- The client reads this to register knownRegions in the Xcode .pbxproj and create .lproj file references.

LANGUAGE SELECTION & SWITCHING:
- Root view: @AppStorage("appLanguage") private var appLanguage: String = "en"
- Root @main app MUST apply .id(appLanguage) on RootView AND set locale/layoutDirection:
  private var layoutDirection: LayoutDirection {
      ["ar", "he", "fa", "ur"].contains(appLanguage) ? .rightToLeft : .leftToRight
  }
  RootView()
      .id(appLanguage)    // MANDATORY: forces full view rebuild on language change
      .environment(\.locale, Locale(identifier: appLanguage))
      .environment(\.layoutDirection, layoutDirection)
- .id(appLanguage) is CRITICAL — without it, changing language causes mirrored/broken layouts because SwiftUI animates the layout direction change instead of rebuilding. With .id(), the entire view tree is destroyed and recreated cleanly.
- Setting locale ALONE does NOT flip layout to RTL. You MUST set layoutDirection explicitly.
- RTL languages: Arabic (ar), Hebrew (he), Persian/Farsi (fa), Urdu (ur).
- App restart NOT needed — .id(appLanguage) forces a full view rebuild when @AppStorage changes.
- Settings screen: add a language picker (Picker or List with checkmark) that writes to @AppStorage("appLanguage").
- Display language name: Locale(identifier: code).localizedString(forLanguageCode: code) ?? code

RTL / LTR LAYOUT DIRECTION:
- .environment(\.layoutDirection) MUST be set explicitly — .environment(\.locale) does NOT set it automatically.
- Use .leading/.trailing (never .left/.right) for alignment, padding, edges.
- Icons that represent direction (back arrows, chevrons, progress bars) MUST call .flipsForRightToLeftLayoutDirection(true).
- Decorative/universal icons (checkmarks, stars, hearts) must NOT flip.
- Text alignment: always use .leading — SwiftUI resolves it to left or right based on layoutDirection.
- Padding/spacing: always use .leading/.trailing edges, never .left/.right (Edge.Set).

LOCALE-AWARE FORMATTING:
- Dates: use .formatted(date:time:) or Text(date, format:) — automatically adapts to user's locale/calendar.
- Numbers: use .formatted() or Text(number, format: .number) — respects locale decimal/grouping separators.
- Currency: use .formatted(.currency(code:)) — locale-aware symbol placement and formatting.
- Measurements: use Measurement + MeasurementFormatter for locale-appropriate units.
- NEVER manually format dates/numbers with hardcoded separators or patterns.

TESTING RTL IN PREVIEWS:
- Add preview with RTL locale: .environment(\.locale, Locale(identifier: "ar")) and .environment(\.layoutDirection, .rightToLeft)
- Verify: text alignment flips, HStack order reverses, directional icons mirror, padding sides swap.

### references/ios-rules/maps.md

---
description: "Implementation rules for maps"
---
# Maps

MAPS & LOCATION:
- import MapKit; use Map(position:) { } for SwiftUI maps
- Annotation("Label", coordinate:) { } for custom map pins
- MapCircle, MapPolyline for overlays
- CLLocationManager for user location — requires NSLocationWhenInUseUsageDescription (add CONFIG_CHANGES)
- @State private var position: MapCameraPosition = .automatic
- MKLocalSearch for place search; MKDirections for routing
- .mapControls { MapUserLocationButton(); MapCompass() }

OVERLAY PATTERNS ON MAP VIEWS:
- Map() with .ignoresSafeArea() fills screen edge-to-edge (behind status bar and home indicator)
- For overlays on a map (search bar, header, floating buttons), use .safeAreaInset(edge:) on the Map:
  Map(position: $position) { ... }
      .ignoresSafeArea()
      .safeAreaInset(edge: .top) {
          HeaderView()
              .padding(.horizontal)
              .background(.ultraThinMaterial)
      }
      .safeAreaInset(edge: .bottom) {
          ActionBar()
              .padding()
              .background(.ultraThinMaterial)
      }
- NEVER use ZStack { Map(); VStack { overlay }.padding(.top, 60) } — magic numbers break on different devices
- .mapControls positions built-in controls (compass, user location) inside safe area automatically
- For floating action buttons, use .overlay(alignment: .bottomTrailing) with .padding() — overlay respects safe area by default

### references/ios-rules/mvvm-architecture.md

---
description: "MVVM architecture rules - @Observable ViewModels with in-memory data by default, View responsibilities, data access patterns"
---
# MVVM Architecture Rules

## ViewModel Pattern (In-Memory Default)
Every ViewModel follows this exact pattern:

```swift
import SwiftUI

@Observable
@MainActor
class NotesListViewModel {
    var notes: [Note] = Note.sampleData
    var searchText = ""

    var filteredNotes: [Note] {
        if searchText.isEmpty { return notes }
        return notes.filter { $0.title.localizedCaseInsensitiveContains(searchText) }
    }

    func addNote(title: String) {
        let note = Note(title: title)
        notes.insert(note, at: 0)
    }

    func deleteNote(_ note: Note) {
        notes.removeAll { $0.id == note.id }
    }
}
```

## ViewModel Rules
- Annotate with `@Observable` and `@MainActor`
- ViewModel files contain **ONLY** the `@Observable` class — no other type declarations
- Handle business logic: CRUD, filtering, sorting, validation
- Initialize data arrays from model's `static sampleData` so app looks alive on first launch
- May import `SwiftUI` and `UIKit` when needed for framework types, animation helpers, or required platform bridges
- Must NOT contain Views, `UIView`/`UIViewController` declarations, `body`, or `#Preview`

## View Responsibilities
- Views own `@State` for **local UI state** (sheet presented, text field binding, animation flags)
- Views reference ViewModels via `@State var viewModel = SomeViewModel()`
- Every View file **MUST** include a `#Preview` block with sample data

## Data Access Patterns
| What | Where | How |
|------|-------|-----|
| App data (default) | ViewModel | In-memory arrays initialized from sampleData |
| Simple flags/settings | View or ViewModel | `@AppStorage` |
| Transient UI state | View | `@State` |
| Persistent data (only if user asks) | ViewModel | SwiftData `@Query` / `modelContext` |

### references/ios-rules/navigation-patterns.md

---
description: "Navigation architecture rules - when to use NavigationStack, TabView, sheets, fullScreenCover"
---
# Navigation Pattern Rules

## Pattern Selection Guide

| Pattern | When to Use |
|---------|-------------|
| `NavigationStack` | Hierarchical drill-down (list → detail → edit) |
| `TabView` with `Tab` API | 3+ distinct top-level peer sections |
| `.sheet(item:)` | Creation forms, secondary actions, settings |
| `.fullScreenCover` | Immersive experiences (media player, onboarding) |
| `NavigationStack` + `.sheet` | Most MVPs with 2-4 features |

## NavigationStack
Use for hierarchical navigation with a back button:

```swift
NavigationStack {
    List(items) { item in
        NavigationLink(value: item) {
            ItemRow(item: item)
        }
    }
    .navigationDestination(for: Item.self) { item in
        ItemDetailView(item: item)
    }
    .navigationTitle("Items")
}
```

## TabView with Tab API
Use when the app has 3+ distinct, peer-level sections:

```swift
TabView {
    Tab("Home", systemImage: "house") {
        HomeView()
    }
    Tab("Search", systemImage: "magnifyingglass") {
        SearchView()
    }
    Tab("Profile", systemImage: "person") {
        ProfileView()
    }
}
```

## Sheets
Choose the right sheet variant based on context:

- **`.sheet(item:)`** — for editing or viewing an existing item (the item drives the sheet)
- **`.sheet(isPresented:)`** — acceptable for creation forms and simple actions (no item yet)

```swift
// Editing/viewing an existing item — use item-driven
@State private var editingItem: Item?

.sheet(item: $editingItem) { item in
    EditItemView(item: item)
}

// Creating a new item — isPresented is fine
@State private var showAddItem = false

.sheet(isPresented: $showAddItem) {
    AddItemView()
}
```

## Full Screen Cover
Use for immersive content that should cover the entire screen:

```swift
@State private var showOnboarding = false

.fullScreenCover(isPresented: $showOnboarding) {
    OnboardingView()
}
```

## Type-Safe Routing
Always use `navigationDestination(for:)` for type-safe routing:

```swift
// Define route types
.navigationDestination(for: Note.self) { note in
    NoteDetailView(note: note)
}
.navigationDestination(for: Category.self) { category in
    CategoryView(category: category)
}
```

### references/ios-rules/notification_service.md

---
description: "Implementation rules for notification service"
---
# Notification Service

NOTIFICATION SERVICE EXTENSION:
SETUP: Requires separate extension target (kind: "notification_service" in plan extensions array).
Used to modify rich push notification content before display (add images, decrypt payload, etc.).

PRINCIPAL CLASS (in extension):
class NotificationService: UNNotificationServiceExtension {
    var contentHandler: ((UNNotificationContent) -> Void)?
    var bestAttemptContent: UNMutableNotificationContent?

    override func didReceive(_ request: UNNotificationRequest,
                             withContentHandler contentHandler: @escaping (UNNotificationContent) -> Void) {
        self.contentHandler = contentHandler
        bestAttemptContent = (request.content.mutableCopy() as? UNMutableNotificationContent)

        guard let bestAttemptContent else { contentHandler(request.content); return }

        // Modify content here — e.g., download and attach image
        if let urlString = request.content.userInfo["image_url"] as? String,
           let url = URL(string: urlString) {
            downloadAndAttach(url: url, to: bestAttemptContent) { modified in
                contentHandler(modified)
            }
        } else {
            bestAttemptContent.title = "[Modified] " + bestAttemptContent.title
            contentHandler(bestAttemptContent)
        }
    }

    override func serviceExtensionTimeWillExpire() {
        // Called just before extension is killed — deliver best attempt
        if let contentHandler, let bestAttemptContent {
            contentHandler(bestAttemptContent)
        }
    }
}

ADDING ATTACHMENT:
func downloadAndAttach(url: URL, to content: UNMutableNotificationContent, completion: @escaping (UNNotificationContent) -> Void) {
    URLSession.shared.downloadTask(with: url) { localURL, _, _ in
        if let localURL, let attachment = try? UNNotificationAttachment(identifier: "image", url: localURL) {
            content.attachments = [attachment]
        }
        completion(content)
    }.resume()
}

### references/ios-rules/notifications.md

---
description: "Implementation rules for notifications"
---
# Notifications

NOTIFICATIONS (LOCAL — no server needed):

FRAMEWORK: UserNotifications — UNUserNotificationCenter.current()

PERMISSION STATES (CRITICAL — must handle ALL four states):
1. NOT DETERMINED: Call .requestAuthorization(options: [.alert, .badge, .sound]). System shows dialog.
2. AUTHORIZED: Schedule notifications normally.
3. DENIED: App CANNOT re-request permission. Must redirect user to System Settings.
4. PROVISIONAL: Quiet notifications — treat as authorized.

PERMISSION IS SYSTEM-CONTROLLED (CRITICAL):
- Notification authorization is owned by the SYSTEM, not the app.
- Once the user denies, the app has NO way to re-request — only the user can re-enable in System Settings.
- To open System Settings: UIApplication.shared.open(URL(string: UIApplication.openSettingsURLString)!)

UI THAT DISPLAYS NOTIFICATION STATUS (in ANY view — must handle ALL three states):
- .notDetermined: Show an "Enable Notifications" button that calls requestAuthorization(options: [.alert, .badge, .sound]). After the system dialog, re-check status and update UI.
- .authorized / .provisional: Show enabled state (e.g. "bell" icon, "Notifications are enabled" text). This is read-only — the user can disable in System Settings.
- .denied: Show disabled state ("bell.slash" icon) with an actionable "Open Settings" button that calls UIApplication.shared.open(URL(string: UIApplication.openSettingsURLString)!). Show helper text explaining the user must enable in System Settings.
- NEVER use a writable Toggle for notification permission — the app cannot grant/revoke it programmatically. Use buttons with state-specific actions instead.

RE-CHECK ON FOREGROUND (CRITICAL):
Any view displaying notification status MUST re-check when the app returns to foreground.
The user may have changed permissions in System Settings while the app was backgrounded.

  .onReceive(NotificationCenter.default.publisher(for: UIApplication.willEnterForegroundNotification)) { _ in
      Task {
          let settings = await UNUserNotificationCenter.current().notificationSettings()
          isNotificationsEnabled = (settings.authorizationStatus == .authorized || settings.authorizationStatus == .provisional)
      }
  }

SCHEDULING:
- Local: UNMutableNotificationContent + UNNotificationRequest
- Time-based: UNTimeIntervalNotificationTrigger(timeInterval:repeats:)
- Calendar-based: UNCalendarNotificationTrigger(dateMatching:repeats:)
- Default to local notifications unless user explicitly asks for remote/push.

BADGE COUNT:
- Set via UNMutableNotificationContent().badge = NSNumber(value: count)
- Clear on app open: UIApplication.shared.applicationIconBadgeNumber = 0

### references/ios-rules/safari_extension.md

---
description: "Implementation rules for safari extension"
---
# Safari Extension

SAFARI WEB EXTENSION:
SETUP: Requires separate extension target (kind: "safari" in plan extensions array).
Safari Web Extensions use web technologies (JS/HTML/CSS) plus a native Swift wrapper.

SWIFT EXTENSION HANDLER (optional — for native communication):
class SafariExtensionHandler: SFSafariExtensionHandler {
    // Called when toolbar button is clicked
    override func toolbarItemClicked(in window: SFSafariWindow) {
        window.getActiveTab { tab in
            tab?.getActivePage { page in
                page?.dispatchMessageToScript(withName: "buttonClicked", userInfo: [:])
            }
        }
    }

    // Receive messages from JavaScript content scripts
    override func messageReceived(withName messageName: String, from page: SFSafariPage, userInfo: [String: Any]?) {
        // Handle message from JS: page.dispatchMessageToExtension(...)
    }
}

INFO.PLIST KEYS (extension):
NSExtensionPrincipalClass: $(PRODUCT_MODULE_NAME).SafariExtensionHandler
NSExtensionAttributes:
  SFSafariWebsiteAccess: { Level: All }

WEB EXTENSION RESOURCES (in extension bundle):
- manifest.json (Web Extension manifest v3)
- background.js (service worker)
- content.js (injected into pages)
- popup.html (toolbar popup)

ENABLE IN SAFARI: User must enable in Safari → Settings → Extensions.

### references/ios-rules/share_extension.md

---
description: "Implementation rules for share extension"
---
# Share Extension

SHARE EXTENSION:
SETUP: Requires separate extension target (kind: "share" in plan extensions array).
The extension receives shared content (URLs, text, images) from other apps via the share sheet.

PRINCIPAL CLASS (in extension target):
class ShareViewController: SLComposeServiceViewController {
    override func isContentValid() -> Bool {
        return contentText.count > 0    // Validate before enabling Post button
    }

    override func didSelectPost() {
        // Access shared items
        guard let item = extensionContext?.inputItems.first as? NSExtensionItem,
              let provider = item.attachments?.first else {
            extensionContext?.completeRequest(returningItems: [], completionHandler: nil)
            return
        }

        if provider.hasItemConformingToTypeIdentifier("public.url") {
            provider.loadItem(forTypeIdentifier: "public.url") { [weak self] url, _ in
                // Handle URL
                self?.extensionContext?.completeRequest(returningItems: [], completionHandler: nil)
            }
        }
    }

    override func configurationItems() -> [Any]! {
        return []    // Return SLComposeSheetConfigurationItem array for optional UI
    }
}

INFO.PLIST KEYS (in extension's Info.plist via XcodeGen):
NSExtensionPrincipalClass: $(PRODUCT_MODULE_NAME).ShareViewController
NSExtensionActivationRule:
  NSExtensionActivationSupportsWebURLWithMaxCount: 1
  NSExtensionActivationSupportsText: true

APP GROUP: Use AppGroup entitlement to share data between main app and extension.

### references/ios-rules/siri_intents.md

---
description: "Implementation rules for siri intents"
---
# Siri Intents

SIRI VOICE COMMANDS (App Intents):
FRAMEWORK: import AppIntents (iOS 16+, replaces legacy SiriKit Intents)

BASIC INTENT:
struct OpenNoteIntent: AppIntent {
    static var title: LocalizedStringResource = "Open Note"
    static var description = IntentDescription("Opens a specific note in the app")

    @Parameter(title: "Note Name")
    var noteName: String

    func perform() async throws -> some IntentResult & ProvidesDialog {
        // Navigate to note or perform action
        return .result(dialog: "Opening \(noteName)")
    }
}

APP SHORTCUTS (makes intent discoverable via Siri without user setup):
struct MyAppShortcuts: AppShortcutsProvider {
    static var appShortcuts: [AppShortcut] {
        AppShortcut(
            intent: OpenNoteIntent(),
            phrases: ["Open \(\.$noteName) in \(.applicationName)", "Show note \(\.$noteName)"],
            shortTitle: "Open Note",
            systemImageName: "note.text"
        )
    }
}

ENTITLEMENT: Add com.apple.developer.siri entitlement (CONFIG_CHANGES entitlements key).
NO SEPARATE TARGET: App Intents run in-process — no extension target needed.
DONATION: AppShortcutsProvider automatically donates shortcuts to Siri.

### references/ios-rules/spacing_layout.md

---
description: "Implementation rules for spacing, layout grid, and tap targets"
---
# Spacing & Layout

8-POINT GRID SYSTEM:
All spacing values must be multiples of 4pt. Standard scale:

| Token             | Value | Use Case                                    |
|-------------------|-------|---------------------------------------------|
| Spacing.xxSmall   | 4pt   | Icon-to-label gap, tight inline spacing     |
| Spacing.xSmall    | 8pt   | Between related items (label + value)        |
| Spacing.small     | 12pt  | List row internal padding                    |
| Spacing.medium    | 16pt  | Standard padding, outer margins              |
| Spacing.large     | 24pt  | Section spacing, card-to-card gap            |
| Spacing.xLarge    | 32pt  | Major section breaks                         |
| Spacing.xxLarge   | 48pt  | Screen-level top/bottom breathing room       |

NEVER use arbitrary values (5, 7, 10, 13, 15, 18, 25, etc.). Snap to the grid.

STANDARD MARGINS:
- Outer screen margins: 16pt (.padding(.horizontal, AppTheme.Spacing.medium)).
- Card internal padding: 16pt (.padding(AppTheme.Spacing.medium)).
- Section spacing (between groups): 24pt.
- List row vertical padding: 12pt.
- Toolbar/header spacing: 16pt horizontal, 8pt vertical.

TAP TARGET SIZES:
- Minimum: 44x44pt for ALL interactive elements (Apple HIG requirement).
- If visual element is smaller (e.g. 24x24 icon), expand hit area:
  .frame(minWidth: 44, minHeight: 44)
  .contentShape(Rectangle())
- Inline buttons in text: ensure surrounding padding creates 44pt height.
- Icon buttons: use .frame(width: 44, height: 44) even if icon is 20-24pt.

VERTICAL RHYTHM:
- Consistent spacing within a section (all rows use same gap).
- Larger gap between sections than within sections.
- Example: 8pt between rows within a section, 24pt between sections.
- Headers get extra top spacing: 32pt above, 8pt below.

DENSITY GUIDELINES (from plan's design.density):
- "spacious": Use .large/.xLarge gaps. Generous padding (20-24pt). Best for meditation, health, reading apps.
- "standard": Use .medium gaps. 16pt padding. Default for most apps.
- "compact": Use .small/.xSmall gaps. 12pt padding. Best for data-heavy apps (finance, productivity).

CARD LAYOUT PATTERN:
```swift
VStack(alignment: .leading, spacing: AppTheme.Spacing.xSmall) {
    // Card content
}
.padding(AppTheme.Spacing.medium)
.background(AppTheme.Colors.surface)
.clipShape(RoundedRectangle(cornerRadius: AppTheme.Style.cornerRadius))
.shadow(color: .black.opacity(0.06), radius: 8, y: 4)
```

HORIZONTAL LAYOUTS:
- Space between icon and label: 8pt.
- Space between label and trailing value: use Spacer().
- Button bar with 2-3 buttons: HStack with spacing: 12pt.
- 4+ buttons: wrap in ScrollView(.horizontal).

SAFE AREA:
- Content respects safe areas by default — don't add redundant padding.
- Full-screen backgrounds use .ignoresSafeArea() to extend edge-to-edge.
- Overlays use .safeAreaInset(edge:) — never manual padding for safe areas.

### references/ios-rules/speech.md

---
description: "Implementation rules for speech"
---
# Speech

SPEECH RECOGNITION:
- import Speech; SFSpeechRecognizer()
- Requires NSSpeechRecognitionUsageDescription + NSMicrophoneUsageDescription (add CONFIG_CHANGES)
- SFSpeechRecognizer.requestAuthorization() for permission
- On-device: SFSpeechRecognizer(locale:), set requiresOnDeviceRecognition = true
- Live: SFSpeechAudioBufferRecognitionRequest + AVAudioEngine
- File: SFSpeechURLRecognitionRequest(url:)

### references/ios-rules/storage-patterns.md

---
description: "Data storage rules - in-memory with dummy data by default, SwiftData only when user explicitly requests persistence"
---
# Storage Pattern Rules

## Default: In-Memory with Sample Data
Unless the user explicitly requests persistence (words like "save", "persist", "database", "storage", "SwiftData"), use **in-memory data with rich dummy data**:

| Data Type | Storage | API |
|-----------|---------|-----|
| App data (notes, tasks, items) | In-memory (DEFAULT) | Plain `struct`, `@Observable` arrays |
| Simple flags and settings (sort order, preferred units) | UserDefaults | `@AppStorage` |
| Transient UI state (sheet shown, selected tab) | In-memory | `@State` |

## In-Memory Models (Default)
Models are plain structs with a static `sampleData` array:

```swift
import Foundation

struct Note: Identifiable {
    let id: UUID
    var title: String
    var content: String
    var createdAt: Date
    var isPinned: Bool

    init(title: String, content: String = "", isPinned: Bool = false) {
        self.id = UUID()
        self.title = title
        self.content = content
        self.createdAt = Date()
        self.isPinned = isPinned
    }

    static let sampleData: [Note] = [
        Note(title: "Meeting Notes", content: "Discuss Q2 roadmap with the team", isPinned: true),
        Note(title: "Recipe: Pasta Carbonara", content: "Eggs, pecorino, guanciale, black pepper"),
        Note(title: "Book Recommendations", content: "The Midnight Library, Project Hail Mary"),
        Note(title: "Workout Plan", content: "Mon: Upper body, Wed: Legs, Fri: Cardio"),
        Note(title: "Gift Ideas", content: "Wireless earbuds, cookbook, plant pot"),
    ]
}
```

## In-Memory ViewModel (Default)
ViewModel holds data directly — no SwiftData, no modelContext:

```swift
import SwiftUI

@Observable
@MainActor
class NotesListViewModel {
    var notes: [Note] = Note.sampleData
    var searchText = ""

    var filteredNotes: [Note] {
        if searchText.isEmpty { return notes }
        return notes.filter { $0.title.localizedCaseInsensitiveContains(searchText) }
    }

    func addNote(title: String) {
        let note = Note(title: title)
        notes.insert(note, at: 0)
    }

    func deleteNote(_ note: Note) {
        notes.removeAll { $0.id == note.id }
    }
}
```

## App Entry Point (In-Memory — No Container)
```swift
@main
struct MyApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}
```

## @AppStorage
Use for simple key-value settings:

```swift
@AppStorage("sortOrder") private var sortOrder = "date"
@AppStorage("showCompleted") private var showCompleted = true
```

## SwiftData (ONLY when user explicitly requests persistence)
Use `@Model`, `@Query`, `.modelContainer` ONLY if user says "save", "persist", "database", "storage", or "SwiftData":

```swift
import SwiftData

@Model
class Note {
    var title: String
    var content: String
    var createdAt: Date

    init(title: String, content: String = "") {
        self.title = title
        self.content = content
        self.createdAt = Date()
    }
}
```

### references/ios-rules/swift-conventions.md

---
description: "Swift 6 and iOS 26+ conventions, allowed frameworks, API preferences"
---
# Swift Conventions

## Platform Requirements
- **Swift 6** language version
- **iOS 26+** deployment target
- **SwiftUI-first** architecture. UIKit is allowed only when no viable SwiftUI equivalent exists for a required feature.
- No Storyboards or XIBs

## Allowed Frameworks
Only import from this list:
- `SwiftUI`
- `Foundation`
- `SwiftData`
- `Observation`
- `OSLog` (for logging)
- `UIKit` (only for required bridges or APIs without a SwiftUI equivalent)
- `PhotosUI` (only when the app requires photo picking)
- `AVFoundation` (only when the app requires audio/video)
- `MapKit` (only when the app requires maps)
- `CoreLocation` (only when the app requires location)

## API Preferences
Use modern APIs — avoid deprecated alternatives:

| Use This | Not This |
|----------|----------|
| `foregroundStyle()` | `foregroundColor()` |
| `clipShape(.rect(cornerRadius:))` | `.cornerRadius()` |
| `@Observable` | `ObservableObject` |
| `@State` with `@Observable` | `@StateObject` |
| `.onChange(of:) { new in }` | `.onChange(of:) { old, new in }` (iOS 17+ form) |
| `.task { await … }` | `.onAppear { Task { await … } }` (use `.task` for async work) |
| `.onAppear { }` | *(acceptable for synchronous setup like passing modelContext)* |
| `NavigationStack` | `NavigationView` |

## Swift 6 Concurrency Safety

Swift 6 enables strict concurrency checking by default. All data races are compile-time errors.

### Sendable Conformance
- All types that cross isolation boundaries MUST conform to `Sendable`.
- Value types (structs, enums) with only Sendable stored properties are implicitly Sendable.
- Reference types (classes) must be `final` and have only immutable (`let`) Sendable stored properties, OR be marked `@unchecked Sendable` with manual thread safety (mutex/lock).
- Closures that cross isolation boundaries must be `@Sendable` — they cannot capture mutable local state.

### @MainActor Isolation
- ViewModels that update `@Published` or `@Observable` state MUST be annotated `@MainActor`.
- Services that read/write UI-bound state MUST be `@MainActor`.
- SwiftUI Views are implicitly `@MainActor`, so `@State var vm: SomeViewModel` works if `SomeViewModel` is `@MainActor`.
- Use `@MainActor` on the class/actor declaration, not on individual methods — partial isolation causes confusing errors.

### nonisolated Usage
- Computed properties that return Sendable values and don't access mutable actor state should be `nonisolated`.
- Protocol conformance requirements (e.g., `Hashable.hash(into:)`, `CustomStringConvertible.description`) on `@MainActor` types must be `nonisolated`.
- Use `nonisolated(unsafe)` only as a last resort for legacy API bridging.

### Crossing Isolation Boundaries
- Do not pass `@MainActor`-isolated values directly into APIs that execute in `@concurrent` contexts.
- Snapshot required values into local Sendable variables first, perform the concurrent call, then hop back to `MainActor` for state updates:
  ```swift
  // WRONG: passing actor-isolated self.items into concurrent context
  let result = await processor.process(items)

  // RIGHT: snapshot first
  let snapshot = items  // Copy Sendable data
  let result = await processor.process(snapshot)
  await MainActor.run { self.items = result }
  ```
- The `sending` parameter keyword marks closure parameters that cross isolation boundaries — use it when writing APIs that accept callbacks from different isolation domains.

### Global Variables
- Use `static let` for shared constants — `static var` is a mutable global and violates strict concurrency.
- If mutable global state is truly needed, wrap it in an `actor` or `@MainActor`-isolated type.
- `AppIntent` static properties (title, description) MUST be `static let`.

### Actor Re-entrancy
- Actor methods can suspend and resume — do not assume state is unchanged after an `await` inside an actor.
- Re-read state after suspension points; do not rely on pre-await values.

### @preconcurrency Import
- Use `@preconcurrency import FrameworkName` for frameworks not yet annotated for Sendable (e.g., some older Apple frameworks).
- This silences warnings for types the framework hasn't updated, without losing safety for your own code.

### Translation Framework
- For `.translationTask { session in ... }` flows, do NOT call `session.translate(...)` inside `@MainActor`-isolated methods.
- Perform translation work off the main actor and hop back to `@MainActor` only for UI state updates.

## Import Rules
- Start every file with the appropriate `import` statement
- Only import what's needed — don't import `SwiftUI` in a model file that only needs `Foundation`
- ViewModels may import `SwiftUI` and `UIKit` when needed for framework types or platform bridges, but must not declare Views/UIViewControllers

### references/ios-rules/timers.md

---
description: "Implementation rules for timers"
---
# Timers

TIMERS:
- Use TimelineView(.animation) for smooth countdown/stopwatch UI
- Timer.publish(every:on:in:).autoconnect() for periodic updates
- @State private var timeRemaining: TimeInterval for countdown state
- .onReceive(timer) { _ in } to update state each tick
- Format with Duration.formatted() or custom mm:ss formatter
- Invalidate timer in .onDisappear to prevent leaks

### references/ios-rules/typography.md

---
description: "Implementation rules for iOS typography and type hierarchy"
---
# Typography

IOS TYPE SCALE (use system text styles — NEVER .system(size:)):

| Style          | Size | Weight   | SwiftUI                   | Use Case                        |
|----------------|------|----------|---------------------------|---------------------------------|
| Large Title    | 34pt | Regular  | .largeTitle               | Screen titles (NavigationStack) |
| Title          | 28pt | Regular  | .title                    | Section headers                 |
| Title 2        | 22pt | Regular  | .title2                   | Sub-section headers             |
| Title 3        | 20pt | Regular  | .title3                   | Card titles                     |
| Headline       | 17pt | Semibold | .headline                 | Row titles, emphasized labels   |
| Body           | 17pt | Regular  | .body                     | Primary content text            |
| Callout        | 16pt | Regular  | .callout                  | Secondary descriptions          |
| Subheadline    | 15pt | Regular  | .subheadline              | Supporting text, timestamps     |
| Footnote       | 13pt | Regular  | .footnote                 | Tertiary info, disclaimers      |
| Caption        | 12pt | Regular  | .caption                  | Metadata, labels                |
| Caption 2      | 11pt | Regular  | .caption2                 | Smallest readable text          |

HIERARCHY RULES:
- ONE .largeTitle per screen (via .navigationTitle with .large display mode).
- .headline for list row titles and card headings.
- .body for primary content paragraphs and descriptions.
- .subheadline or .caption for metadata (dates, counts, secondary info).
- Visual hierarchy: at least 2 levels of contrast per screen (e.g. .headline + .caption).

FONT WEIGHT GUIDANCE:
- .regular: body text, descriptions.
- .medium: subtle emphasis, tab labels.
- .semibold: section headers, row titles, buttons.
- .bold: primary action labels, important callouts.
- AVOID .ultraLight, .thin, .light — poor readability, especially on small screens.

FONT DESIGN:
- .fontDesign(.rounded): friendly, playful apps (fitness, kids, social).
- .fontDesign(.serif): editorial, premium (news, reading, luxury).
- .fontDesign(.monospaced): technical, developer tools, code display.
- .fontDesign(.default): neutral, professional (productivity, finance).
- Apply on outermost container — it cascades to all children.

DYNAMIC TYPE:
- System text styles automatically scale with user's accessibility settings.
- NEVER use .font(.system(size: N)) — it opts out of Dynamic Type.
- If a layout breaks at larger type sizes, use .minimumScaleFactor(0.8) as last resort.
- Test with largest accessibility size: Xcode → Environment Overrides → Dynamic Type.

LINE SPACING & READABILITY:
- System styles include appropriate leading — don't override unless necessary.
- For long-form text, .lineSpacing(4) improves readability.
- Maximum comfortable line length: ~70 characters. Use .frame(maxWidth: 600) for wide screens.

NUMBER & DATA DISPLAY:
- Use .monospacedDigit() for numbers that change (timers, counters, prices).
- This prevents layout jitter as digits change width.
- Example: Text(price).font(.title2).monospacedDigit()

### references/ios-rules/view-composition.md

---
description: "View composition rules - @ViewBuilder computed properties, section naming, extraction guidelines"
---
# View Composition Rules

## @ViewBuilder Computed Properties
Every meaningful section of a view should be a `@ViewBuilder` computed property:

```swift
struct TaskListView: View {
    var body: some View {
        NavigationStack {
            VStack {
                headerView
                taskList
                addButton
            }
        }
    }

    private var headerView: some View {
        Text("My Tasks")
            .font(.largeTitle)
            .padding()
    }

    private var taskList: some View {
        List(tasks) { task in
            TaskRow(task: task)
        }
    }

    private var addButton: some View {
        Button("Add Task") {
            showAddSheet = true
        }
        .buttonStyle(.borderedProminent)
    }
}
```

## Size Guidelines
- Each computed property: **15-40 lines**
- If a section exceeds 40 lines, extract it to a separate struct
- If a section is reused in multiple views, extract to a separate file

## Section Naming Pattern
Use descriptive suffixes:
- `headerSection`, `headerView` — top area
- `contentSection`, `contentView` — main content
- `footerSection` — bottom area
- `{feature}Section` — feature-specific (e.g., `profileSection`, `statsSection`)
- `{action}Button` — action buttons (e.g., `addButton`, `saveButton`)

## When to Extract to Separate Struct
Extract a section into its own `View` struct when:
1. It exceeds **40 lines** of code
2. It's **reused** across multiple views
3. It has its own **state** (needs `@State` or `@Binding`)
4. It represents a **distinct UI component** (e.g., a card, a row)

## Body Should Only Contain Property References
The `body` property should be a composition of computed properties — not raw implementation:

```swift
// Good — body is a clear outline
var body: some View {
    ScrollView {
        headerSection
        featureCards
        recentActivity
    }
}

// Bad — body contains raw implementation
var body: some View {
    ScrollView {
        VStack(alignment: .leading) {
            Text("Welcome")
                .font(.largeTitle)
            // ... 50 more lines
        }
    }
}
```

### references/ios-rules/view_complexity.md

---
description: "Refactor strategy for large SwiftUI view bodies to prevent compiler type-check timeouts"
---
# View Complexity

VIEW BODY COMPLEXITY (CRITICAL):

- If a View `body` grows beyond about 30 lines, extract sections into computed properties.
- If nesting is deeper than 3 levels, flatten the structure by extracting sub-sections.
- Prefer a body that reads like a table of contents:
  - `headerSection`
  - `contentSection`
  - `footerSection`

REQUIRED PATTERN:

```swift
var body: some View {
    VStack(spacing: AppTheme.Spacing.medium) {
        headerSection
        contentSection
        actionsSection
    }
}

private var headerSection: some View { ... }
private var contentSection: some View { ... }
private var actionsSection: some View { ... }
```

TYPE-CHECK TIMEOUT FIX:

- Error pattern: "The compiler is unable to type-check this expression in reasonable time"
- Fix by splitting large expressions:
  - Move long `HStack/VStack/ZStack` branches into computed properties
  - Move complex `Chart` blocks into computed properties
  - Move long modifier chains into intermediate variables/properties
- Keep behavior exactly the same; only refactor structure.

WHEN EDITING EXISTING FILES:

- If your new change pushes body size over the threshold, include the refactor in the same edit.
- Do not leave a giant body as technical debt.

### references/ios-rules/website_links.md

---
description: "Implementation rules for website links"
---
# Website Links

WEBSITE LINKS:
- Link("Visit Website", destination: URL(string: "https://...")!) for simple links
- Or @Environment(\.openURL) var openURL; Button { openURL(url) } for custom styling
- No permissions needed for external URLs
- Safari opens by default; use SFSafariViewController via UIViewControllerRepresentable for in-app browser
- Validate URL before force-unwrapping: guard let url = URL(string:) else { return }

### references/ios-rules/widgets.md

---
description: "Implementation rules for widgets"
---
# Widgets

WIDGETS (WidgetKit):
FRAMEWORK: import WidgetKit

SETUP:
- Requires separate widget extension target (kind: "widget" in plan extensions array)
- Use AppGroup for data sharing between app and widget (auto-configured in project.yml)
- Widget code goes in Targets/{WidgetName}/ directory

TIMELINE ENTRY (data for a single widget render):
struct MyEntry: TimelineEntry {
    let date: Date
    let title: String
    let value: Double
}

TIMELINE PROVIDER (supplies entries to the system):
struct MyProvider: TimelineProvider {
    func placeholder(in context: Context) -> MyEntry {
        MyEntry(date: .now, title: "Placeholder", value: 0)
    }
    func getSnapshot(in context: Context, completion: @escaping (MyEntry) -> Void) {
        completion(MyEntry(date: .now, title: "Snapshot", value: 42))
    }
    func getTimeline(in context: Context, completion: @escaping (Timeline<MyEntry>) -> Void) {
        let entry = MyEntry(date: .now, title: "Current", value: 42)
        let timeline = Timeline(entries: [entry], policy: .after(.now.addingTimeInterval(3600)))
        completion(timeline)
    }
}

WIDGET VIEW:
struct MyWidgetView: View {
    var entry: MyProvider.Entry
    @Environment(\.widgetFamily) var family
    var body: some View {
        switch family {
        case .systemSmall:
            VStack { Text(entry.title).font(.headline); Text("\(Int(entry.value))").font(.largeTitle) }
        case .systemMedium:
            HStack { VStack(alignment: .leading) { Text(entry.title); Text("\(Int(entry.value))").font(.title) }; Spacer() }
        default:
            Text(entry.title)
        }
    }
}

WIDGET DEFINITION:
struct MyWidget: Widget {
    let kind: String = "MyWidget"
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: kind, provider: MyProvider()) { entry in
            MyWidgetView(entry: entry)
                .containerBackground(.fill.tertiary, for: .widget)  // REQUIRED iOS 17+
        }
        .configurationDisplayName("My Widget")
        .description("Shows current status")
        .supportedFamilies([.systemSmall, .systemMedium])
    }
}

WIDGET BUNDLE (when multiple widgets exist):
@main
struct MyWidgetBundle: WidgetBundle {
    var body: some Widget {
        MyWidget()
        AnotherWidget()
    }
}

MANDATORY FILES (every widget extension MUST have ALL of these):
1. {Name}Bundle.swift — @main WidgetBundle entry point. Without this, the extension has no entry point → linker error "undefined symbol: _main" → CodeSign failure.
2. Provider.swift — TimelineProvider implementation.
3. WidgetView.swift — The widget's SwiftUI view.
4. (Optional) Intent.swift — AppIntent for interactive widgets (tap-to-complete, etc.).

CRITICAL RULES:
- .containerBackground(.fill.tertiary, for: .widget) is REQUIRED on the widget view in iOS 17+. Without it, the widget renders with no background.
- The @main entry point is MANDATORY. Use @main on WidgetBundle (multiple widgets) or Widget (single widget). An extension target with NO @main will fail to link.
- Shared data types between app and widget go in the Shared/ directory at the project root (both targets compile it). NEVER define shared types only in the main app's Models/ — the widget extension cannot see them.
- Widget views must be self-contained — they cannot use @StateObject, @ObservedObject, or network calls. All data comes through the TimelineEntry.
- Use .supportedFamilies() to declare which sizes the widget supports.
- AppIntent static properties MUST use "static let" (not "static var") for Swift 6 concurrency safety. Using "static var" causes "not concurrency-safe because it is nonisolated global shared mutable state" error.

### references/swiftui-guides/animations.md

---
description: "Animation fundamentals, transitions, keyframes, phase animators, and the Animatable protocol"
---
# SwiftUI Animations Reference

Comprehensive guide to SwiftUI animations: basics, transitions, keyframes, phase animators, and custom Animatable conformance.

## Core Concepts

State changes trigger view updates. SwiftUI provides mechanisms to animate these changes.

**Animation Process:**
1. State change triggers view tree re-evaluation
2. SwiftUI compares new tree to current render tree
3. Animatable properties are identified and interpolated (~60 fps)

**Key Characteristics:**
- Animations are additive and cancelable
- Always start from current render tree state
- Blend smoothly when interrupted

---

## Implicit Animations

Use `.animation(_:value:)` to animate when a specific value changes.

```swift
// GOOD - uses value parameter
Rectangle()
    .frame(width: isExpanded ? 200 : 100, height: 50)
    .animation(.spring, value: isExpanded)
    .onTapGesture { isExpanded.toggle() }

// BAD - deprecated, animates all changes unexpectedly
Rectangle()
    .frame(width: isExpanded ? 200 : 100, height: 50)
    .animation(.spring)  // Deprecated!
```

---

## Explicit Animations

Use `withAnimation` for event-driven state changes.

```swift
// GOOD - explicit animation
Button("Toggle") {
    withAnimation(.spring) {
        isExpanded.toggle()
    }
}
```

**When to use which:**
- **Implicit**: Animations tied to specific value changes, precise view tree scope
- **Explicit**: Event-driven animations (button taps, gestures)

---

## Animation Placement

Place animation modifiers after the properties they should animate.

```swift
// GOOD - animation after properties
Rectangle()
    .frame(width: isExpanded ? 200 : 100, height: 50)
    .foregroundStyle(isExpanded ? .blue : .red)
    .animation(.default, value: isExpanded)  // Animates both

// BAD - animation before properties
Rectangle()
    .animation(.default, value: isExpanded)  // Too early!
    .frame(width: isExpanded ? 200 : 100, height: 50)
```

---

## Selective Animation

```swift
// GOOD - selective animation
Rectangle()
    .frame(width: isExpanded ? 200 : 100, height: 50)
    .animation(.spring, value: isExpanded)  // Animate size
    .foregroundStyle(isExpanded ? .blue : .red)
    .animation(nil, value: isExpanded)  // Don't animate color

// iOS 17+ scoped animation
Rectangle()
    .foregroundStyle(isExpanded ? .blue : .red)  // Not animated
    .animation(.spring) {
        $0.frame(width: isExpanded ? 200 : 100, height: 50)  // Animated
    }
```

---

## Timing Curves

| Curve | Use Case |
|-------|----------|
| `.spring` | Interactive elements, most UI |
| `.easeInOut` | Appearance changes |
| `.bouncy` | Playful feedback (iOS 17+) |
| `.linear` | Progress indicators only |

```swift
.animation(.default.speed(2.0), value: flag)  // 2x faster
.animation(.default.delay(0.5), value: flag)  // Delayed start
.animation(.default.repeatCount(3, autoreverses: true), value: flag)
```

---

## Animation Performance

### Prefer Transforms Over Layout

```swift
// GOOD - GPU accelerated transforms
Rectangle()
    .frame(width: 100, height: 100)
    .scaleEffect(isActive ? 1.5 : 1.0)  // Fast
    .offset(x: isActive ? 50 : 0)        // Fast
    .rotationEffect(.degrees(isActive ? 45 : 0))  // Fast

// BAD - layout changes are expensive
Rectangle()
    .frame(width: isActive ? 150 : 100, height: isActive ? 150 : 100)  // Expensive
```

### Narrow Animation Scope

```swift
// GOOD - animation scoped to specific subview
VStack {
    HeaderView()  // Not affected
    ExpandableContent(isExpanded: isExpanded)
        .animation(.spring, value: isExpanded)  // Only this
    FooterView()  // Not affected
}
```

### Avoid Animation in Hot Paths

```swift
// GOOD - gate by threshold
.onPreferenceChange(ScrollOffsetKey.self) { offset in
    let shouldShow = offset.y < -50
    if shouldShow != showTitle {
        withAnimation(.easeOut(duration: 0.2)) {
            showTitle = shouldShow
        }
    }
}
```

---

## Disabling Animations

```swift
// GOOD - disable with transaction
Text("Count: \(count)")
    .transaction { $0.animation = nil }

// GOOD - disable from parent context
DataView()
    .transaction { $0.disablesAnimations = true }
```

---

## Transitions

Transitions animate views being inserted or removed from the render tree.

### Critical: Transitions Require Animation Context

```swift
// GOOD - animation outside conditional
VStack {
    Button("Toggle") { showDetail.toggle() }
    if showDetail {
        DetailView()
            .transition(.slide)
    }
}
.animation(.spring, value: showDetail)

// BAD - animation inside conditional (removed with view!)
if showDetail {
    DetailView()
        .transition(.slide)
        .animation(.spring, value: showDetail)  // Won't work on removal!
}
```

### Built-in Transitions

| Transition | Effect |
|------------|--------|
| `.opacity` | Fade in/out (default) |
| `.scale` | Scale up/down |
| `.slide` | Slide from leading edge |
| `.move(edge:)` | Move from specific edge |
| `.offset(x:y:)` | Move by offset amount |

### Combining Transitions

```swift
.transition(.slide.combined(with: .opacity))
```

### Asymmetric Transitions

```swift
// GOOD - different animations for insert/remove
if showCard {
    CardView()
        .transition(
            .asymmetric(
                insertion: .scale.combined(with: .opacity),
                removal: .move(edge: .bottom).combined(with: .opacity)
            )
        )
}
```

### Custom Transitions (iOS 17+)

```swift
struct BlurTransition: Transition {
    var radius: CGFloat

    func body(content: Content, phase: TransitionPhase) -> some View {
        content
            .blur(radius: phase.isIdentity ? 0 : radius)
            .opacity(phase.isIdentity ? 1 : 0)
    }
}
```

---

## The Animatable Protocol

Enables custom property interpolation during animations.

```swift
struct ShakeModifier: ViewModifier, Animatable {
    var shakeCount: Double

    var animatableData: Double {
        get { shakeCount }
        set { shakeCount = newValue }
    }

    func body(content: Content) -> some View {
        content.offset(x: sin(shakeCount * .pi * 2) * 10)
    }
}
```

### Multiple Properties with AnimatablePair

```swift
struct ComplexModifier: ViewModifier, Animatable {
    var scale: CGFloat
    var rotation: Double

    var animatableData: AnimatablePair<CGFloat, Double> {
        get { AnimatablePair(scale, rotation) }
        set {
            scale = newValue.first
            rotation = newValue.second
        }
    }

    func body(content: Content) -> some View {
        content
            .scaleEffect(scale)
            .rotationEffect(.degrees(rotation))
    }
}
```

---

## Transactions

The underlying mechanism for all animations in SwiftUI.

```swift
// withAnimation is shorthand for withTransaction
var transaction = Transaction(animation: .default)
withTransaction(transaction) { flag.toggle() }
```

**Implicit animations override explicit animations** (later in view tree wins).

---

## Phase Animations (iOS 17+)

Cycle through discrete phases automatically.

```swift
// Triggered phase animation
Button("Shake") { trigger += 1 }
    .phaseAnimator(
        [0.0, -10.0, 10.0, -5.0, 5.0, 0.0],
        trigger: trigger
    ) { content, offset in
        content.offset(x: offset)
    }
```

### Enum Phases (Recommended)

```swift
enum BouncePhase: CaseIterable {
    case initial, up, down, settle

    var scale: CGFloat {
        switch self {
        case .initial: 1.0
        case .up: 1.2
        case .down: 0.9
        case .settle: 1.0
        }
    }
}

Circle()
    .phaseAnimator(BouncePhase.allCases, trigger: trigger) { content, phase in
        content.scaleEffect(phase.scale)
    }
```

---

## Keyframe Animations (iOS 17+)

Precise timing control with exact values at specific times.

```swift
Button("Bounce") { trigger += 1 }
    .keyframeAnimator(
        initialValue: AnimationValues(),
        trigger: trigger
    ) { content, value in
        content
            .scaleEffect(value.scale)
            .offset(y: value.verticalOffset)
    } keyframes: { _ in
        KeyframeTrack(\.scale) {
            SpringKeyframe(1.2, duration: 0.15)
            SpringKeyframe(0.9, duration: 0.1)
            SpringKeyframe(1.0, duration: 0.15)
        }
        KeyframeTrack(\.verticalOffset) {
            LinearKeyframe(-20, duration: 0.15)
            LinearKeyframe(0, duration: 0.25)
        }
    }

struct AnimationValues {
    var scale: CGFloat = 1.0
    var verticalOffset: CGFloat = 0
}
```

| Keyframe Type | Behavior |
|---------------|----------|
| `CubicKeyframe` | Smooth interpolation |
| `LinearKeyframe` | Straight-line interpolation |
| `SpringKeyframe` | Spring physics |
| `MoveKeyframe` | Instant jump (no interpolation) |

---

## Animation Completion (iOS 17+)

```swift
Button("Animate") {
    withAnimation(.spring) {
        isExpanded.toggle()
    } completion: {
        showNextStep = true
    }
}
```

### references/swiftui-guides/forms-and-input.md

---
description: "Forms, text fields, pickers, and input validation patterns"
---
# SwiftUI Forms & Input Reference

## Form Basics

```swift
struct SettingsView: View {
    @State private var username = ""
    @State private var notificationsEnabled = true
    @State private var selectedColor = Color.blue

    var body: some View {
        Form {
            Section("Profile") {
                TextField("Username", text: $username)
                ColorPicker("Accent Color", selection: $selectedColor)
            }
            Section("Preferences") {
                Toggle("Notifications", isOn: $notificationsEnabled)
            }
        }
    }
}
```

## TextField Patterns

### Styled TextField

```swift
TextField("Email", text: $email)
    .textContentType(.emailAddress)
    .keyboardType(.emailAddress)
    .autocorrectionDisabled()
    .textInputAutocapitalization(.never)

SecureField("Password", text: $password)
    .textContentType(.password)
```

### TextField with Validation

```swift
@State private var email = ""

TextField("Email", text: $email)
    .onChange(of: email) { _, newValue in
        isEmailValid = newValue.contains("@")
    }
    .overlay(alignment: .trailing) {
        if !email.isEmpty {
            Image(systemName: isEmailValid ? "checkmark.circle.fill" : "xmark.circle.fill")
                .foregroundStyle(isEmailValid ? .green : .red)
        }
    }
```

## Picker Patterns

### Segmented Picker

```swift
@State private var selectedTab = 0

Picker("View", selection: $selectedTab) {
    Text("List").tag(0)
    Text("Grid").tag(1)
}
.pickerStyle(.segmented)
```

### Menu Picker

```swift
Picker("Sort By", selection: $sortOrder) {
    Text("Name").tag(SortOrder.name)
    Text("Date").tag(SortOrder.date)
    Text("Size").tag(SortOrder.size)
}
```

### DatePicker

```swift
DatePicker("Due Date", selection: $dueDate, displayedComponents: [.date])
    .datePickerStyle(.compact)
```

## Stepper and Slider

```swift
Stepper("Quantity: \(quantity)", value: $quantity, in: 1...99)

Slider(value: $volume, in: 0...100) {
    Text("Volume")
} minimumValueLabel: {
    Image(systemName: "speaker")
} maximumValueLabel: {
    Image(systemName: "speaker.wave.3")
}
```

## Form Submission

```swift
struct CreateItemView: View {
    @Environment(\.dismiss) private var dismiss
    @State private var name = ""
    @State private var isSubmitting = false

    var body: some View {
        NavigationStack {
            Form {
                TextField("Name", text: $name)
            }
            .navigationTitle("New Item")
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel") { dismiss() }
                }
                ToolbarItem(placement: .confirmationAction) {
                    Button("Save") {
                        Task { await submit() }
                    }
                    .disabled(name.isEmpty || isSubmitting)
                }
            }
        }
    }

    private func submit() async {
        isSubmitting = true
        // Save logic
        dismiss()
    }
}
```

### references/swiftui-guides/layout.md

---
description: "Layout patterns, view structure, composition, and subview extraction"
---
# SwiftUI Layout & View Structure Reference

Comprehensive guide to stack layouts, view composition, subview extraction, and layout best practices.

## Relative Layout Over Constants

```swift
// Good - relative to actual layout
GeometryReader { geometry in
    VStack {
        HeaderView()
            .frame(height: geometry.size.height * 0.2)
        ContentView()
    }
}

// Avoid - magic numbers that don't adapt
VStack {
    HeaderView()
        .frame(height: 150)  // Doesn't adapt to different screens
    ContentView()
}
```

---

## Context-Agnostic Views

Views should work in any context. Never assume presentation style or screen size.

```swift
// Good - adapts to given space
struct ProfileCard: View {
    let user: User

    var body: some View {
        VStack {
            Image(user.avatar)
                .resizable()
                .aspectRatio(contentMode: .fit)
            Text(user.name)
            Spacer()
        }
        .padding()
    }
}

// Avoid - assumes full screen
Image(user.avatar)
    .frame(width: UIScreen.main.bounds.width)  // Wrong!
```

---

## Own Your Container

Custom views should own static containers but not lazy/repeatable ones.

```swift
// Good - owns static container
struct HeaderView: View {
    var body: some View {
        HStack {
            Image(systemName: "star")
            Text("Title")
            Spacer()
        }
    }
}
```

---

## View Structure Principles

SwiftUI's diffing algorithm compares view hierarchies to determine what needs updating.

### Prefer Modifiers Over Conditional Views

```swift
// Good - same view, different states
SomeView()
    .opacity(isVisible ? 1 : 0)

// Avoid - creates/destroys view identity
if isVisible {
    SomeView()
}
```

Use conditionals when you truly have **different views**:

```swift
// Correct - fundamentally different views
if isLoggedIn {
    DashboardView()
} else {
    LoginView()
}
```

---

## Extract Subviews, Not Computed Properties

### The Problem with @ViewBuilder Functions

```swift
// BAD - re-executes complexSection() on every tap
struct ParentView: View {
    @State private var count = 0

    var body: some View {
        VStack {
            Button("Tap: \(count)") { count += 1 }
            complexSection()  // Re-executes every tap!
        }
    }

    @ViewBuilder
    func complexSection() -> some View {
        ForEach(0..<100) { i in
            HStack {
                Image(systemName: "star")
                Text("Item \(i)")
            }
        }
    }
}
```

### The Solution: Separate Structs

```swift
// GOOD - ComplexSection body SKIPPED when its inputs don't change
struct ParentView: View {
    @State private var count = 0

    var body: some View {
        VStack {
            Button("Tap: \(count)") { count += 1 }
            ComplexSection()  // Body skipped during re-evaluation
        }
    }
}

struct ComplexSection: View {
    var body: some View {
        ForEach(0..<100) { i in
            HStack {
                Image(systemName: "star")
                Text("Item \(i)")
            }
        }
    }
}
```

---

## Container View Pattern

```swift
// BAD - closure prevents SwiftUI from skipping updates
struct MyContainer<Content: View>: View {
    let content: () -> Content
    var body: some View {
        VStack { Text("Header"); content() }
    }
}

// GOOD - view can be compared
struct MyContainer<Content: View>: View {
    @ViewBuilder let content: Content
    var body: some View {
        VStack { Text("Header"); content }
    }
}
```

---

## ZStack vs overlay/background

Use `ZStack` to **compose multiple peer views** that should be layered together.

Prefer `overlay` / `background` when **decorating a primary view**.

```swift
// GOOD - decoration in overlay
Button("Continue") { }
.overlay(alignment: .trailing) {
    Image(systemName: "lock.fill")
        .padding(.trailing, 8)
}

// GOOD - background shape takes parent size
HStack(spacing: 12) {
    Image(systemName: "tray")
    Text("Inbox")
}
.background {
    Capsule()
        .strokeBorder(.blue, lineWidth: 2)
}
```

---

## Layout Performance

### Avoid Layout Thrash

```swift
// Bad - deep nesting, excessive layout passes
VStack { HStack { VStack { HStack { Text("Deep") } } } }

// Good - flatter hierarchy
VStack { Text("Shallow"); Text("Structure") }
```

### Minimize GeometryReader (use iOS 17+ alternatives)

```swift
// Good - single geometry reader or containerRelativeFrame
containerRelativeFrame(.horizontal) { width, _ in
    width * 0.8
}
```

### Gate Frequent Geometry Updates

```swift
// Good - gate by threshold
.onPreferenceChange(ViewSizeKey.self) { size in
    let difference = abs(size.width - currentSize.width)
    if difference > 10 { currentSize = size }
}
```

---

## View Logic and Testability

```swift
// Good - logic in testable model (iOS 17+)
@Observable
@MainActor
final class LoginViewModel {
    var email = ""
    var password = ""
    var isValid: Bool {
        !email.isEmpty && password.count >= 8
    }

    func login() async throws { }
}

struct LoginView: View {
    @State private var viewModel = LoginViewModel()

    var body: some View {
        Form {
            TextField("Email", text: $viewModel.email)
            SecureField("Password", text: $viewModel.password)
            Button("Login") {
                Task { try? await viewModel.login() }
            }
            .disabled(!viewModel.isValid)
        }
    }
}
```

---

## Action Handlers

```swift
// Good - action references method
struct PublishView: View {
    @State private var viewModel = PublishViewModel()

    var body: some View {
        Button("Publish Project", action: viewModel.handlePublish)
    }
}
```

### references/swiftui-guides/liquid-glass.md

---
description: "Liquid Glass material effects for iOS 26+"
---
# SwiftUI Liquid Glass Reference (iOS 26+)

## Overview

Liquid Glass is Apple's new design language introduced in iOS 26. It provides translucent, dynamic surfaces that respond to content and user interaction. This reference covers the native SwiftUI APIs for implementing Liquid Glass effects.

## Availability

All Liquid Glass APIs require iOS 26 or later. Always provide fallbacks:

```swift
if #available(iOS 26, *) {
    // Liquid Glass implementation
} else {
    // Fallback using materials
}
```

## Core APIs

### glassEffect Modifier

The primary modifier for applying glass effects to views:

```swift
.glassEffect(_ style: GlassEffectStyle = .regular, in shape: some Shape = .rect)
```

#### Basic Usage

```swift
Text("Hello")
    .padding()
    .glassEffect()  // Default regular style, rect shape
```

#### With Shape

```swift
Text("Rounded Glass")
    .padding()
    .glassEffect(in: .rect(cornerRadius: 16))

Image(systemName: "star")
    .padding()
    .glassEffect(in: .circle)

Text("Capsule")
    .padding(.horizontal, 20)
    .padding(.vertical, 10)
    .glassEffect(in: .capsule)
```

### GlassEffectStyle

#### Prominence Levels

```swift
.glassEffect(.regular)     // Standard glass appearance
.glassEffect(.prominent)   // More visible, higher contrast
```

#### Tinting

Add color tint to the glass:

```swift
.glassEffect(.regular.tint(.blue))
.glassEffect(.prominent.tint(.red.opacity(0.3)))
```

#### Interactivity

Make glass respond to touch/pointer hover:

```swift
// Interactive glass - responds to user interaction
.glassEffect(.regular.interactive())

// Combined with tint
.glassEffect(.regular.tint(.blue).interactive())
```

**Important**: Only use `.interactive()` on elements that actually respond to user input (buttons, tappable views, focusable elements).

## GlassEffectContainer

Wraps multiple glass elements for proper visual grouping and spacing:

```swift
GlassEffectContainer {
    HStack {
        Button("One") { }
            .glassEffect()
        Button("Two") { }
            .glassEffect()
    }
}
```

### With Spacing

Control the visual spacing between glass elements:

```swift
GlassEffectContainer(spacing: 24) {
    HStack(spacing: 24) {
        GlassChip(icon: "pencil")
        GlassChip(icon: "eraser")
        GlassChip(icon: "trash")
    }
}
```

**Note**: The container's `spacing` parameter should match the actual spacing in your layout for proper glass effect rendering.

## Glass Button Styles

Built-in button styles for glass appearance:

```swift
// Standard glass button
Button("Action") { }
    .buttonStyle(.glass)

// Prominent glass button (higher visibility)
Button("Primary Action") { }
    .buttonStyle(.glassProminent)
```

### Custom Glass Buttons

For more control, apply glass effect manually:

```swift
Button(action: { }) {
    Label("Settings", systemImage: "gear")
        .padding()
}
.glassEffect(.regular.interactive(), in: .capsule)
```

## Morphing Transitions

Create smooth transitions between glass elements using `glassEffectID` and `@Namespace`:

```swift
struct MorphingExample: View {
    @Namespace private var animation
    @State private var isExpanded = false

    var body: some View {
        GlassEffectContainer {
            if isExpanded {
                ExpandedCard()
                    .glassEffect()
                    .glassEffectID("card", in: animation)
            } else {
                CompactCard()
                    .glassEffect()
                    .glassEffectID("card", in: animation)
            }
        }
        .animation(.smooth, value: isExpanded)
    }
}
```

### Requirements for Morphing

1. Both views must have the same `glassEffectID`
2. Use the same `@Namespace`
3. Wrap in `GlassEffectContainer`
4. Apply animation to the container or parent

## Modifier Order

**Critical**: Apply `glassEffect` after layout and visual modifiers:

```swift
// CORRECT order
Text("Label")
    .font(.headline)           // 1. Typography
    .foregroundStyle(.primary) // 2. Color
    .padding()                 // 3. Layout
    .glassEffect()             // 4. Glass effect LAST

// WRONG order - glass applied too early
Text("Label")
    .glassEffect()             // Wrong position
    .padding()
    .font(.headline)
```

## Complete Examples

### Toolbar with Glass Buttons

```swift
struct GlassToolbar: View {
    var body: some View {
        if #available(iOS 26, *) {
            GlassEffectContainer(spacing: 16) {
                HStack(spacing: 16) {
                    ToolbarButton(icon: "pencil", action: { })
                    ToolbarButton(icon: "eraser", action: { })
                    ToolbarButton(icon: "scissors", action: { })
                    Spacer()
                    ToolbarButton(icon: "square.and.arrow.up", action: { })
                }
                .padding(.horizontal)
            }
        } else {
            // Fallback toolbar
            HStack(spacing: 16) {
                // ... fallback implementation
            }
        }
    }
}

struct ToolbarButton: View {
    let icon: String
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            Image(systemName: icon)
                .font(.title2)
                .frame(width: 44, height: 44)
        }
        .glassEffect(.regular.interactive(), in: .circle)
    }
}
```

### Card with Glass Effect

```swift
struct GlassCard: View {
    let title: String
    let subtitle: String

    var body: some View {
        if #available(iOS 26, *) {
            cardContent
                .glassEffect(.regular, in: .rect(cornerRadius: 20))
        } else {
            cardContent
                .background(.ultraThinMaterial, in: RoundedRectangle(cornerRadius: 20))
        }
    }

    private var cardContent: some View {
        VStack(alignment: .leading, spacing: 8) {
            Text(title)
                .font(.headline)
            Text(subtitle)
                .font(.subheadline)
                .foregroundStyle(.secondary)
        }
        .padding()
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}
```

### Segmented Control

```swift
struct GlassSegmentedControl: View {
    @Binding var selection: Int
    let options: [String]
    @Namespace private var animation

    var body: some View {
        if #available(iOS 26, *) {
            GlassEffectContainer(spacing: 4) {
                HStack(spacing: 4) {
                    ForEach(options.indices, id: \.self) { index in
                        Button(options[index]) {
                            withAnimation(.smooth) {
                                selection = index
                            }
                        }
                        .padding(.horizontal, 16)
                        .padding(.vertical, 8)
                        .glassEffect(
                            selection == index ? .prominent.interactive() : .regular.interactive(),
                            in: .capsule
                        )
                        .glassEffectID(selection == index ? "selected" : "option\(index)", in: animation)
                    }
                }
                .padding(4)
            }
        } else {
            Picker("Options", selection: $selection) {
                ForEach(options.indices, id: \.self) { index in
                    Text(options[index]).tag(index)
                }
            }
            .pickerStyle(.segmented)
        }
    }
}
```

## Fallback Strategies

### Using Materials

```swift
if #available(iOS 26, *) {
    content.glassEffect()
} else {
    content.background(.ultraThinMaterial, in: RoundedRectangle(cornerRadius: 16))
}
```

### Available Materials for Fallback

- `.ultraThinMaterial` - Closest to glass appearance
- `.thinMaterial` - Slightly more opaque
- `.regularMaterial` - Standard blur
- `.thickMaterial` - More opaque
- `.ultraThickMaterial` - Most opaque

### Conditional Modifier Extension

```swift
extension View {
    @ViewBuilder
    func glassEffectWithFallback(
        _ style: GlassEffectStyle = .regular,
        in shape: some Shape = .rect,
        fallbackMaterial: Material = .ultraThinMaterial
    ) -> some View {
        if #available(iOS 26, *) {
            self.glassEffect(style, in: shape)
        } else {
            self.background(fallbackMaterial, in: shape)
        }
    }
}
```

## Best Practices

### Do

- Use `GlassEffectContainer` for grouped glass elements
- Apply glass after layout modifiers
- Use `.interactive()` only on tappable elements
- Match container spacing with layout spacing
- Provide material-based fallbacks for older iOS
- Keep glass shapes consistent within a feature

### Don't

- Apply glass to every element (use sparingly)
- Use `.interactive()` on static content
- Mix different corner radii arbitrarily
- Forget iOS version checks
- Apply glass before padding/frame modifiers
- Nest `GlassEffectContainer` unnecessarily

## Checklist

- [ ] `#available(iOS 26, *)` with fallback
- [ ] `GlassEffectContainer` wraps grouped elements
- [ ] `.glassEffect()` applied after layout modifiers
- [ ] `.interactive()` only on user-interactable elements
- [ ] `glassEffectID` with `@Namespace` for morphing
- [ ] Consistent shapes and spacing across feature
- [ ] Container spacing matches layout spacing
- [ ] Appropriate prominence levels used

### references/swiftui-guides/list-patterns.md

---
description: "List composition, ForEach patterns, swipe actions, and sections"
---
# SwiftUI List Patterns Reference

## ForEach Identity and Stability

**Always provide stable identity for `ForEach`.** Never use `.indices` for dynamic content.

```swift
// Good - stable identity via Identifiable
extension User: Identifiable {
    var id: String { userId }
}

ForEach(users) { user in
    UserRow(user: user)
}

// Good - stable identity via keypath
ForEach(users, id: \.userId) { user in
    UserRow(user: user)
}

// Wrong - indices create static content
ForEach(users.indices, id: \.self) { index in
    UserRow(user: users[index])  // Can crash on removal!
}

// Wrong - unstable identity
ForEach(users, id: \.self) { user in
    UserRow(user: user)  // Only works if User is Hashable and stable
}
```

**Critical**: Ensure **constant number of views per element** in `ForEach`:

```swift
// Good - consistent view count
ForEach(items) { item in
    ItemRow(item: item)
}

// Bad - variable view count breaks identity
ForEach(items) { item in
    if item.isSpecial {
        SpecialRow(item: item)
        DetailRow(item: item)
    } else {
        RegularRow(item: item)
    }
}
```

**Avoid inline filtering:**

```swift
// Bad - unstable identity, changes on every update
ForEach(items.filter { $0.isEnabled }) { item in
    ItemRow(item: item)
}

// Good - prefilter and cache
@State private var enabledItems: [Item] = []

var body: some View {
    ForEach(enabledItems) { item in
        ItemRow(item: item)
    }
    .onChange(of: items) { _, newItems in
        enabledItems = newItems.filter { $0.isEnabled }
    }
}
```

**Avoid `AnyView` in list rows:**

```swift
// Bad - hides identity, increases cost
ForEach(items) { item in
    AnyView(item.isSpecial ? SpecialRow(item: item) : RegularRow(item: item))
}

// Good - Create a unified row view
ForEach(items) { item in
    ItemRow(item: item)
}

struct ItemRow: View {
    let item: Item

    var body: some View {
        if item.isSpecial {
            SpecialRow(item: item)
        } else {
            RegularRow(item: item)
        }
    }
}
```

**Why**: Stable identity is critical for performance and animations. Unstable identity causes excessive diffing, broken animations, and potential crashes.

## Enumerated Sequences

**Always convert enumerated sequences to arrays. To be able to use them in a ForEach.**

```swift
let items = ["A", "B", "C"]

// Correct
ForEach(Array(items.enumerated()), id: \.offset) { index, item in
    Text("\(index): \(item)")
}

// Wrong - Doesn't compile, enumerated() isn't an array
ForEach(items.enumerated(), id: \.offset) { index, item in
    Text("\(index): \(item)")
}
```

## List with Custom Styling

```swift
// Remove default background and separators
List(items) { item in
    ItemRow(item: item)
        .listRowInsets(EdgeInsets(top: 8, leading: 16, bottom: 8, trailing: 16))
        .listRowSeparator(.hidden)
}
.listStyle(.plain)
.scrollContentBackground(.hidden)
.background(Color.customBackground)
.environment(\.defaultMinListRowHeight, 1)  // Allows custom row heights
```

## List with Pull-to-Refresh

```swift
List(items) { item in
    ItemRow(item: item)
}
.refreshable {
    await loadItems()
}
```

## Summary Checklist

- [ ] ForEach uses stable identity (never `.indices` for dynamic content)
- [ ] Constant number of views per ForEach element
- [ ] No inline filtering in ForEach (prefilter and cache instead)
- [ ] No `AnyView` in list rows
- [ ] Don't convert enumerated sequences to arrays
- [ ] Use `.refreshable` for pull-to-refresh
- [ ] Custom list styling uses appropriate modifiers

### references/swiftui-guides/media.md

---
description: "PhotosPicker, camera, MapKit, and media patterns"
---
# SwiftUI Media Reference

## PhotosPicker

```swift
import PhotosUI

struct PhotoPickerView: View {
    @State private var selectedItem: PhotosPickerItem?
    @State private var selectedImage: Image?

    var body: some View {
        VStack {
            if let selectedImage {
                selectedImage
                    .resizable()
                    .aspectRatio(contentMode: .fit)
                    .frame(maxHeight: 300)
            }

            PhotosPicker("Select Photo", selection: $selectedItem, matching: .images)
        }
        .onChange(of: selectedItem) { _, newItem in
            Task {
                if let data = try? await newItem?.loadTransferable(type: Data.self),
                   let uiImage = UIImage(data: data) {
                    selectedImage = Image(uiImage: uiImage)
                }
            }
        }
    }
}
```

### Multiple Photo Selection

```swift
@State private var selectedItems: [PhotosPickerItem] = []

PhotosPicker("Select Photos", selection: $selectedItems, maxSelectionCount: 5, matching: .images)
```

## MapKit Integration

```swift
import MapKit

struct MapView: View {
    @State private var position: MapCameraPosition = .automatic
    let annotations: [Location]

    var body: some View {
        Map(position: $position) {
            ForEach(annotations) { location in
                Marker(location.name, coordinate: location.coordinate)
            }
        }
        .mapControls {
            MapUserLocationButton()
            MapCompass()
            MapScaleView()
        }
    }
}
```

### Map with Custom Annotations

```swift
Map(position: $position) {
    ForEach(places) { place in
        Annotation(place.name, coordinate: place.coordinate) {
            Image(systemName: "mappin.circle.fill")
                .foregroundStyle(.red)
                .font(.title)
        }
    }
}
```

## Location Services

```swift
import CoreLocation

@Observable
@MainActor
final class LocationManager: NSObject, CLLocationManagerDelegate {
    private let manager = CLLocationManager()
    var location: CLLocation?
    var authorizationStatus: CLAuthorizationStatus = .notDetermined

    override init() {
        super.init()
        manager.delegate = self
    }

    func requestPermission() {
        manager.requestWhenInUseAuthorization()
    }

    nonisolated func locationManager(_ manager: CLLocationManager, didUpdateLocations locations: [CLLocation]) {
        Task { @MainActor in
            location = locations.last
        }
    }

    nonisolated func locationManagerDidChangeAuthorization(_ manager: CLLocationManager) {
        Task { @MainActor in
            authorizationStatus = manager.authorizationStatus
        }
    }
}
```

## Camera Access

```swift
struct CameraView: UIViewControllerRepresentable {
    @Binding var image: UIImage?
    @Environment(\.dismiss) private var dismiss

    func makeUIViewController(context: Context) -> UIImagePickerController {
        let picker = UIImagePickerController()
        picker.sourceType = .camera
        picker.delegate = context.coordinator
        return picker
    }

    func updateUIViewController(_ uiViewController: UIImagePickerController, context: Context) {}

    func makeCoordinator() -> Coordinator {
        Coordinator(self)
    }

    class Coordinator: NSObject, UIImagePickerControllerDelegate, UINavigationControllerDelegate {
        let parent: CameraView
        init(_ parent: CameraView) { self.parent = parent }

        func imagePickerController(_ picker: UIImagePickerController, didFinishPickingMediaWithInfo info: [UIImagePickerController.InfoKey: Any]) {
            parent.image = info[.originalImage] as? UIImage
            parent.dismiss()
        }
    }
}
```

### references/swiftui-guides/modern-apis.md

---
description: "Modern SwiftUI API patterns and migration from deprecated APIs"
---
# Modern SwiftUI APIs Reference

## Overview

This reference covers modern SwiftUI API usage patterns and deprecated API replacements. Always use the latest APIs to ensure forward compatibility and access to new features.

## Styling and Appearance

### foregroundStyle() vs foregroundColor()

**Always use `foregroundStyle()` instead of `foregroundColor()`.**

```swift
// Modern (Correct)
Text("Hello")
    .foregroundStyle(.primary)

Image(systemName: "star")
    .foregroundStyle(.blue)

// Legacy (Avoid)
Text("Hello")
    .foregroundColor(.primary)
```

**Why**: `foregroundStyle()` supports hierarchical styles, gradients, and materials, making it more flexible and future-proof.

### clipShape() vs cornerRadius()

**Always use `clipShape(.rect(cornerRadius:))` instead of `cornerRadius()`.**

```swift
// Modern (Correct)
Image("photo")
    .clipShape(.rect(cornerRadius: 12))

VStack {
    // content
}
.clipShape(.rect(cornerRadius: 16))

// Legacy (Avoid)
Image("photo")
    .cornerRadius(12)
```

**Why**: `cornerRadius()` is deprecated. `clipShape()` is more explicit and supports all shape types.

### fontWeight() vs bold()

**Don't apply `fontWeight()` unless there's a good reason. Always use `bold()` for bold text.**

```swift
// Correct
Text("Important")
    .bold()

// Avoid (unless you need a specific weight)
Text("Important")
    .fontWeight(.bold)

// Acceptable (specific weight needed)
Text("Semibold")
    .fontWeight(.semibold)
```

## Navigation

### NavigationStack vs NavigationView

**Always use `NavigationStack` instead of `NavigationView`.**

```swift
// Modern (Correct)
NavigationStack {
    List(items) { item in
        NavigationLink(value: item) {
            Text(item.name)
        }
    }
    .navigationDestination(for: Item.self) { item in
        DetailView(item: item)
    }
}

// Legacy (Avoid)
NavigationView {
    List(items) { item in
        NavigationLink(destination: DetailView(item: item)) {
            Text(item.name)
        }
    }
}
```

### navigationDestination(for:)

**Use `navigationDestination(for:)` for type-safe navigation.**

```swift
struct ContentView: View {
    var body: some View {
        NavigationStack {
            List {
                NavigationLink("Profile", value: Route.profile)
                NavigationLink("Settings", value: Route.settings)
            }
            .navigationDestination(for: Route.self) { route in
                switch route {
                case .profile:
                    ProfileView()
                case .settings:
                    SettingsView()
                }
            }
        }
    }
}

enum Route: Hashable {
    case profile
    case settings
}
```

## Tabs

### Tab API vs tabItem()

**For iOS 18 and later, prefer the `Tab` API over `tabItem()` to access modern tab features, and use availability checks or `tabItem()` for earlier OS versions.**

```swift
// Modern (Correct) - iOS 18+
TabView {
    Tab("Home", systemImage: "house") {
        HomeView()
    }
    
    Tab("Search", systemImage: "magnifyingglass") {
        SearchView()
    }
    
    Tab("Profile", systemImage: "person") {
        ProfileView()
    }
}

// Legacy (Avoid)
TabView {
    HomeView()
        .tabItem {
            Label("Home", systemImage: "house")
        }
}
```

**Important**: When using `Tab(role:)` with roles, you must use the new `Tab { } label: { }` syntax for all tabs. Mixing with `.tabItem()` causes compilation errors.

```swift
// Correct - all tabs use Tab syntax
TabView {
    Tab(role: .search) {
        SearchView()
    } label: {
        Label("Search", systemImage: "magnifyingglass")
    }
    
    Tab {
        HomeView()
    } label: {
        Label("Home", systemImage: "house")
    }
}

// Wrong - mixing Tab and tabItem causes errors
TabView {
    Tab(role: .search) {
        SearchView()
    } label: {
        Label("Search", systemImage: "magnifyingglass")
    }
    
    HomeView()  // Error: can't mix with Tab(role:)
        .tabItem {
            Label("Home", systemImage: "house")
        }
}
```

## Interactions

### Button vs onTapGesture()

**Never use `onTapGesture()` unless you specifically need tap location or tap count. Always use `Button` otherwise.**

```swift
// Correct - standard tap action
Button("Tap me") {
    performAction()
}

// Correct - need tap location
Text("Tap anywhere")
    .onTapGesture { location in
        handleTap(at: location)
    }

// Correct - need tap count
Image("photo")
    .onTapGesture(count: 2) {
        handleDoubleTap()
    }

// Wrong - use Button instead
Text("Tap me")
    .onTapGesture {
        performAction()
    }
```

**Why**: `Button` provides proper accessibility, visual feedback, and semantic meaning. Use `onTapGesture()` only when you need its specific features.

### Button with Images

**Always specify text alongside images in buttons for accessibility.**

```swift
// Correct - includes text label
Button("Add Item", systemImage: "plus") {
    addItem()
}

// Also correct - custom label
Button {
    addItem()
} label: {
    Label("Add Item", systemImage: "plus")
}

// Wrong - image only, no text
Button {
    addItem()
} label: {
    Image(systemName: "plus")
}
```

## Layout and Sizing

### Avoid UIScreen.main.bounds

**Never use `UIScreen.main.bounds` to read available space.**

```swift
// Wrong - uses UIKit, doesn't respect safe areas
let screenWidth = UIScreen.main.bounds.width

// Correct - use GeometryReader
GeometryReader { geometry in
    Text("Width: \(geometry.size.width)")
}

// Better - use containerRelativeFrame (iOS 17+)
Text("Full width")
    .containerRelativeFrame(.horizontal)

// Best - let SwiftUI handle sizing
Text("Auto-sized")
    .frame(maxWidth: .infinity)
```

### GeometryReader Alternatives

> **iOS 17+**: `containerRelativeFrame` and `visualEffect` require iOS 17 or later.

**Don't use `GeometryReader` if a newer alternative works.**

```swift
// Modern - containerRelativeFrame
Image("hero")
    .resizable()
    .containerRelativeFrame(.horizontal) { length, axis in
        length * 0.8
    }

// Modern - visualEffect for position-based effects
Text("Parallax")
    .visualEffect { content, geometry in
        content.offset(y: geometry.frame(in: .global).minY * 0.5)
    }

// Legacy - only use if necessary
GeometryReader { geometry in
    Image("hero")
        .frame(width: geometry.size.width * 0.8)
}
```

## Type Erasure

### Avoid AnyView

**Avoid `AnyView` unless absolutely required.**

```swift
// Prefer - use @ViewBuilder
@ViewBuilder
func content() -> some View {
    if condition {
        Text("Option A")
    } else {
        Image(systemName: "photo")
    }
}

// Avoid - type erasure has performance cost
func content() -> AnyView {
    if condition {
        return AnyView(Text("Option A"))
    } else {
        return AnyView(Image(systemName: "photo"))
    }
}

// Acceptable - when protocol conformance requires it
var body: some View {
    // Complex conditional logic that requires type erasure
}
```

## Styling Best Practices

### Dynamic Type

**Don't force specific font sizes. Prefer Dynamic Type.**

```swift
// Correct - respects user's text size preferences
Text("Title")
    .font(.title)

Text("Body")
    .font(.body)

// Avoid - fixed size doesn't scale
Text("Title")
    .font(.system(size: 24))
```

### UIKit Colors

**Avoid using UIKit colors in SwiftUI code.**

```swift
// Correct - SwiftUI colors
Text("Hello")
    .foregroundStyle(.blue)
    .background(.gray.opacity(0.2))

// Wrong - UIKit colors
Text("Hello")
    .foregroundColor(Color(UIColor.systemBlue))
    .background(Color(UIColor.systemGray))
```

## Static Member Lookup

**Prefer static member lookup to struct instances.**

```swift
// Correct - static member lookup
Circle()
    .fill(.blue)
Button("Action") { }
    .buttonStyle(.borderedProminent)

// Verbose - unnecessary struct instantiation
Circle()
    .fill(Color.blue)
Button("Action") { }
    .buttonStyle(BorderedProminentButtonStyle())
```

## Summary Checklist

- [ ] Use `foregroundStyle()` instead of `foregroundColor()`
- [ ] Use `clipShape(.rect(cornerRadius:))` instead of `cornerRadius()`
- [ ] Use `Tab` API instead of `tabItem()`
- [ ] Use `Button` instead of `onTapGesture()` (unless need location/count)
- [ ] Use `NavigationStack` instead of `NavigationView`
- [ ] Use `navigationDestination(for:)` for type-safe navigation
- [ ] Avoid `AnyView` unless required
- [ ] Avoid `UIScreen.main.bounds`
- [ ] Avoid `GeometryReader` when alternatives exist
- [ ] Use Dynamic Type instead of fixed font sizes
- [ ] Avoid hard-coded padding/spacing unless requested
- [ ] Avoid UIKit colors in SwiftUI
- [ ] Use static member lookup (`.blue` vs `Color.blue`)
- [ ] Include text labels with button images
- [ ] Use `bold()` instead of `fontWeight(.bold)`

### references/swiftui-guides/navigation.md

---
description: "Navigation architecture, sheet presentation, and routing patterns"
---
# SwiftUI Navigation Reference

Comprehensive guide to NavigationStack, TabView, sheets, fullScreenCover, and routing patterns.

## Pattern Selection Guide

| Pattern | When to Use |
|---------|-------------|
| `NavigationStack` | Hierarchical drill-down (list → detail → edit) |
| `TabView` with `Tab` API | 3+ distinct top-level peer sections |
| `.sheet(item:)` | Creation forms, secondary actions, settings |
| `.fullScreenCover` | Immersive experiences (media player, onboarding) |
| `NavigationStack` + `.sheet` | Most MVPs with 2-4 features |

---

## NavigationStack

### Type-Safe Navigation

```swift
struct ContentView: View {
    var body: some View {
        NavigationStack {
            List {
                NavigationLink("Profile", value: Route.profile)
                NavigationLink("Settings", value: Route.settings)
            }
            .navigationDestination(for: Route.self) { route in
                switch route {
                case .profile:
                    ProfileView()
                case .settings:
                    SettingsView()
                }
            }
        }
    }
}

enum Route: Hashable {
    case profile
    case settings
}
```

### Programmatic Navigation

```swift
struct ContentView: View {
    @State private var navigationPath = NavigationPath()

    var body: some View {
        NavigationStack(path: $navigationPath) {
            List {
                Button("Go to Detail") {
                    navigationPath.append(DetailRoute.item(id: 1))
                }
            }
            .navigationDestination(for: DetailRoute.self) { route in
                switch route {
                case .item(let id):
                    ItemDetailView(id: id)
                }
            }
        }
    }
}

enum DetailRoute: Hashable {
    case item(id: Int)
}
```

---

## TabView

Use when the app has 3+ distinct, peer-level sections:

```swift
TabView {
    Tab("Home", systemImage: "house") {
        HomeView()
    }
    Tab("Search", systemImage: "magnifyingglass") {
        SearchView()
    }
    Tab("Profile", systemImage: "person") {
        ProfileView()
    }
}
```

---

## Sheet Patterns

### Item-Driven Sheets (Preferred)

```swift
// Good - item-driven
@State private var selectedItem: Item?

var body: some View {
    List(items) { item in
        Button(item.name) {
            selectedItem = item
        }
    }
    .sheet(item: $selectedItem) { item in
        ItemDetailSheet(item: item)
    }
}

// Avoid - boolean flag requires separate state
@State private var showSheet = false
@State private var selectedItem: Item?
```

**Why**: `.sheet(item:)` automatically handles presentation state and avoids optional unwrapping.

### Sheets Own Their Actions

Sheets should handle their own dismiss and actions internally.

```swift
struct EditItemSheet: View {
    @Environment(\.dismiss) private var dismiss
    @Environment(DataStore.self) private var store

    let item: Item
    @State private var name: String
    @State private var isSaving = false

    init(item: Item) {
        self.item = item
        _name = State(initialValue: item.name)
    }

    var body: some View {
        NavigationStack {
            Form {
                TextField("Name", text: $name)
            }
            .navigationTitle("Edit Item")
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel") { dismiss() }
                }
                ToolbarItem(placement: .confirmationAction) {
                    Button(isSaving ? "Saving..." : "Save") {
                        Task { await save() }
                    }
                    .disabled(isSaving || name.isEmpty)
                }
            }
        }
    }

    private func save() async {
        isSaving = true
        await store.updateItem(item, name: name)
        dismiss()
    }
}
```

---

## Full Screen Cover

```swift
@State private var showOnboarding = false

.fullScreenCover(isPresented: $showOnboarding) {
    OnboardingView()
}
```

---

## Popover

```swift
@State private var showPopover = false

Button("Show Popover") {
    showPopover = true
}
.popover(isPresented: $showPopover) {
    PopoverContentView()
        .presentationCompactAdaptation(.popover)
}
```

---

## Alert with Actions

```swift
.alert("Delete Item?", isPresented: $showAlert) {
    Button("Delete", role: .destructive) { deleteItem() }
    Button("Cancel", role: .cancel) { }
} message: {
    Text("This action cannot be undone.")
}
```

---

## Confirmation Dialog

```swift
.confirmationDialog("Choose an option", isPresented: $showDialog) {
    Button("Option 1") { handleOption1() }
    Button("Option 2") { handleOption2() }
    Button("Cancel", role: .cancel) { }
}
```

---

## Type-Safe Routing

Always use `navigationDestination(for:)` for type-safe routing:

```swift
.navigationDestination(for: Note.self) { note in
    NoteDetailView(note: note)
}
.navigationDestination(for: Category.self) { category in
    CategoryView(category: category)
}
```

### references/swiftui-guides/performance.md

---
description: "Performance optimization, lazy loading, image patterns, and concurrency"
---
# SwiftUI Performance Reference

Comprehensive guide to performance optimization, lazy loading, image handling, and concurrency patterns.

## Avoid Redundant State Updates

```swift
// BAD - triggers update even if value unchanged
.onReceive(publisher) { value in
    self.currentValue = value
}

// GOOD - only update when different
.onReceive(publisher) { value in
    if self.currentValue != value {
        self.currentValue = value
    }
}
```

---

## Optimize Hot Paths

```swift
// GOOD - only update when threshold crossed
.onPreferenceChange(ScrollOffsetKey.self) { offset in
    let shouldShow = offset.y <= -32
    if shouldShow != shouldShowTitle {
        shouldShowTitle = shouldShow
    }
}
```

---

## Pass Only What Views Need

```swift
// Good - pass specific values
struct SettingsView: View {
    @State private var config = AppConfig()

    var body: some View {
        VStack {
            ThemeSelector(theme: config.theme)
            FontSizeSlider(fontSize: config.fontSize)
        }
    }
}
```

---

## Equatable Views

For views with expensive bodies:

```swift
struct ExpensiveView: View, Equatable {
    let data: SomeData

    static func == (lhs: Self, rhs: Self) -> Bool {
        lhs.data.id == rhs.data.id
    }

    var body: some View { /* Expensive */ }
}

ExpensiveView(data: data).equatable()
```

---

## POD Views for Fast Diffing

POD (Plain Old Data) views use `memcmp` for fastest diffing — only simple value types, no property wrappers.

```swift
// POD view - fastest diffing
struct FastView: View {
    let title: String
    let count: Int
    var body: some View { Text("\(title): \(count)") }
}
```

**Advanced**: Wrap expensive non-POD views in POD parent views.

---

## Lazy Loading

```swift
// GOOD - creates views on demand
ScrollView {
    LazyVStack {
        ForEach(items) { item in
            ExpensiveRow(item: item)
        }
    }
}
```

---

## Task Cancellation

```swift
struct DataView: View {
    @State private var data: [Item] = []

    var body: some View {
        List(data) { item in Text(item.name) }
        .task {
            data = await fetchData()  // Auto-cancelled on disappear
        }
    }
}
```

---

## Debug View Updates

```swift
var body: some View {
    let _ = Self._printChanges()  // Prints what caused body to be called
    VStack { Text("Count: \(count)") }
}
```

---

## Eliminate Unnecessary Dependencies

```swift
// Good - narrow dependency
struct ItemRow: View {
    let item: Item
    let themeColor: Color  // Only depends on what it needs
    var body: some View {
        Text(item.name).foregroundStyle(themeColor)
    }
}
```

---

## Anti-Patterns

### Creating Objects in Body

```swift
// BAD
var body: some View {
    let formatter = DateFormatter()  // Created every body call!
    return Text(formatter.string(from: date))
}

// GOOD
private static let dateFormatter: DateFormatter = {
    let f = DateFormatter(); f.dateStyle = .long; return f
}()
```

### Heavy Computation in Body

```swift
// BAD - sorts array every body call
List(items.sorted { $0.name < $1.name }) { item in Text(item.name) }

// GOOD - compute in model
@Observable @MainActor
final class ItemsViewModel {
    var items: [Item] = []
    var sortedItems: [Item] { items.sorted { $0.name < $1.name } }
}
```

### Unnecessary State

```swift
// BAD - derived state stored separately
@State private var items: [Item] = []
@State private var itemCount: Int = 0  // Unnecessary!

// GOOD - compute derived values
var itemCount: Int { items.count }
```

---

## AsyncImage Best Practices

```swift
AsyncImage(url: imageURL) { phase in
    switch phase {
    case .empty:
        ProgressView()
    case .success(let image):
        image
            .resizable()
            .aspectRatio(contentMode: .fit)
    case .failure:
        Image(systemName: "photo")
            .foregroundStyle(.secondary)
    @unknown default:
        EmptyView()
    }
}
.frame(width: 200, height: 200)
```

---

## Image Downsampling (Optional Optimization)

When you encounter `UIImage(data:)` in scrollable lists or grids:

```swift
struct OptimizedImageView: View {
    let imageData: Data
    let targetSize: CGSize
    @State private var processedImage: UIImage?

    var body: some View {
        Group {
            if let processedImage {
                Image(uiImage: processedImage)
                    .resizable()
                    .aspectRatio(contentMode: .fit)
            } else {
                ProgressView()
            }
        }
        .task {
            processedImage = await decodeAndDownsample(imageData, targetSize: targetSize)
        }
    }

    private func decodeAndDownsample(_ data: Data, targetSize: CGSize) async -> UIImage? {
        await Task.detached {
            guard let source = CGImageSourceCreateWithData(data as CFData, nil) else { return nil }
            let options: [CFString: Any] = [
                kCGImageSourceThumbnailMaxPixelSize: max(targetSize.width, targetSize.height),
                kCGImageSourceCreateThumbnailFromImageAlways: true,
                kCGImageSourceCreateThumbnailWithTransform: true
            ]
            guard let cgImage = CGImageSourceCreateThumbnailAtIndex(source, 0, options as CFDictionary) else { return nil }
            return UIImage(cgImage: cgImage)
        }.value
    }
}
```

---

## SF Symbols

```swift
Image(systemName: "star.fill")
    .foregroundStyle(.yellow)

Image(systemName: "heart.fill")
    .symbolRenderingMode(.multicolor)

// Animated symbols (iOS 17+)
Image(systemName: "antenna.radiowaves.left.and.right")
    .symbolEffect(.variableColor)
```

---

## Common Performance Issues

- View invalidation storms from broad state changes
- Unstable identity in lists causing excessive diffing
- Heavy work in `body` (formatting, sorting, image decoding)
- Layout thrash from deep stacks or preference chains

When performance issues arise, suggest profiling with Instruments (SwiftUI template).

### references/swiftui-guides/scroll-patterns.md

---
description: "ScrollView patterns, scroll position tracking, paging"
---
# SwiftUI ScrollView Patterns Reference

## ScrollView Modifiers

### Hiding Scroll Indicators

**Use `.scrollIndicators(.hidden)` modifier instead of initializer parameter.**

```swift
// Modern (Correct)
ScrollView {
    content
}
.scrollIndicators(.hidden)

// Legacy (Avoid)
ScrollView(showsIndicators: false) {
    content
}
```

## ScrollViewReader for Programmatic Scrolling

**Use `ScrollViewReader` for scroll-to-top, scroll-to-bottom, and anchor-based jumps.**

```swift
struct ChatView: View {
    @State private var messages: [Message] = []
    private let bottomID = "bottom"
    
    var body: some View {
        ScrollViewReader { proxy in
            ScrollView {
                LazyVStack {
                    ForEach(messages) { message in
                        MessageRow(message: message)
                            .id(message.id)
                    }
                    Color.clear
                        .frame(height: 1)
                        .id(bottomID)
                }
            }
            .onChange(of: messages.count) { _, _ in
                withAnimation {
                    proxy.scrollTo(bottomID, anchor: .bottom)
                }
            }
            .onAppear {
                proxy.scrollTo(bottomID, anchor: .bottom)
            }
        }
    }
}
```

### Scroll-to-Top Pattern

```swift
struct FeedView: View {
    @State private var items: [Item] = []
    @State private var scrollToTop = false
    private let topID = "top"
    
    var body: some View {
        ScrollViewReader { proxy in
            ScrollView {
                LazyVStack {
                    Color.clear
                        .frame(height: 1)
                        .id(topID)
                    
                    ForEach(items) { item in
                        ItemRow(item: item)
                    }
                }
            }
            .onChange(of: scrollToTop) { _, shouldScroll in
                if shouldScroll {
                    withAnimation {
                        proxy.scrollTo(topID, anchor: .top)
                    }
                    scrollToTop = false
                }
            }
        }
    }
}
```

**Why**: `ScrollViewReader` provides programmatic scroll control with stable anchors. Always use stable IDs and explicit animations.

## Scroll Position Tracking

### Basic Scroll Position

**Avoid** - Storing scroll position directly triggers view updates on every scroll frame:

```swift
// ❌ Bad Practice - causes unnecessary re-renders
struct ContentView: View {
    @State private var scrollPosition: CGFloat = 0

    var body: some View {
        ScrollView {
            content
                .background(
                    GeometryReader { geometry in
                        Color.clear
                            .preference(
                                key: ScrollOffsetPreferenceKey.self,
                                value: geometry.frame(in: .named("scroll")).minY
                            )
                    }
                )
        }
        .coordinateSpace(name: "scroll")
        .onPreferenceChange(ScrollOffsetPreferenceKey.self) { value in
            scrollPosition = value
        }
    }
}
```

**Preferred** - Check scroll position and update a flag based on thresholds for smoother, more efficient scrolling:

```swift
// ✅ Good Practice - only updates state when crossing threshold
struct ContentView: View {
    @State private var startAnimation: Bool = false

    var body: some View {
        ScrollView {
            content
                .background(
                    GeometryReader { geometry in
                        Color.clear
                            .preference(
                                key: ScrollOffsetPreferenceKey.self,
                                value: geometry.frame(in: .named("scroll")).minY
                            )
                    }
                )
        }
        .coordinateSpace(name: "scroll")
        .onPreferenceChange(ScrollOffsetPreferenceKey.self) { value in
            if value < -100 {
                startAnimation = true
            } else {
                startAnimation = false
            }
        }
    }
}

struct ScrollOffsetPreferenceKey: PreferenceKey {
    static var defaultValue: CGFloat = 0
    static func reduce(value: inout CGFloat, nextValue: () -> CGFloat) {
        value = nextValue()
    }
}
```

### Scroll-Based Header Visibility

```swift
struct ContentView: View {
    @State private var showHeader = true
    
    var body: some View {
        VStack(spacing: 0) {
            if showHeader {
                HeaderView()
                    .transition(.move(edge: .top))
            }
            
            ScrollView {
                content
                    .background(
                        GeometryReader { geometry in
                            Color.clear
                                .preference(
                                    key: ScrollOffsetPreferenceKey.self,
                                    value: geometry.frame(in: .named("scroll")).minY
                                )
                        }
                    )
            }
            .coordinateSpace(name: "scroll")
            .onPreferenceChange(ScrollOffsetPreferenceKey.self) { offset in
                if offset < -50 { // Scrolling down
                   withAnimation { showHeader = false }
                } else if offset > 50 { // Scrolling up
                  withAnimation { showHeader = true }
                }
            }
        }
    }
}
```

## Scroll Transitions and Effects

> **iOS 17+**: All APIs in this section require iOS 17 or later.

### Scroll-Based Opacity

```swift
struct ParallaxView: View {
    var body: some View {
        ScrollView {
            LazyVStack(spacing: 20) {
                ForEach(items) { item in
                    ItemCard(item: item)
                        .visualEffect { content, geometry in
                            let frame = geometry.frame(in: .scrollView)
                            let distance = min(0, frame.minY)
                            return content
                                .opacity(1 + distance / 200)
                        }
                }
            }
        }
    }
}
```

### Parallax Effect

```swift
struct ParallaxHeader: View {
    var body: some View {
        ScrollView {
            VStack(spacing: 0) {
                Image("hero")
                    .resizable()
                    .aspectRatio(contentMode: .fill)
                    .frame(height: 300)
                    .visualEffect { content, geometry in
                        let offset = geometry.frame(in: .scrollView).minY
                        return content
                            .offset(y: offset > 0 ? -offset * 0.5 : 0)
                    }
                    .clipped()
                
                ContentView()
            }
        }
    }
}
```

## Scroll Target Behavior

> **iOS 17+**: All APIs in this section require iOS 17 or later.

### Paging ScrollView

```swift
struct PagingView: View {
    var body: some View {
        ScrollView(.horizontal) {
            LazyHStack(spacing: 0) {
                ForEach(pages) { page in
                    PageView(page: page)
                        .containerRelativeFrame(.horizontal)
                }
            }
            .scrollTargetLayout()
        }
        .scrollTargetBehavior(.paging)
    }
}
```

### Snap to Items

```swift
struct SnapScrollView: View {
    var body: some View {
        ScrollView(.horizontal) {
            LazyHStack(spacing: 16) {
                ForEach(items) { item in
                    ItemCard(item: item)
                        .frame(width: 280)
                }
            }
            .scrollTargetLayout()
        }
        .scrollTargetBehavior(.viewAligned)
        .contentMargins(.horizontal, 20)
    }
}
```

## Summary Checklist

- [ ] Use `.scrollIndicators(.hidden)` instead of initializer parameter
- [ ] Use `ScrollViewReader` with stable IDs for programmatic scrolling
- [ ] Always use explicit animations with `scrollTo()`
- [ ] Use `.visualEffect` for scroll-based visual changes
- [ ] Use `.scrollTargetBehavior(.paging)` for paging behavior
- [ ] Use `.scrollTargetBehavior(.viewAligned)` for snap-to-item behavior
- [ ] Gate frequent scroll position updates by thresholds
- [ ] Use preference keys for custom scroll position tracking

### references/swiftui-guides/state-management.md

---
description: "Property wrapper selection, @Observable patterns, state management best practices"
---
# SwiftUI State Management Reference

## Property Wrapper Selection Guide

| Wrapper | Use When | Notes |
|---------|----------|-------|
| `@State` | Internal view state that triggers updates | Must be `private` |
| `@Binding` | Child view needs to modify parent's state | Don't use for read-only |
| `@Bindable` | iOS 17+: View receives `@Observable` object and needs bindings | For injected observables |
| `let` | Read-only value passed from parent | Simplest option |
| `var` | Read-only value that child observes via `.onChange()` | For reactive reads |

**Legacy (Pre-iOS 17):**
| Wrapper | Use When | Notes |
|---------|----------|-------|
| `@StateObject` | View owns an `ObservableObject` instance | Use `@State` with `@Observable` instead |
| `@ObservedObject` | View receives an `ObservableObject` from outside | Never create inline |

## @State

Always mark `@State` properties as `private`. Use for internal view state that triggers UI updates.

```swift
// Correct
@State private var isAnimating = false
@State private var selectedTab = 0
```

**Why Private?** Marking state as `private` makes it clear what's created by the view versus what's passed in. It also prevents accidentally passing initial values that will be ignored (see "Don't Pass Values as @State" below).

### iOS 17+ with @Observable (Preferred)

**Always prefer `@Observable` over `ObservableObject`.** With iOS 17's `@Observable` macro, use `@State` instead of `@StateObject`:

```swift
@Observable
@MainActor  // Always mark @Observable classes with @MainActor
final class DataModel {
    var name = "Some Name"
    var count = 0
}

struct MyView: View {
    @State private var model = DataModel()  // Use @State, not @StateObject

    var body: some View {
        VStack {
            TextField("Name", text: $model.name)
            Stepper("Count: \(model.count)", value: $model.count)
        }
    }
}
```

**Note**: You may want to mark `@Observable` classes with `@MainActor` to ensure thread safety with SwiftUI, unless your project or package uses Default Actor Isolation set to `MainActor`—in which case, the explicit attribute is redundant and can be omitted.

## @Binding

Use only when child view needs to **modify** parent's state. If child only reads the value, use `let` instead.

```swift
// Parent
struct ParentView: View {
    @State private var isSelected = false

    var body: some View {
        ChildView(isSelected: $isSelected)
    }
}

// Child - will modify the value
struct ChildView: View {
    @Binding var isSelected: Bool

    var body: some View {
        Button("Toggle") {
            isSelected.toggle()
        }
    }
}
```

### When NOT to use @Binding

```swift
// Bad - child only displays, doesn't modify
struct DisplayView: View {
    @Binding var title: String  // Unnecessary
    var body: some View {
        Text(title)
    }
}

// Good - use let for read-only
struct DisplayView: View {
    let title: String
    var body: some View {
        Text(title)
    }
}
```

## @StateObject vs @ObservedObject (Legacy - Pre-iOS 17)

**Note**: These are legacy patterns. Always prefer `@Observable` with `@State` for iOS 17+.

The key distinction is **ownership**:

- `@StateObject`: View **creates and owns** the object
- `@ObservedObject`: View **receives** the object from outside

```swift
// Legacy pattern - use @Observable instead
class MyViewModel: ObservableObject {
    @Published var items: [String] = []
}

// View creates it → @StateObject
struct OwnerView: View {
    @StateObject private var viewModel = MyViewModel()

    var body: some View {
        ChildView(viewModel: viewModel)
    }
}

// View receives it → @ObservedObject
struct ChildView: View {
    @ObservedObject var viewModel: MyViewModel

    var body: some View {
        List(viewModel.items, id: \.self) { Text($0) }
    }
}
```

### Common Mistake

Never create an `ObservableObject` inline with `@ObservedObject`:

```swift
// WRONG - creates new instance on every view update
struct BadView: View {
    @ObservedObject var viewModel = MyViewModel()  // BUG!
}

// CORRECT - owned objects use @StateObject
struct GoodView: View {
    @StateObject private var viewModel = MyViewModel()
}
```

### @StateObject instantiation in View's initializer
If you need to create a @StateObject with initialization parameters in your view's custom initializer, be aware of redundant allocations and hidden side effects.

```swift
// WRONG - creates a new ViewModel instance each time the view's initializer is called
// (which can happen multiple times during SwiftUI's structural identity evaluation)
struct MovieDetailsView: View {
    
    @StateObject private var viewModel: MovieDetailsViewModel
    
    init(movie: Movie) {
        let viewModel = MovieDetailsViewModel(movie: movie)
        _viewModel = StateObject(wrappedValue: viewModel)      
    }
    
    var body: some View {
        // ...
    }
}

// CORRECT - creation in @autoclosure prevents multiple instantiations
struct MovieDetailsView: View {
    
    @StateObject private var viewModel: MovieDetailsViewModel
    
    init(movie: Movie) {
        _viewModel = StateObject(
            wrappedValue: MovieDetailsViewModel(movie: movie)
        )      
    }
    
    var body: some View {
        // ...
    }
}
```

**Modern Alternative**: Use `@Observable` with `@State` instead of `ObservableObject` patterns.

## Don't Pass Values as @State

**Critical**: Never declare passed values as `@State` or `@StateObject`. The value you provide is only an initial value and won't update.

```swift
// Parent
struct ParentView: View {
    @State private var item = Item(name: "Original")
    
    var body: some View {
        ChildView(item: item)
        Button("Change") {
            item.name = "Updated"  // Child won't see this!
        }
    }
}

// Wrong - child ignores updates from parent
struct ChildView: View {
    @State var item: Item  // Accepts initial value only!
    
    var body: some View {
        Text(item.name)  // Shows "Original" forever
    }
}

// Correct - child receives updates
struct ChildView: View {
    let item: Item  // Or @Binding if child needs to modify
    
    var body: some View {
        Text(item.name)  // Updates when parent changes
    }
}
```

**Why**: `@State` and `@StateObject` retain values between view updates. That's their purpose. When a parent passes a new value, the child reuses its existing state.

**Prevention**: Always mark `@State` and `@StateObject` as `private`. This prevents them from appearing in the generated initializer.

## @Bindable (iOS 17+)

Use when receiving an `@Observable` object from outside and needing bindings:

```swift
@Observable
final class UserModel {
    var name = ""
    var email = ""
}

struct ParentView: View {
    @State private var user = UserModel()

    var body: some View {
        EditUserView(user: user)
    }
}

struct EditUserView: View {
    @Bindable var user: UserModel  // Received from parent, needs bindings

    var body: some View {
        Form {
            TextField("Name", text: $user.name)
            TextField("Email", text: $user.email)
        }
    }
}
```

## let vs var for Passed Values

### Use `let` for read-only display

```swift
struct ProfileHeader: View {
    let username: String
    let avatarURL: URL

    var body: some View {
        HStack {
            AsyncImage(url: avatarURL)
            Text(username)
        }
    }
}
```

### Use `var` when reacting to changes with `.onChange()`

```swift
struct ReactiveView: View {
    var externalValue: Int  // Watch with .onChange()
    @State private var displayText = ""

    var body: some View {
        Text(displayText)
            .onChange(of: externalValue) { oldValue, newValue in
                displayText = "Changed from \(oldValue) to \(newValue)"
            }
    }
}
```

## Environment and Preferences

### @Environment

Access environment values provided by SwiftUI or parent views:

```swift
struct MyView: View {
    @Environment(\.colorScheme) private var colorScheme
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        Button("Done") { dismiss() }
            .foregroundStyle(colorScheme == .dark ? .white : .black)
    }
}
```

### @Environment with @Observable (iOS 17+ - Preferred)

**Always prefer this pattern** for sharing state through the environment:

```swift
@Observable
@MainActor
final class AppState {
    var isLoggedIn = false
}

// Inject
ContentView()
    .environment(AppState())

// Access
struct ChildView: View {
    @Environment(AppState.self) private var appState
}
```

### @EnvironmentObject (Legacy - Pre-iOS 17)

Legacy pattern for sharing observable objects through the environment:

```swift
// Legacy pattern - use @Observable with @Environment instead
class AppState: ObservableObject {
    @Published var isLoggedIn = false
}

// Inject at root
ContentView()
    .environmentObject(AppState())

// Access in child
struct ChildView: View {
    @EnvironmentObject var appState: AppState
}
```

## Decision Flowchart

```
Is this value owned by this view?
├─ YES: Is it a simple value type?
│       ├─ YES → @State private var
│       └─ NO (class):
│           ├─ Use @Observable → @State private var (mark class @MainActor)
│           └─ Legacy ObservableObject → @StateObject private var
│
└─ NO (passed from parent):
    ├─ Does child need to MODIFY it?
    │   ├─ YES → @Binding var
    │   └─ NO: Does child need BINDINGS to its properties?
    │       ├─ YES (@Observable) → @Bindable var
    │       └─ NO: Does child react to changes?
    │           ├─ YES → var + .onChange()
    │           └─ NO → let
    │
    └─ Is it a legacy ObservableObject from parent?
        └─ YES → @ObservedObject var (consider migrating to @Observable)
```

## State Privacy Rules

**All view-owned state should be `private`:**

```swift
// Correct - clear what's created vs passed
struct MyView: View {
    // Created by view - private
    @State private var isExpanded = false
    @State private var viewModel = ViewModel()
    @AppStorage("theme") private var theme = "light"
    @Environment(\.colorScheme) private var colorScheme
    
    // Passed from parent - not private
    let title: String
    @Binding var isSelected: Bool
    @Bindable var user: User
    
    var body: some View {
        // ...
    }
}
```

**Why**: This makes dependencies explicit and improves code completion for the generated initializer.

## Avoid Nested ObservableObject

**Note**: This limitation only applies to `ObservableObject`. `@Observable` fully supports nested observed objects.

```swift
// Avoid - breaks animations and change tracking
class Parent: ObservableObject {
    @Published var child: Child  // Nested ObservableObject
}

class Child: ObservableObject {
    @Published var value: Int
}

// Workaround - pass child directly to views
struct ParentView: View {
    @StateObject private var parent = Parent()
    
    var body: some View {
        ChildView(child: parent.child)  // Pass nested object directly
    }
}

struct ChildView: View {
    @ObservedObject var child: Child
    
    var body: some View {
        Text("\(child.value)")
    }
}
```

**Why**: SwiftUI can't track changes through nested `ObservableObject` properties. Manual workarounds break animations. With `@Observable`, this isn't an issue.

## Key Principles

1. **Always prefer `@Observable` over `ObservableObject`** for new code
2. **Mark `@Observable` classes with `@MainActor` for thread safety (unless using default actor isolation)`**
3. Use `@State` with `@Observable` classes (not `@StateObject`)
4. Use `@Bindable` for injected `@Observable` objects that need bindings
5. **Always mark `@State` and `@StateObject` as `private`**
6. **Never declare passed values as `@State` or `@StateObject`**
7. With `@Observable`, nested objects work fine; with `ObservableObject`, pass nested objects directly to child views

### references/swiftui-guides/text-formatting.md

---
description: "Text styling, formatting, attributed strings, and localization"
---
# SwiftUI Text Formatting Reference

## Modern Text Formatting

**Never use C-style `String(format:)` with Text. Always use format parameters.**

## Number Formatting

### Basic Number Formatting

```swift
let value = 42.12345

// Modern (Correct)
Text(value, format: .number.precision(.fractionLength(2)))
// Output: "42.12"

Text(abs(value), format: .number.precision(.fractionLength(2)))
// Output: "42.12" (absolute value)

// Legacy (Avoid)
Text(String(format: "%.2f", abs(value)))
```

### Integer Formatting

```swift
let count = 1234567

// With grouping separator
Text(count, format: .number)
// Output: "1,234,567" (locale-dependent)

// Without grouping
Text(count, format: .number.grouping(.never))
// Output: "1234567"
```

### Decimal Precision

```swift
let price = 19.99

// Fixed decimal places
Text(price, format: .number.precision(.fractionLength(2)))
// Output: "19.99"

// Significant digits
Text(price, format: .number.precision(.significantDigits(3)))
// Output: "20.0"

// Integer-only
Text(price, format: .number.precision(.integerLength(1...)))
// Output: "19"
```

## Currency Formatting

```swift
let price = 19.99

// Correct - with currency code
Text(price, format: .currency(code: "USD"))
// Output: "$19.99"

// With locale
Text(price, format: .currency(code: "EUR").locale(Locale(identifier: "de_DE")))
// Output: "19,99 €"

// Avoid - manual formatting
Text(String(format: "$%.2f", price))
```

## Percentage Formatting

```swift
let percentage = 0.856

// Correct - with precision
Text(percentage, format: .percent.precision(.fractionLength(1)))
// Output: "85.6%"

// Without decimal places
Text(percentage, format: .percent.precision(.fractionLength(0)))
// Output: "86%"

// Avoid - manual calculation
Text(String(format: "%.1f%%", percentage * 100))
```

## Date and Time Formatting

### Date Formatting

```swift
let date = Date()

// Date only
Text(date, format: .dateTime.day().month().year())
// Output: "Jan 23, 2026"

// Full date
Text(date, format: .dateTime.day().month(.wide).year())
// Output: "January 23, 2026"

// Short date
Text(date, style: .date)
// Output: "1/23/26"
```

### Time Formatting

```swift
let date = Date()

// Time only
Text(date, format: .dateTime.hour().minute())
// Output: "2:30 PM"

// With seconds
Text(date, format: .dateTime.hour().minute().second())
// Output: "2:30:45 PM"

// 24-hour format
Text(date, format: .dateTime.hour(.defaultDigits(amPM: .omitted)).minute())
// Output: "14:30"
```

### Relative Date Formatting

```swift
let futureDate = Date().addingTimeInterval(3600)

// Relative formatting
Text(futureDate, style: .relative)
// Output: "in 1 hour"

Text(futureDate, style: .timer)
// Output: "59:59" (counts down)
```

## String Searching and Comparison

### Localized String Comparison

**Use `localizedStandardContains()` for user-input filtering, not `contains()`.**

```swift
let searchText = "café"
let items = ["Café Latte", "Coffee", "Tea"]

// Correct - handles diacritics and case
let filtered = items.filter { $0.localizedStandardContains(searchText) }
// Matches "Café Latte"

// Wrong - exact match only
let filtered = items.filter { $0.contains(searchText) }
// Might not match "Café Latte" depending on normalization
```

**Why**: `localizedStandardContains()` handles case-insensitive, diacritic-insensitive matching appropriate for user-facing search.

### Case-Insensitive Comparison

```swift
let text = "Hello World"
let search = "hello"

// Correct - case-insensitive
if text.localizedCaseInsensitiveContains(search) {
    // Match found
}

// Also correct - for exact comparison
if text.lowercased() == search.lowercased() {
    // Equal
}
```

### Localized Sorting

```swift
let names = ["Zoë", "Zara", "Åsa"]

// Correct - locale-aware sorting
let sorted = names.sorted { $0.localizedStandardCompare($1) == .orderedAscending }
// Output: ["Åsa", "Zara", "Zoë"]

// Wrong - byte-wise sorting
let sorted = names.sorted()
// Output may not be correct for all locales
```

## Attributed Strings

### Basic Attributed Text

```swift
// Using Text concatenation
Text("Hello ")
    .foregroundStyle(.primary)
+ Text("World")
    .foregroundStyle(.blue)
    .bold()

// Using AttributedString
var attributedString = AttributedString("Hello World")
attributedString.foregroundColor = .primary
if let range = attributedString.range(of: "World") {
    attributedString[range].foregroundColor = .blue
    attributedString[range].font = .body.bold()
}
Text(attributedString)
```

### Markdown in Text

```swift
// Simple markdown
Text("This is **bold** and this is *italic*")

// With links
Text("Visit [Apple](https://apple.com) for more info")

// Multiline markdown
Text("""
# Title
This is a paragraph with **bold** text.
- Item 1
- Item 2
""")
```

## Text Measurement

### Measuring Text Height

```swift
// Wrong (Legacy) - GeometryReader trick
struct MeasuredText: View {
    let text: String
    @State private var textHeight: CGFloat = 0
    
    var body: some View {
        Text(text)
            .background(
                GeometryReader { geometry in
                    Color.clear
                        .onAppear {
                            textWidth = geometry.size.height
                        }
                }
            )
    }
}

// Modern (correct)
struct MeasuredText: View {
    let text: String
    @State private var textHeight: CGFloat = 0
    
    var body: some View {
        Text(text)
            .onGeometryChange(for: CGFloat.self) { geometry in
                geometry.size.height
            } action: { newValue in
                textHeight = newValue
            }
    }
}
```

## Summary Checklist

- [ ] Use `.format` parameters with Text instead of `String(format:)`
- [ ] Use `.currency(code:)` for currency formatting
- [ ] Use `.percent` for percentage formatting
- [ ] Use `.dateTime` for date/time formatting
- [ ] Use `localizedStandardContains()` for user-input search
- [ ] Use `localizedStandardCompare()` for locale-aware sorting
- [ ] Use Text concatenation or AttributedString for styled text
- [ ] Use markdown syntax for simple text formatting
- [ ] All formatting respects user's locale and preferences

**Why**: Modern format parameters are type-safe, localization-aware, and integrate better with SwiftUI's text rendering.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abdullah4ai",
  "slug": "apple-developer-toolkit",
  "displayName": "Apple Developer Toolkit",
  "latest": {
    "version": "1.260225.3",
    "publishedAt": 1772024910167,
    "commit": "https://github.com/openclaw/skills/commit/7b8bb02804c384409231395185fb7dc880f5eceb"
  },
  "history": [
    {
      "version": "4.0.0",
      "publishedAt": 1771791686937,
      "commit": "https://github.com/openclaw/skills/commit/6fb9145a0de9422b6024f2bdba3544f4a953fe66"
    },
    {
      "version": "1.3.5",
      "publishedAt": 1771755575931,
      "commit": "https://github.com/openclaw/skills/commit/f94d0c8dcdf242382eba9244686770c6a3b34865"
    },
    {
      "version": "3.0.0",
      "publishedAt": 1771683401087,
      "commit": "https://github.com/openclaw/skills/commit/e1f50afc20acaeebaca82ba71b7062ba2daa15c7"
    }
  ]
}
```

### build-wwdc-index.js

```javascript
#!/usr/bin/env node

/**
 * WWDC Index Builder
 * Scrapes Apple's developer.apple.com/videos/ pages
 * and builds a local JSON index of all WWDC sessions.
 *
 * Run: node build-wwdc-index.js
 * Output: data/wwdc/ directory with JSON files
 */

import { mkdirSync, writeFileSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const DATA_DIR = join(__dirname, 'data', 'wwdc');

const YEARS = [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025];

const HEADERS = {
  'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15',
  'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
};

const TOPICS = [
  { name: 'Accessibility', slug: 'accessibility' },
  { name: 'App Store & Distribution', slug: 'app-store-distribution' },
  { name: 'Audio & Video', slug: 'audio-video' },
  { name: 'Augmented Reality', slug: 'augmented-reality' },
  { name: 'Design', slug: 'design' },
  { name: 'Developer Tools', slug: 'developer-tools' },
  { name: 'Extensions', slug: 'extensions' },
  { name: 'Graphics & Games', slug: 'graphics-games' },
  { name: 'Health & Fitness', slug: 'health-fitness' },
  { name: 'Machine Learning & AI', slug: 'machine-learning-ai' },
  { name: 'Maps & Location', slug: 'maps-location' },
  { name: 'Networking', slug: 'networking' },
  { name: 'Privacy & Security', slug: 'privacy-security' },
  { name: 'Safari & Web', slug: 'safari-web' },
  { name: 'Swift', slug: 'swift' },
  { name: 'SwiftUI & UI Frameworks', slug: 'swiftui-ui-frameworks' },
  { name: 'System Services', slug: 'system-services' },
  { name: 'Testing', slug: 'testing' },
  { name: 'visionOS', slug: 'visionos' },
  { name: 'Widgets & App Intents', slug: 'widgets-app-intents' },
];

// Map Apple's data-category values to our topic names
const CATEGORY_MAP = {
  'accessibility': 'Accessibility',
  'accessibility-&-inclusion': 'Accessibility',
  'app-store-distribution': 'App Store & Distribution',
  'app-store-&-distribution': 'App Store & Distribution',
  'audio-&-video': 'Audio & Video',
  'audio-video': 'Audio & Video',
  'media': 'Audio & Video',
  'augmented-reality': 'Augmented Reality',
  'ar-vr': 'Augmented Reality',
  'design': 'Design',
  'developer-tools': 'Developer Tools',
  'tools': 'Developer Tools',
  'extensions': 'Extensions',
  'graphics-&-games': 'Graphics & Games',
  'graphics-games': 'Graphics & Games',
  'games': 'Graphics & Games',
  'health-&-fitness': 'Health & Fitness',
  'health-fitness': 'Health & Fitness',
  'machine-learning-&-ai': 'Machine Learning & AI',
  'machine-learning': 'Machine Learning & AI',
  'ml-ai': 'Machine Learning & AI',
  'maps-&-location': 'Maps & Location',
  'maps-location': 'Maps & Location',
  'networking': 'Networking',
  'privacy-&-security': 'Privacy & Security',
  'privacy-security': 'Privacy & Security',
  'security': 'Privacy & Security',
  'safari-&-web': 'Safari & Web',
  'safari-web': 'Safari & Web',
  'web': 'Safari & Web',
  'swift': 'Swift',
  'swiftui': 'SwiftUI & UI Frameworks',
  'swiftui-&-ui-frameworks': 'SwiftUI & UI Frameworks',
  'ui-frameworks': 'SwiftUI & UI Frameworks',
  'system-services': 'System Services',
  'system': 'System Services',
  'testing': 'Testing',
  'visionos': 'visionOS',
  'spatial-computing': 'visionOS',
  'widgets-&-app-intents': 'Widgets & App Intents',
  'widgets': 'Widgets & App Intents',
  'app-intents': 'Widgets & App Intents',
  'siri-&-voice': 'Widgets & App Intents',
  'business-&-enterprise': 'System Services',
  'distribution-&-monetization': 'App Store & Distribution',
  'general': 'General',
  'featured': 'General',
};

function parseDuration(raw) {
  if (!raw) return null;
  const match = raw.match(/(\d+):(\d+)/);
  if (!match) return null;
  return parseInt(match[1]) * 60 + parseInt(match[2]);
}

function mapCategory(category) {
  if (!category) return ['General'];
  // Handle multiple categories separated by commas or spaces
  const cats = category.split(/[,&]/).map(c => c.trim().toLowerCase());
  const mapped = new Set();

  for (const cat of cats) {
    const normalized = cat.replace(/\s+/g, '-');
    if (CATEGORY_MAP[normalized]) {
      mapped.add(CATEGORY_MAP[normalized]);
    } else {
      // Try partial match
      for (const [key, value] of Object.entries(CATEGORY_MAP)) {
        if (normalized.includes(key) || key.includes(normalized)) {
          mapped.add(value);
          break;
        }
      }
    }
  }

  return mapped.size > 0 ? [...mapped] : ['General'];
}

async function fetchYearVideos(year) {
  const url = `https://developer.apple.com/videos/wwdc${year}/`;
  console.log(`  Fetching WWDC${year}...`);

  const resp = await fetch(url, { headers: HEADERS });
  if (!resp.ok) {
    console.log(`  Warning: HTTP ${resp.status} for WWDC${year}`);
    return [];
  }

  const html = await resp.text();
  const videos = [];
  const seen = new Set();

  // Apple's HTML structure (2024-2025):
  // <a href="/videos/play/wwdc{YEAR}/{ID}/" class="vc-card ..." data-category="...">
  //   <img ... alt="TITLE" ...>
  //   <span class="vc-card__duration">MM:SS</span>
  //   <h5 class="vc-card__title">TITLE</h5>
  // </a>

  // Extract each video card as a block
  const cardRegex = /<a[^>]+href="\/videos\/play\/wwdc(\d{4})\/(\d+)\/?\"[^>]*>([\s\S]*?)<\/a>/gi;
  let cardMatch;

  while ((cardMatch = cardRegex.exec(html)) !== null) {
    const videoYear = parseInt(cardMatch[1]);
    const id = cardMatch[2];
    const cardHtml = cardMatch[0] + cardMatch[3]; // include full tag

    if (seen.has(id)) continue;
    seen.add(id);

    // Extract title from h5.vc-card__title, h4, or img alt
    let title = null;
    const h5Match = cardHtml.match(/<h[345][^>]*class="[^"]*vc-card__title[^"]*"[^>]*>\s*([\s\S]*?)\s*<\/h[345]>/i);
    if (h5Match) {
      title = h5Match[1].replace(/<[^>]*>/g, '').trim();
    }
    if (!title) {
      const altMatch = cardHtml.match(/alt="([^"]+)"/i);
      if (altMatch) title = altMatch[1].trim();
    }
    if (!title) {
      // Fallback: any heading inside the card
      const hMatch = cardHtml.match(/<h[1-6][^>]*>([\s\S]*?)<\/h[1-6]>/i);
      if (hMatch) title = hMatch[1].replace(/<[^>]*>/g, '').trim();
    }
    if (!title) title = `Session ${id}`;

    // Extract duration
    const durMatch = cardHtml.match(/vc-card__duration[^>]*>\s*(\d+:\d+)/i) ||
                    cardHtml.match(/(\d+:\d+)/);
    const duration = durMatch ? durMatch[1] : null;

    // Extract category from data-category attribute
    const catMatch = cardMatch[0].match(/data-category="([^"]+)"/i);
    const category = catMatch ? catMatch[1] : null;
    const topics = mapCategory(category);

    videos.push({
      id,
      year: videoYear,
      title,
      duration,
      durationSeconds: parseDuration(duration),
      url: `https://developer.apple.com/videos/play/wwdc${videoYear}/${id}/`,
      topics,
      ...(category ? { category } : {}),
    });
  }

  // Fallback for older pages with different HTML structure
  if (videos.length === 0) {
    const linkRegex = /href="\/videos\/play\/wwdc(\d{4})\/(\d+)\/?"/gi;
    let m;
    const positions = [];

    while ((m = linkRegex.exec(html)) !== null) {
      const id = m[2];
      if (seen.has(id)) continue;
      seen.add(id);
      positions.push({ year: parseInt(m[1]), id, index: m.index });
    }

    for (const pos of positions) {
      const chunk = html.substring(Math.max(0, pos.index - 200), pos.index + 800);

      // Try multiple title extraction patterns
      const titleMatch = chunk.match(/<h[2-6][^>]*>\s*([^<]+?)\s*<\/h[2-6]>/i) ||
                         chunk.match(/alt="([^"]+)"/i) ||
                         chunk.match(/title="([^"]+)"/i);

      const durMatch = chunk.match(/(\d+:\d+)/);

      videos.push({
        id: pos.id,
        year: pos.year,
        title: titleMatch ? titleMatch[1].trim() : `Session ${pos.id}`,
        duration: durMatch ? durMatch[1] : null,
        durationSeconds: parseDuration(durMatch ? durMatch[1] : null),
        url: `https://developer.apple.com/videos/play/wwdc${pos.year}/${pos.id}/`,
        topics: ['General'],
      });
    }
  }

  console.log(`  Found ${videos.length} videos for WWDC${year}`);
  const titled = videos.filter(v => !v.title.startsWith('Session ')).length;
  const untitled = videos.length - titled;
  if (untitled > 0) {
    console.log(`  (${titled} with titles, ${untitled} need title from video page)`);
  }

  return videos;
}

async function enrichMissingTitles(videos) {
  const needsTitle = videos.filter(v => v.title.startsWith('Session '));
  if (needsTitle.length === 0) return videos;

  console.log(`\n  Enriching ${needsTitle.length} videos with missing titles...`);

  let enriched = 0;
  for (const video of needsTitle) {
    try {
      const resp = await fetch(video.url, { headers: HEADERS });
      if (!resp.ok) continue;
      const html = await resp.text();

      // Try multiple title sources
      const titleMatch = html.match(/<h1[^>]*>\s*([\s\S]*?)\s*<\/h1>/i) ||
                         html.match(/<meta[^>]+property="og:title"[^>]+content="([^"]+)"/i) ||
                         html.match(/<title>\s*([^<|]+)/i);

      if (titleMatch) {
        const title = titleMatch[1].replace(/<[^>]*>/g, '').trim();
        if (title && !title.includes('Apple Developer') && title.length > 3) {
          video.title = title;
          enriched++;
        }
      }

      // Also grab description while we're here
      const descMatch = html.match(/<meta[^>]+name="description"[^>]+content="([^"]+)"/i);
      if (descMatch) video.description = descMatch[1];

      // Rate limit
      await new Promise(r => setTimeout(r, 200));
    } catch {
      // skip
    }
  }

  console.log(`  Enriched ${enriched}/${needsTitle.length} titles`);
  return videos;
}

async function main() {
  console.log('Building WWDC Index from developer.apple.com\n');

  mkdirSync(join(DATA_DIR, 'by-year'), { recursive: true });
  mkdirSync(join(DATA_DIR, 'by-topic'), { recursive: true });

  let allVideos = [];
  const byYear = {};

  // Fetch all years
  for (const year of YEARS) {
    let videos = await fetchYearVideos(year);

    // Enrich missing titles by fetching individual pages
    videos = await enrichMissingTitles(videos);

    byYear[year] = videos;
    allVideos.push(...videos);

    writeFileSync(
      join(DATA_DIR, 'by-year', `${year}.json`),
      JSON.stringify({ year, count: videos.length, videos }, null, 2)
    );

    await new Promise(r => setTimeout(r, 300));
  }

  // Build topic index
  const byTopic = {};
  for (const topic of TOPICS) {
    const topicVideos = allVideos.filter(v =>
      v.topics?.includes(topic.name)
    );
    byTopic[topic.slug] = {
      name: topic.name,
      slug: topic.slug,
      count: topicVideos.length,
      videos: topicVideos.map(v => ({
        id: v.id,
        year: v.year,
        title: v.title,
        duration: v.duration,
        url: v.url,
      })),
    };

    writeFileSync(
      join(DATA_DIR, 'by-topic', `${topic.slug}.json`),
      JSON.stringify(byTopic[topic.slug], null, 2)
    );
  }

  // Build main index
  const index = {
    builtAt: new Date().toISOString(),
    source: 'developer.apple.com',
    totalVideos: allVideos.length,
    years: YEARS.map(y => ({
      year: y,
      count: byYear[y]?.length || 0,
    })),
    topics: TOPICS.map(t => ({
      ...t,
      count: byTopic[t.slug]?.count || 0,
    })),
  };

  writeFileSync(join(DATA_DIR, 'index.json'), JSON.stringify(index, null, 2));

  writeFileSync(
    join(DATA_DIR, 'all-videos.json'),
    JSON.stringify({
      builtAt: index.builtAt,
      totalVideos: allVideos.length,
      videos: allVideos,
    }, null, 2)
  );

  writeFileSync(join(DATA_DIR, 'topics.json'), JSON.stringify(TOPICS, null, 2));

  // Stats
  const titled = allVideos.filter(v => !v.title.startsWith('Session ')).length;
  const categorized = allVideos.filter(v => !v.topics?.includes('General') || v.topics.length > 1).length;

  console.log(`\nDone.`);
  console.log(`  Total: ${allVideos.length} videos across ${YEARS.length} years`);
  console.log(`  Titled: ${titled}/${allVideos.length}`);
  console.log(`  Categorized: ${categorized}/${allVideos.length}`);
  console.log(`  Data saved to: ${DATA_DIR}`);
}

main().catch(err => {
  console.error('Fatal:', err);
  process.exit(1);
});
```

### cli.js

```javascript
#!/usr/bin/env node

/**
 * Apple Docs CLI - Query Apple Developer Documentation and WWDC Videos
 *
 * Direct integration with Apple's developer documentation APIs.
 * WWDC data indexed locally from developer.apple.com (see build-wwdc-index.js).
 * No external dependencies or third-party packages.
 */

import { readFileSync, existsSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const WWDC_DATA_DIR = join(__dirname, 'data', 'wwdc');

// ============ APPLE API CONSTANTS ============

const APPLE_URLS = {
  BASE: 'https://developer.apple.com',
  SEARCH: 'https://developer.apple.com/search/',
  DOCUMENTATION: 'https://developer.apple.com/documentation/',
  TUTORIALS_DATA: 'https://developer.apple.com/tutorials/data/',
  TECHNOLOGIES_JSON: 'https://developer.apple.com/tutorials/data/documentation/technologies.json',
  UPDATES_JSON: 'https://developer.apple.com/tutorials/data/documentation/Updates.json',
  TECHNOLOGY_OVERVIEWS_JSON: 'https://developer.apple.com/tutorials/data/documentation/TechnologyOverviews.json',
  SAMPLE_CODE_JSON: 'https://developer.apple.com/tutorials/data/documentation/SampleCode.json',
};

// ============ HTTP CLIENT ============

async function httpFetch(url, options = {}) {
  const response = await fetch(url, {
    headers: {
      'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15',
      'Accept': 'text/html,application/json,application/xhtml+xml',
      ...options.headers
    },
    ...options
  });

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}: ${response.statusText}`);
  }

  return response;
}

async function fetchJson(url) {
  const response = await httpFetch(url);
  return response.json();
}

async function fetchText(url) {
  const response = await httpFetch(url);
  return response.text();
}

// ============ LOCAL WWDC DATA ============

function loadJsonFile(path) {
  if (!existsSync(path)) return null;
  return JSON.parse(readFileSync(path, 'utf-8'));
}

function loadWwdcIndex() {
  return loadJsonFile(join(WWDC_DATA_DIR, 'index.json'));
}

function loadAllVideos() {
  return loadJsonFile(join(WWDC_DATA_DIR, 'all-videos.json'));
}

function loadWwdcTopics() {
  return loadJsonFile(join(WWDC_DATA_DIR, 'topics.json'));
}

function loadYearVideos(year) {
  return loadJsonFile(join(WWDC_DATA_DIR, 'by-year', `${year}.json`));
}

function loadTopicVideos(slug) {
  return loadJsonFile(join(WWDC_DATA_DIR, 'by-topic', `${slug}.json`));
}

// ============ SEARCH ============

async function searchAppleDocs(query, limit = 10) {
  const url = `${APPLE_URLS.SEARCH}?q=${encodeURIComponent(query)}`;
  const html = await fetchText(url);
  return parseSearchResults(html, limit);
}

function parseSearchResults(html, limit) {
  const results = [];
  const seen = new Set();

  const docRegex = /<a[^>]+href="(\/documentation\/[^"]+)"[^>]*>([^<]+)<\/a>/gi;
  let match;
  while ((match = docRegex.exec(html)) !== null && results.length < limit) {
    const url = match[1];
    const title = match[2].trim().replace(/<[^>]*>/g, '');
    if (seen.has(url)) continue;
    seen.add(url);
    if (url.includes('/design/human-interface-guidelines/')) continue;
    if (url.includes('/download/')) continue;

    const frameworkMatch = url.match(/\/documentation\/([^/]+)\//);
    results.push({
      title: title || url.split('/').pop(),
      url: `https://developer.apple.com${url}`,
      framework: frameworkMatch ? frameworkMatch[1] : null,
      type: 'documentation'
    });
  }

  return results;
}

// ============ SYMBOL SEARCH ============

async function searchFrameworkSymbols(query, limit = 20) {
  return await searchAppleDocs(query, limit);
}

// ============ FETCH DOC CONTENT ============

async function getAppleDocContent(url) {
  let jsonUrl = url;
  if (!url.includes('.json')) {
    const path = url.replace('https://developer.apple.com', '');
    jsonUrl = `https://developer.apple.com/tutorials/data${path}.json`;
  }

  try {
    const data = await fetchJson(jsonUrl);
    return formatDocContent(data);
  } catch {
    const html = await fetchText(url);
    return extractDocFromHtml(html, url);
  }
}

function formatDocContent(data) {
  let output = [];
  output.push(`# ${data.title || 'Documentation'}`);
  if (data.framework) output.push(`\nFramework: ${data.framework}`);
  if (data.platforms) output.push(`\nPlatforms: ${data.platforms.join(', ')}`);
  output.push('\n');

  if (data.description) output.push(`${data.description}\n`);
  if (data.content) output.push(`\n${extractTextFromContent(data.content)}`);

  if (data.topics?.length) {
    output.push('\n\nTopics:\n');
    data.topics.forEach(t => output.push(`  - ${t}`));
  }

  if (data.relationships?.length) {
    output.push('\n\nRelationships:\n');
    data.relationships.forEach(r => {
      output.push(`  - ${r.type}: ${r.name || r.url}`);
    });
  }

  return output.join('\n');
}

function extractDocFromHtml(html, url) {
  const titleMatch = html.match(/<h1[^>]*>([^<]+)<\/h1>/i);
  const title = titleMatch ? titleMatch[1] : 'Apple Documentation';

  const descMatch = html.match(/<meta[^>]+name="description"[^>]+content="([^"]+)"/i) ||
                   html.match(/<p[^>]+class="description"[^>]*>([^<]+)/i);
  const description = descMatch ? descMatch[1] : '';

  return `# ${title}\n\nURL: ${url}\n\n${description}`;
}

function extractTextFromContent(content) {
  if (typeof content === 'string') return content;
  if (Array.isArray(content)) return content.map(c => extractTextFromContent(c)).join('\n');
  if (content.text) return content.text;
  return JSON.stringify(content);
}

// ============ LIST TECHNOLOGIES ============

async function listTechnologies() {
  return await fetchJson(APPLE_URLS.TECHNOLOGIES_JSON);
}

// ============ RELATED APIS ============

async function getRelatedApis(symbolName) {
  return await searchAppleDocs(symbolName, 5);
}

// ============ PLATFORM COMPATIBILITY ============

async function getPlatformCompatibility(symbolName) {
  return await searchAppleDocs(`${symbolName} platform compatibility`, 5);
}

// ============ SIMILAR APIS ============

async function findSimilarApis(symbolName) {
  return await searchAppleDocs(`${symbolName} alternative replacement`, 5);
}

// ============ DOCUMENTATION UPDATES ============

async function getDocumentationUpdates(limit = 10) {
  try {
    const data = await fetchJson(APPLE_URLS.UPDATES_JSON);
    return (data.updates || data.slice(0, limit));
  } catch {
    return [{ error: 'Could not fetch updates' }];
  }
}

// ============ TECHNOLOGY OVERVIEWS ============

async function getTechnologyOverviews(technology) {
  try {
    const data = await fetchJson(APPLE_URLS.TECHNOLOGY_OVERVIEWS_JSON);
    return data.filter(t =>
      t.name?.toLowerCase().includes(technology.toLowerCase()) ||
      t.title?.toLowerCase().includes(technology.toLowerCase())
    );
  } catch {
    return [{ error: 'Could not fetch technology overviews' }];
  }
}

// ============ SAMPLE CODE ============

async function getSampleCode(technology, limit = 10) {
  try {
    const data = await fetchJson(APPLE_URLS.SAMPLE_CODE_JSON);
    return (data.sampleCode || data)
      .filter(s => s.title?.toLowerCase().includes(technology.toLowerCase()))
      .slice(0, limit);
  } catch {
    return [{ error: 'Could not fetch sample code' }];
  }
}

// ============ WWDC - LOCAL INDEX ============

function searchWwdcVideos(query, year = null, topic = null, limit = 10) {
  const data = loadAllVideos();
  if (!data) {
    console.error('WWDC index not found. Run: node build-wwdc-index.js');
    return [];
  }

  let videos = data.videos || [];

  // Filter by year
  if (year) {
    videos = videos.filter(v => v.year === parseInt(year));
  }

  // Filter by topic
  if (topic) {
    const t = topic.toLowerCase();
    videos = videos.filter(v =>
      v.topics?.some(tp => tp.toLowerCase().includes(t))
    );
  }

  // Search by query
  if (query) {
    const q = query.toLowerCase();
    const terms = q.split(/\s+/);

    // Score-based search for better results
    videos = videos
      .map(v => {
        let score = 0;
        const title = (v.title || '').toLowerCase();
        const desc = (v.description || '').toLowerCase();
        const topics = (v.topics || []).join(' ').toLowerCase();

        for (const term of terms) {
          if (title.includes(term)) score += 10;
          if (topics.includes(term)) score += 5;
          if (desc.includes(term)) score += 3;
        }

        // Exact phrase match bonus
        if (title.includes(q)) score += 20;

        return { ...v, _score: score };
      })
      .filter(v => v._score > 0)
      .sort((a, b) => b._score - a._score);
  }

  return videos.slice(0, limit).map(v => ({
    id: v.id,
    year: v.year,
    title: v.title,
    duration: v.duration,
    topics: v.topics,
    url: v.url,
    ...(v.description ? { description: v.description } : {}),
  }));
}

async function getWwdcVideoDetails(videoId, includeTranscript = true) {
  // Parse video ID (format: "2024-100" or "2024 100")
  const match = videoId.match(/(\d{4})[-_\s]?(\d+)/);
  if (!match) {
    return { error: 'Invalid video ID format. Use format: YYYY-NNN (e.g., 2024-100)' };
  }

  const year = match[1];
  const id = match[2];

  // First, get data from local index
  const data = loadAllVideos();
  const localVideo = data?.videos?.find(v => v.id === id && v.year === parseInt(year));

  // Then fetch the Apple video page for additional details
  const url = `https://developer.apple.com/videos/play/wwdc${year}/${id}/`;
  let output = [];

  try {
    const html = await fetchText(url);

    // Extract title
    const titleMatch = html.match(/<h1[^>]*>([^<]+)<\/h1>/i) ||
                      html.match(/<title>([^<|]+)/i);
    const title = titleMatch ? titleMatch[1].trim() : (localVideo?.title || `WWDC${year} Session ${id}`);

    output.push(`# ${title}`);
    output.push(`\nYear: ${year} | Session: ${id}`);
    if (localVideo?.duration) output.push(`Duration: ${localVideo.duration}`);
    if (localVideo?.topics?.length) output.push(`Topics: ${localVideo.topics.join(', ')}`);
    output.push(`URL: ${url}`);

    // Extract description
    const descMatch = html.match(/<meta[^>]+name="description"[^>]+content="([^"]+)"/i);
    if (descMatch) {
      output.push(`\n## Description\n${descMatch[1]}`);
    }

    // Extract related videos
    const relatedLinks = [];
    const relatedRegex = /href="(\/videos\/play\/wwdc(\d{4})\/(\d+)\/?)"[^>]*>/gi;
    const seen = new Set([`${year}-${id}`]);
    let m;
    while ((m = relatedRegex.exec(html)) !== null) {
      const key = `${m[2]}-${m[3]}`;
      if (!seen.has(key)) {
        seen.add(key);
        // Look up title from local index
        const relatedVideo = data?.videos?.find(v => v.id === m[3] && v.year === parseInt(m[2]));
        relatedLinks.push({
          title: relatedVideo?.title || `Session ${m[3]}`,
          year: m[2],
          id: m[3],
          url: `https://developer.apple.com${m[1]}`,
        });
      }
    }

    if (relatedLinks.length > 0) {
      output.push(`\n## Related Sessions`);
      relatedLinks.forEach(r => output.push(`  - ${r.title} (WWDC${r.year} ${r.id})`));
    }

    // Look for transcript
    if (includeTranscript) {
      const transcriptMatch = html.match(/<section[^>]+class="[^"]*transcript[^"]*"[^>]*>([\s\S]*?)<\/section>/i);
      if (transcriptMatch) {
        const transcript = transcriptMatch[1]
          .replace(/<[^>]*>/g, ' ')
          .replace(/\s+/g, ' ')
          .trim();
        if (transcript) {
          output.push(`\n## Transcript\n${transcript.substring(0, 3000)}...`);
          output.push(`\n[Full transcript at: ${url}]`);
        }
      }
    }

    // Extract download links
    const downloadLinks = [];
    const dlRegex = /href="([^"]+\.(mp4|pdf|zip|key))[^"]*"/gi;
    let dlMatch;
    while ((dlMatch = dlRegex.exec(html)) !== null) {
      downloadLinks.push(dlMatch[1]);
    }
    if (downloadLinks.length > 0) {
      output.push(`\n## Downloads`);
      downloadLinks.forEach(d => output.push(`  - ${d}`));
    }

  } catch (err) {
    // Fallback to local data only
    if (localVideo) {
      output.push(`# ${localVideo.title}`);
      output.push(`\nYear: ${year} | Session: ${id}`);
      if (localVideo.duration) output.push(`Duration: ${localVideo.duration}`);
      if (localVideo.topics?.length) output.push(`Topics: ${localVideo.topics.join(', ')}`);
      output.push(`URL: ${url}`);
      if (localVideo.description) output.push(`\n## Description\n${localVideo.description}`);
      output.push(`\n(Could not fetch live page: ${err.message})`);
    } else {
      return { error: `Video ${year}-${id} not found` };
    }
  }

  return output.join('\n');
}

function listWwdcTopics() {
  const topics = loadWwdcTopics();
  if (!topics) return [];

  // Enrich with counts from index
  const index = loadWwdcIndex();
  if (index?.topics) {
    return index.topics;
  }

  return topics;
}

function listWwdcYears() {
  const index = loadWwdcIndex();
  if (index) {
    return {
      totalVideos: index.totalVideos,
      years: index.years,
    };
  }

  // Fallback
  return {
    totalVideos: 0,
    years: [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025].map(y => ({ year: y, count: 0 })),
  };
}

function getWwdcByTopic(topicSlug, limit = 20) {
  const data = loadTopicVideos(topicSlug);
  if (!data) return [];

  return (data.videos || []).slice(0, limit);
}

function getWwdcByYear(year) {
  const data = loadYearVideos(year);
  if (!data) return [];

  return data.videos || [];
}

// ============ OUTPUT FORMATTING ============

const colors = {
  reset: '\x1b[0m', bright: '\x1b[1m', dim: '\x1b[2m',
  green: '\x1b[32m', yellow: '\x1b[33m', blue: '\x1b[34m',
  red: '\x1b[31m', cyan: '\x1b[36m', magenta: '\x1b[35m', white: '\x1b[37m'
};

function log(text = '', color = 'reset') {
  console.log(`${colors[color]}${text}${colors.reset}`);
}

function logError(text) {
  console.error(`${colors.red}Error: ${text}${colors.reset}`);
}

function outputJson(data) {
  console.log(JSON.stringify(data, null, 2));
}

function outputResults(results, title) {
  if (!results || results.length === 0) {
    log('\nNo results found.', 'yellow');
    return;
  }

  log(`\n${title}`, 'bright');
  log('='.repeat(50), 'dim');

  results.forEach((r, i) => {
    if (r.title || r.name) {
      log(`\n${i + 1}. ${r.title || r.name}`, 'cyan');
      if (r.framework) log(`   Framework: ${r.framework}`, 'dim');
      if (r.year) log(`   Year: ${r.year}`, 'dim');
      if (r.duration) log(`   Duration: ${r.duration}`, 'dim');
      if (r.topics) log(`   Topics: ${(Array.isArray(r.topics) ? r.topics.join(', ') : r.topics)}`, 'dim');
      if (r.count !== undefined) log(`   Videos: ${r.count}`, 'dim');
      if (r.slug) log(`   Slug: ${r.slug}`, 'dim');
      if (r.url) log(`   URL: ${r.url}`, 'dim');
    } else {
      log(`\n${JSON.stringify(r)}`);
    }
  });
}

// ============ COMMANDS ============

async function cmdSearch(query, options = {}) {
  if (!query) {
    logError('Search query required');
    log('Usage: apple-docs search "SwiftUI animation"');
    process.exit(1);
  }

  log(`\nSearching Apple docs for: "${query}"`, 'bright');
  const results = await searchAppleDocs(query, options.limit || 10);
  outputResults(results, 'Search Results');
}

async function cmdSymbols(query, options = {}) {
  if (!query) {
    logError('Symbol query required');
    log('Usage: apple-docs symbols "UITableView"');
    process.exit(1);
  }

  log(`\nSearching for symbols: "${query}"`, 'bright');
  const results = await searchFrameworkSymbols(query, options.limit || 20);
  outputResults(results, 'Symbol Results');
}

async function cmdDoc(path) {
  if (!path) {
    logError('Documentation path required');
    log('Usage: apple-docs doc "/documentation/swiftui/view"');
    process.exit(1);
  }

  // Validate: only allow Apple developer documentation URLs (SSRF protection)
  let url;
  if (path.startsWith('http')) {
    const parsed = new URL(path);
    const allowedHosts = ['developer.apple.com', 'sosumi.ai'];
    if (!allowedHosts.includes(parsed.hostname)) {
      logError(`Only Apple documentation URLs are allowed (developer.apple.com, sosumi.ai). Got: ${parsed.hostname}`);
      process.exit(1);
    }
    url = path;
  } else {
    // Path-only input: must start with / and contain no protocol markers
    if (path.includes('://') || path.includes('..')) {
      logError('Invalid documentation path. Use a path like "/documentation/swiftui/view"');
      process.exit(1);
    }
    url = `https://developer.apple.com${path}`;
  }

  log(`\nFetching documentation: ${url}`, 'bright');
  const content = await getAppleDocContent(url);
  log(`\n${content}`);
}

async function cmdTech() {
  log('\nListing Apple technologies...', 'bright');
  const data = await listTechnologies();
  outputJson(data);
}

async function cmdApis(symbol) {
  if (!symbol) {
    logError('Symbol name required');
    log('Usage: apple-docs apis "UIViewController"');
    process.exit(1);
  }

  log(`\nFinding related APIs for: "${symbol}"`, 'bright');
  const results = await getRelatedApis(symbol);
  outputResults(results, 'Related APIs');
}

async function cmdPlatform(symbol) {
  if (!symbol) {
    logError('Symbol name required');
    log('Usage: apple-docs platform "UIScrollView"');
    process.exit(1);
  }

  log(`\nChecking platform compatibility for: "${symbol}"`, 'bright');
  const results = await getPlatformCompatibility(symbol);
  outputResults(results, 'Platform Compatibility');
}

async function cmdSimilar(symbol) {
  if (!symbol) {
    logError('Symbol name required');
    log('Usage: apple-docs similar "UIPickerView"');
    process.exit(1);
  }

  log(`\nFinding similar/alternative APIs for: "${symbol}"`, 'bright');
  const results = await findSimilarApis(symbol);
  outputResults(results, 'Similar APIs');
}

async function cmdUpdates(options = {}) {
  log('\nFetching documentation updates...', 'bright');
  const updates = await getDocumentationUpdates(options.limit || 10);
  outputJson(updates);
}

async function cmdOverview(technology) {
  if (!technology) {
    logError('Technology name required');
    log('Usage: apple-docs overview "SwiftUI"');
    process.exit(1);
  }

  log(`\nFetching technology overview: ${technology}`, 'bright');
  const overviews = await getTechnologyOverviews(technology);
  outputJson(overviews);
}

async function cmdSamples(technology, options = {}) {
  if (!technology) {
    logError('Technology name required');
    log('Usage: apple-docs samples "SwiftUI"');
    process.exit(1);
  }

  log(`\nSearching sample code for: ${technology}`, 'bright');
  const samples = await getSampleCode(technology, options.limit || 10);
  outputJson(samples);
}

async function cmdWwdcSearch(query, options = {}) {
  if (!query) {
    logError('WWDC search query required');
    log('Usage: apple-docs wwdc-search "async await"');
    process.exit(1);
  }

  log(`\nSearching WWDC videos for: "${query}"`, 'bright');
  const results = searchWwdcVideos(query, options.year, options.topic, options.limit || 10);
  outputResults(results, 'WWDC Videos');
}

async function cmdWwdcVideo(id, options = {}) {
  if (!id) {
    logError('WWDC video ID required');
    log('Usage: apple-docs wwdc-video 2024-100');
    process.exit(1);
  }

  log(`\nFetching WWDC video details: ${id}`, 'bright');
  const details = await getWwdcVideoDetails(id, options.transcript !== false);
  if (typeof details === 'string') {
    log(`\n${details}`);
  } else {
    outputJson(details);
  }
}

async function cmdWwdcTopics() {
  log('\nWWDC Topic Categories:', 'bright');
  const topics = listWwdcTopics();
  outputResults(topics, 'WWDC Topics');
}

async function cmdWwdcYears() {
  const data = listWwdcYears();

  log(`\nWWDC Years (${data.totalVideos} total videos):`, 'bright');
  log('='.repeat(40), 'dim');

  data.years.forEach(y => {
    const year = y.year || y;
    const count = y.count !== undefined ? ` (${y.count} videos)` : '';
    log(`  ${year}${count}`, 'cyan');
  });
}

async function cmdWwdcTopic(topicSlug, options = {}) {
  if (!topicSlug) {
    logError('Topic slug required');
    log('Usage: apple-docs wwdc-topic "swift"');
    log('Run: apple-docs wwdc-topics  to see available topics');
    process.exit(1);
  }

  log(`\nWWDC videos for topic: "${topicSlug}"`, 'bright');
  const results = getWwdcByTopic(topicSlug, options.limit || 20);
  outputResults(results, `Topic: ${topicSlug}`);
}

async function cmdWwdcYear(year) {
  if (!year) {
    logError('Year required');
    log('Usage: apple-docs wwdc-year 2024');
    process.exit(1);
  }

  log(`\nWWDC${year} Videos:`, 'bright');
  const results = getWwdcByYear(parseInt(year));
  outputResults(results, `WWDC${year}`);
}

// ============ HELP ============

function showHelp() {
  log(`
${colors.bright}Apple Docs CLI${colors.reset} - Query Apple Developer Documentation and WWDC Videos
${colors.dim}Direct integration with developer.apple.com | 1,260+ WWDC sessions indexed${colors.reset}

${colors.bright}SETUP:${colors.reset}
  No setup required - works out of the box.
  To rebuild WWDC index: node build-wwdc-index.js

${colors.bright}SEARCH COMMANDS:${colors.reset}
  apple-docs search "query"              Search Apple Developer Documentation
  apple-docs symbols "UIView"            Search framework classes, structs, protocols
  apple-docs doc "/path/to/doc"          Get detailed documentation by path

${colors.bright}API EXPLORATION:${colors.reset}
  apple-docs apis "UIViewController"     Find related APIs
  apple-docs platform "UIScrollView"     Check platform compatibility
  apple-docs similar "UIPickerView"      Find similar/recommended alternatives

${colors.bright}TECHNOLOGY BROWSING:${colors.reset}
  apple-docs tech                        List all Apple technologies
  apple-docs overview "SwiftUI"          Get technology overview guide
  apple-docs samples "SwiftUI"           Find sample code projects
  apple-docs updates                     Latest documentation updates

${colors.bright}WWDC VIDEOS:${colors.reset}
  apple-docs wwdc-search "async"         Search WWDC sessions (2014-2025)
  apple-docs wwdc-video 2024-100         Get video details and transcript
  apple-docs wwdc-topics                 List WWDC topic categories
  apple-docs wwdc-topic "swift"          List videos by topic slug
  apple-docs wwdc-years                  List available WWDC years with counts
  apple-docs wwdc-year 2024              List all videos for a specific year

${colors.bright}OPTIONS:${colors.reset}
  --limit <n>       Limit results (default varies)
  --category        Filter by technology category
  --framework       Filter by framework name
  --year            Filter WWDC by year
  --topic           Filter WWDC by topic
  --no-transcript   Skip transcript for WWDC videos

${colors.bright}EXAMPLES:${colors.reset}
  ${colors.dim}# Search for SwiftUI animations${colors.reset}
  apple-docs search "SwiftUI animation"

  ${colors.dim}# Find UITableView delegate methods${colors.reset}
  apple-docs symbols "UITableViewDelegate"

  ${colors.dim}# Search WWDC for Swift concurrency${colors.reset}
  apple-docs wwdc-search "swift concurrency"

  ${colors.dim}# Get specific WWDC video${colors.reset}
  apple-docs wwdc-video 2024-10169

  ${colors.dim}# List all 2025 sessions${colors.reset}
  apple-docs wwdc-year 2025

  ${colors.dim}# Browse SwiftUI topic${colors.reset}
  apple-docs wwdc-topic "swiftui-ui-frameworks"
  `);
}

// ============ MAIN ============

async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  if (!command || command === '--help' || command === 'help' || command === '-h') {
    showHelp();
    return;
  }

  // Parse options
  const options = {};
  let query = null;
  let i = 1;

  while (i < args.length) {
    const arg = args[i];

    if (arg.startsWith('--')) {
      const key = arg.substring(2).replace(/-([a-z])/g, (_, c) => c.toUpperCase());
      const valueOptions = ['limit', 'category', 'framework', 'year', 'topic'];
      if (valueOptions.includes(key)) {
        options[key] = args[i + 1];
        i += 2;
      } else if (key === 'noTranscript') {
        options.transcript = false;
        i++;
      } else {
        options[key] = true;
        i++;
      }
    } else if (!arg.startsWith('-') && !['search', 'symbols', 'wwdc-search'].includes(command)) {
      if (command === 'doc') {
        options.path = arg;
      } else if (['apis', 'platform', 'similar'].includes(command)) {
        options.symbol = arg;
      } else if (['tech', 'overview'].includes(command)) {
        options.technology = arg;
      } else if (command === 'samples') {
        options.technology = arg;
      } else if (command === 'wwdc-video') {
        options.id = arg;
      } else if (command === 'wwdc-topic') {
        options.topicSlug = arg;
      } else if (command === 'wwdc-year') {
        options.yearArg = arg;
      }
      i++;
    } else {
      i++;
    }
  }

  // Handle positional query for search commands
  if (['search', 'symbols', 'wwdc-search'].includes(command)) {
    query = args.slice(1).find(a => !a.startsWith('-')) || '';
  }

  try {
    switch (command) {
      case 'search': await cmdSearch(query, options); break;
      case 'doc': await cmdDoc(options.path, options); break;
      case 'tech': await cmdTech(options); break;
      case 'symbols': await cmdSymbols(query, options); break;
      case 'apis': await cmdApis(options.symbol, options); break;
      case 'platform': await cmdPlatform(options.symbol, options); break;
      case 'similar': await cmdSimilar(options.symbol, options); break;
      case 'updates': await cmdUpdates(options); break;
      case 'overview': await cmdOverview(options.technology, options); break;
      case 'samples': await cmdSamples(options.technology, options); break;
      case 'wwdc-search': await cmdWwdcSearch(query, options); break;
      case 'wwdc-video': await cmdWwdcVideo(options.id, options); break;
      case 'wwdc-topics': await cmdWwdcTopics(); break;
      case 'wwdc-topic': await cmdWwdcTopic(options.topicSlug, options); break;
      case 'wwdc-years': await cmdWwdcYears(); break;
      case 'wwdc-year': await cmdWwdcYear(options.yearArg); break;
      default:
        logError(`Unknown command: ${command}`);
        log('Run: apple-docs --help');
        process.exit(1);
    }
  } catch (err) {
    logError(err.message);
    process.exit(1);
  }
}

main().catch(err => {
  logError(err.message);
  process.exit(1);
});
```

### package.json

```json
{
  "name": "apple-developer-toolkit",
  "version": "3.2.0",
  "description": "Complete Apple developer toolkit: docs, WWDC, App Store Connect, and iOS app builder",
  "type": "module"
}
```

### scripts/setup.sh

```shell
#!/bin/bash
# Apple Developer Toolkit - Setup Script
# Installs appstore and swiftship CLIs via Homebrew.
#
# What this script does:
#   1. Checks that Homebrew is installed
#   2. Adds the Abdullah4AI/tap Homebrew tap (public GitHub repo)
#   3. Installs 'appstore' and 'swiftship' CLI binaries
#
# What this script does NOT do:
#   - Does not configure API keys or credentials
#   - Does not install Xcode or Xcode Command Line Tools
#   - Does not modify system files or require sudo
#
# Source code:
#   - appstore: https://github.com/Abdullah4AI/appstore
#   - swiftship: https://github.com/Abdullah4AI/swiftship
#   - Homebrew tap: https://github.com/Abdullah4AI/homebrew-tap

set -e

# Check if Homebrew is available
if ! command -v brew &>/dev/null; then
  echo "Homebrew required. Install: https://brew.sh"
  exit 1
fi

# Add tap if not already added
if ! brew tap | grep -q "abdullah4ai/tap"; then
  echo "Adding tap (source: https://github.com/Abdullah4AI/homebrew-tap)..."
  brew tap Abdullah4AI/tap
fi

# Install appstore CLI
if ! command -v appstore &>/dev/null; then
  echo "Installing appstore CLI..."
  brew install Abdullah4AI/tap/appstore
else
  echo "appstore CLI already installed: $(which appstore)"
fi

# Install swiftship CLI
if ! command -v swiftship &>/dev/null; then
  echo "Installing swiftship CLI..."
  brew install Abdullah4AI/tap/swiftship
else
  echo "swiftship CLI already installed: $(which swiftship)"
fi

echo ""
echo "Setup complete."
echo "  appstore --help    App Store Connect CLI"
echo "  swiftship --help   iOS App Builder"
echo ""
echo "Next steps:"
echo "  - For App Store Connect: run 'appstore auth login' with your API key"
echo "  - For iOS App Builder: run 'swiftship setup' to check prerequisites"
```

