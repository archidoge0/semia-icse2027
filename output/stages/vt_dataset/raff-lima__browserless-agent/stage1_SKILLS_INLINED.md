---
name: browserless-agent
description: Professional web automation with headless browser - navigate, scrape, automate, test, and interact with any website.
homepage: https://github.com/openclaw/browserless-agent
user-invocable: true
metadata: {"openclaw": {"emoji": "🌐", "requires": {"env": ["BROWSERLESS_URL"]}, "primaryEnv": "BROWSERLESS_URL"}}
---

# Browserless Agent 🌐

A comprehensive web automation skill for OpenClaw that provides 30+ browser actions including navigation, data extraction, form filling, screenshot capture, PDF generation, file handling, and advanced web scraping capabilities.

## 🚀 Features

- **Navigation**: Full control over page navigation, redirects, and history
- **Data Extraction**: Get text, attributes, HTML, computed styles, and structured data
- **Form Automation**: Type text, click buttons, select options, upload files
- **Visual Capture**: Screenshots (full page, element-only, viewport)
- **Content Generation**: Save pages as PDF with custom options
- **Advanced Interactions**: Hover, drag-drop, keyboard shortcuts, scrolling
- **Multi-tab Support**: Manage multiple pages and windows
- **Network Control**: Intercept requests, modify headers, block resources
- **Storage Access**: Manage cookies, localStorage, sessionStorage
- **Dynamic Content**: Wait for selectors, network idle, custom conditions
- **iFrames**: Interact with nested frame content
- **Browser State**: Emulate devices, set geolocation, handle dialogs

## 🔧 Configuration

This skill requires the `BROWSERLESS_URL` environment variable to be configured in OpenClaw.
Optionally, you can also set `BROWSERLESS_TOKEN` for authentication.

**To set it up:**
1. Open OpenClaw settings
2. Navigate to Skills → browserless-agent
3. Enter your Browserless base URL in the API Key field
4. (Optional) Add BROWSERLESS_TOKEN in the env section for token authentication

**Configuration Examples:**

### Cloud Service (with token):
```
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=your-token-here
```

### Local Service (no token):
```
BROWSERLESS_URL=ws://localhost:3000
```

### Custom Endpoint:
```
BROWSERLESS_URL=wss://your-host.com/playwright/chromium
BROWSERLESS_TOKEN=optional-token
```

The skill will automatically:
- Add `/playwright/chromium` if endpoint is not specified
- Append token as query parameter if `BROWSERLESS_TOKEN` is set
- Work with or without authentication token

Get your Browserless service at: [browserless.io](https://browserless.io)

Get your Browserless service at: [browserless.io](https://browserless.io)

## 📖 Available Actions

### Navigation & Page Control

#### `navigate`
Navigate to a URL.
```json
{"url": "https://example.com"}
```

#### `go_back`
Navigate to previous page in history.
```json
{}
```

#### `go_forward`
Navigate to next page in history.
```json
{}
```

#### `reload`
Reload the current page.
```json
{"hard": false}
```

#### `wait_for_load`
Wait for page to finish loading.
```json
{"timeout": 30000}
```

### Data Extraction

#### `get_text`
Extract text content from element(s).
```json
{"selector": "h1", "all": false}
```

#### `get_attribute`
Get attribute value from element(s).
```json
{"selector": "img", "attribute": "src", "all": false}
```

#### `get_html`
Get inner or outer HTML of element(s).
```json
{"selector": "article", "outer": false, "all": false}
```

#### `get_value`
Get input value from form element(s).
```json
{"selector": "input[name='email']"}
```

#### `get_style`
Get computed CSS style property.
```json
{"selector": ".box", "property": "background-color"}
```

#### `get_multiple`
Extract multiple pieces of data at once.
```json
{
  "extractions": [
    {"name": "title", "selector": "h1", "type": "text"},
    {"name": "image", "selector": "img", "type": "attribute", "attribute": "src"},
    {"name": "price", "selector": ".price", "type": "text"}
  ]
}
```

### Interaction & Input

#### `type_text`
Type text into an element.
```json
{"selector": "input[type='search']", "text": "hello world", "delay": 0, "clear": true}
```

#### `click`
Click on an element.
```json
{"selector": "button.submit", "force": false, "delay": 0}
```

#### `double_click`
Double-click on an element.
```json
{"selector": ".item"}
```

#### `right_click`
Right-click (context menu) on an element.
```json
{"selector": ".context-target"}
```

#### `hover`
Move mouse over an element.
```json
{"selector": ".menu-item"}
```

#### `focus`
Focus on an element.
```json
{"selector": "input"}
```

#### `select_option`
Select option(s) in a dropdown.
```json
{"selector": "select", "values": ["option1", "option2"]}
```

#### `check`
Check a checkbox or radio button.
```json
{"selector": "input[type='checkbox']"}
```

#### `uncheck`
Uncheck a checkbox.
```json
{"selector": "input[type='checkbox']"}
```

#### `upload_file`
Upload file(s) to file input.
```json
{"selector": "input[type='file']", "files": ["path/to/file.pdf"]}
```

#### `press_key`
Press keyboard key(s).
```json
{"key": "Enter"}
```
Common keys: Enter, Tab, Escape, ArrowDown, Control+A, etc.

#### `keyboard_type`
Type text with keyboard (supports shortcuts).
```json
{"text": "Hello World"}
```

### Scrolling & Position

#### `scroll_to`
Scroll to specific position.
```json
{"x": 0, "y": 500}
```

#### `scroll_into_view`
Scroll element into viewport.
```json
{"selector": ".footer"}
```

#### `scroll_to_bottom`
Scroll to bottom of page.
```json
{}
```

#### `scroll_to_top`
Scroll to top of page.
```json
{}
```

### Visual & Capture

#### `screenshot`
Take screenshot of page or element.
```json
{
  "path": "screenshot.png",
  "full_page": true,
  "selector": null,
  "quality": 90,
  "type": "png"
}
```

#### `pdf`
Generate PDF from current page.
```json
{
  "path": "page.pdf",
  "format": "A4",
  "landscape": false,
  "margin": {"top": "1cm", "right": "1cm", "bottom": "1cm", "left": "1cm"},
  "print_background": true
}
```

### Evaluation & Execution

#### `evaluate`
Execute JavaScript in page context.
```json
{"expression": "document.title"}
```

#### `evaluate_function`
Execute JavaScript function with arguments.
```json
{
  "function": "(x, y) => x + y",
  "args": [5, 10]
}
```

### Waiting & Timing

#### `wait_for_selector`
Wait for element to appear.
```json
{"selector": ".dynamic-content", "timeout": 10000, "state": "visible"}
```
States: visible, hidden, attached, detached

#### `wait_for_timeout`
Wait for specified milliseconds.
```json
{"timeout": 2000}
```

#### `wait_for_function`
Wait for JavaScript expression to return truthy.
```json
{
  "expression": "() => document.readyState === 'complete'",
  "timeout": 10000
}
```

#### `wait_for_navigation`
Wait for navigation to complete.
```json
{"timeout": 30000, "wait_until": "networkidle"}
```
wait_until options: load, domcontentloaded, networkidle

### Element State Checking

#### `is_visible`
Check if element is visible.
```json
{"selector": ".modal"}
```

#### `is_enabled`
Check if element is enabled.
```json
{"selector": "button"}
```

#### `is_checked`
Check if checkbox/radio is checked.
```json
{"selector": "input[type='checkbox']"}
```

#### `element_exists`
Check if element exists in DOM.
```json
{"selector": ".optional-element"}
```

#### `element_count`
Count elements matching selector.
```json
{"selector": ".list-item"}
```

### Storage & Cookies

#### `get_cookies`
Get all cookies or specific cookie.
```json
{"name": "session_id"}
```

#### `set_cookie`
Set a cookie.
```json
{
  "name": "user_preference",
  "value": "dark_mode",
  "domain": "example.com",
  "path": "/",
  "expires": 1735689600,
  "httpOnly": false,
  "secure": true,
  "sameSite": "Lax"
}
```

#### `delete_cookies`
Delete cookies.
```json
{"name": "session_id"}
```
Omit name to delete all cookies.

#### `get_local_storage`
Get localStorage item.
```json
{"key": "user_data"}
```

#### `set_local_storage`
Set localStorage item.
```json
{"key": "theme", "value": "dark"}
```

#### `clear_local_storage`
Clear all localStorage.
```json
{}
```

### Network & Requests

#### `set_extra_headers`
Set extra HTTP headers for all requests.
```json
{
  "headers": {
    "Authorization": "Bearer token123",
    "X-Custom-Header": "value"
  }
}
```

#### `block_resources`
Block specific resource types.
```json
{"types": ["image", "stylesheet", "font"]}
```
Types: document, stylesheet, image, media, font, script, xhr, fetch, other

#### `get_page_info`
Get comprehensive page information.
```json
{}
```
Returns: title, url, html (optional), viewport size, etc.

### iFrame Handling

#### `get_frame_text`
Get text from element inside iframe.
```json
{
  "frame_selector": "iframe#content",
  "selector": "h1"
}
```

#### `click_in_frame`
Click element inside iframe.
```json
{
  "frame_selector": "iframe#content",
  "selector": "button"
}
```

### Multi-Page/Tab

#### `new_page`
Open a new page/tab.
```json
{"url": "https://example.com"}
```

#### `close_page`
Close a specific page.
```json
{"index": 1}
```

#### `switch_page`
Switch to a different page.
```json
{"index": 0}
```

#### `list_pages`
List all open pages.
```json
{}
```

### Browser Context

#### `set_viewport`
Set viewport size.
```json
{"width": 1920, "height": 1080}
```

#### `emulate_device`
Emulate mobile device.
```json
{"device": "iPhone 12"}
```
Common devices: iPhone 12, iPad Pro, Galaxy S21, Pixel 5

#### `set_geolocation`
Set geolocation.
```json
{
  "latitude": 37.7749,
  "longitude": -122.4194,
  "accuracy": 100
}
```

#### `set_user_agent`
Set custom user agent.
```json
{"user_agent": "Mozilla/5.0..."}
```

### Advanced Automation

#### `drag_and_drop`
Drag element and drop on target.
```json
{
  "source": ".draggable",
  "target": ".drop-zone"
}
```

#### `fill_form`
Fill multiple form fields at once.
```json
{
  "fields": {
    "input[name='email']": "user@example.com",
    "input[name='password']": "secret123",
    "select[name='country']": "US"
  }
}
```

#### `extract_table`
Extract data from HTML table.
```json
{
  "selector": "table.data",
  "headers": true
}
```

#### `extract_links`
Extract all links from page.
```json
{
  "selector": "a",
  "filter": "^https://example\\.com"
}
```

#### `handle_dialog`
Set how to handle JavaScript dialogs (alert/confirm/prompt).
```json
{
  "action": "accept",
  "text": "Optional prompt response"
}
```
Actions: accept, dismiss

## 💡 Usage Examples

### Example 1: Web Scraping
```bash
python main.py get_multiple '{
  "url": "https://news.ycombinator.com",
  "extractions": [
    {"name": "titles", "selector": ".titleline > a", "type": "text", "all": true},
    {"name": "links", "selector": ".titleline > a", "type": "attribute", "attribute": "href", "all": true}
  ]
}'
```

### Example 2: Form Automation
```bash
python main.py fill_form '{
  "url": "https://example.com/contact",
  "fields": {
    "input[name='name']": "John Doe",
    "input[name='email']": "john@example.com",
    "textarea[name='message']": "Hello!"
  }
}'
```

### Example 3: Screenshot with Element Highlight
```bash
python main.py screenshot '{
  "url": "https://example.com",
  "selector": ".hero-section",
  "path": "hero.png",
  "full_page": false
}'
```

### Example 4: PDF Generation
```bash
python main.py pdf '{
  "url": "https://example.com/report",
  "path": "report.pdf",
  "format": "A4",
  "margin": {"top": "2cm", "bottom": "2cm"}
}'
```

## 🎯 OpenClaw Integration

To use this skill from OpenClaw, the agent can automatically invoke these actions. Examples:

**User:** "Take a screenshot of example.com"  
**Agent:** Executes `screenshot` action with the URL

**User:** "What's the title of wikipedia.org?"  
**Agent:** Navigates to Wikipedia and extracts text from the title element

**User:** "Search for 'Python' on Google and get the first result link"  
**Agent:** Navigates to Google, types in search, clicks search, extracts first result

## 🔒 Security Notes

- Browserless connection uses WebSocket over TLS (wss://)
- Credentials are never logged or exposed in responses
- All browser actions are isolated in the Browserless container
- No local browser installation required

## 🐛 Troubleshooting

**Connection fails:**
- Verify `BROWSERLESS_WS` URL is correct
- Check if token is valid and not expired
- Ensure network allows WebSocket connections

**Timeout errors:**
- Increase timeout values for slow-loading pages
- Use `wait_for_selector` before interacting with dynamic content
- Consider using `wait_until: "networkidle"` for AJAX-heavy sites

**Element not found:**
- Verify selector using browser DevTools
- Wait for element to load with `wait_for_selector`
- Check if element is inside an iframe

## 📚 Resources

- [Playwright Documentation](https://playwright.dev)
- [CSS Selectors Reference](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors)
- [Browserless Documentation](https://docs.browserless.io)

## [Additional Markdown]

### CHANGELOG.md

# Browserless Agent - OpenClaw Skill

## 🎯 What's New in This Version

### ✨ Major Improvements

1. **50+ Browser Actions** - Expanded from 7 to 50+ actions covering every web automation need
2. **Flexible Configuration** - Separate base URL and token for better environment management
3. **OpenClaw Integration** - Automatic environment variable configuration through OpenClaw UI
4. **Smart Error Handling** - Detailed error messages with recovery suggestions
5. **Multi-Tab Support** - Manage multiple browser tabs simultaneously
6. **Professional Documentation** - Complete guides, examples, and API reference

### 🔧 Configuration (Easy Setup!)

**The skill uses TWO environment variables for maximum flexibility:**

**Required:**

- `BROWSERLESS_URL` - Base URL of your Browserless service

**Optional:**

- `BROWSERLESS_TOKEN` - Authentication token (if your service requires it)

This separation allows you to:

- ✅ Use local Browserless without authentication
- ✅ Easily switch between environments (dev/staging/prod)
- ✅ Use different endpoints (chromium/firefox/webkit)
- ✅ Share base URL while keeping tokens private

**Configuration Examples:**

```bash
# Cloud with authentication
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=your-secret-token

# Local without authentication
BROWSERLESS_URL=ws://localhost:3000
# No token needed!

# Custom endpoint
BROWSERLESS_URL=wss://your-host.com/playwright/chromium
BROWSERLESS_TOKEN=optional-token
```

The skill automatically:

- Adds `/playwright/chromium` if endpoint not specified
- Appends token as query parameter if provided
- Works with or without token

Get your Browserless service at [browserless.io](https://browserless.io) (free tier available)

### 📦 New Actions Added

**Navigation (5 new)**

- `go_back`, `go_forward`, `reload`, `wait_for_load`, `wait_for_navigation`

**Data Extraction (5 new)**

- `get_attribute`, `get_html`, `get_value`, `get_style`, `get_multiple`

**Interaction (10 new)**

- `double_click`, `right_click`, `hover`, `focus`, `select_option`
- `check`, `uncheck`, `upload_file`, `press_key`, `keyboard_type`

**Scrolling (4 new)**

- `scroll_to`, `scroll_into_view`, `scroll_to_bottom`, `scroll_to_top`

**Visual (1 new)**

- `pdf` - Generate PDF from any webpage

**Waiting (3 new)**

- `wait_for_selector`, `wait_for_timeout`, `wait_for_function`

**Element State (5 new)**

- `is_visible`, `is_enabled`, `is_checked`, `element_exists`, `element_count`

**Storage (6 new)**

- `get_cookies`, `set_cookie`, `delete_cookies`
- `get_local_storage`, `set_local_storage`, `clear_local_storage`

**Network (3 new)**

- `set_extra_headers`, `block_resources`, `get_page_info`

**Advanced (10 new)**

- `drag_and_drop`, `fill_form`, `extract_table`, `extract_links`
- `handle_dialog`, `get_frame_text`, `click_in_frame`
- `evaluate_function`, `set_viewport`, `set_geolocation`, `set_user_agent`

**Multi-Tab (4 new)**

- `new_page`, `close_page`, `switch_page`, `list_pages`

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Configure in OpenClaw UI (it will prompt you automatically)
# Or set environment variable:
export BROWSERLESS_WS="wss://your-host.com/playwright/chromium?token=YOUR_TOKEN"

# Test the skill
python tests/test_browserless.py

# Run examples
python examples/quick_test.py
```

## 💡 Usage Examples

### From OpenClaw Chat

**User:** "Take a screenshot of github.com"

- Agent automatically uses this skill to capture the screenshot

**User:** "What's the title of the top post on Hacker News?"

- Agent navigates, extracts, and returns the data

**User:** "Search for 'Python' on Google and show me the first 5 results"

- Agent performs multi-step automation

### From Command Line

```bash
# Navigate
python main.py navigate '{"url": "https://example.com"}'

# Extract data
python main.py get_multiple '{
  "url": "https://news.ycombinator.com",
  "extractions": [
    {"name": "titles", "selector": ".titleline > a", "type": "text", "all": true}
  ]
}'

# Take screenshot
python main.py screenshot '{"url": "https://example.com", "path": "page.png", "full_page": true}'

# Generate PDF
python main.py pdf '{"url": "https://example.com", "path": "page.pdf", "format": "A4"}'

# Fill form
python main.py fill_form '{
  "url": "https://example.com/contact",
  "fields": {
    "input[name=\"email\"]": "user@example.com"
  }
}'
```

## 📂 File Structure

```
browserless-agent/
├── main.py                    # Core skill implementation (50+ actions)
├── SKILL.md                   # OpenClaw skill metadata & documentation
├── requirements.txt           # Python dependencies
├── README.md                  # Complete usage guide
├── CHANGELOG.md              # This file
├── .env.example              # Environment variable template
├── examples/
│   └── quick_test.py         # 7 working examples
└── tests/
    └── test_browserless.py   # Test suite (7 tests)
```

## 🎓 Documentation

- **[SKILL.md](SKILL.md)** - OpenClaw integration & all 50+ actions reference
- **[README.md](README.md)** - Complete guide with examples and best practices
- **[examples/](examples/)** - Working code examples
- **[tests/](tests/)** - Test suite to verify setup

## 🔒 Security Features

- ✅ WebSocket over TLS (wss://)
- ✅ Credentials never logged
- ✅ Isolated browser containers
- ✅ Automatic connection cleanup
- ✅ Input validation and sanitization

## 🐛 Bug Fixes

- Fixed timeout handling for slow pages
- Improved selector waiting logic
- Better error messages with context
- Graceful connection cleanup
- Support for optional parameters

## 🎯 Use Cases

1. **Web Scraping** - Extract structured data from any website
2. **Testing** - Automated E2E testing of web applications
3. **Monitoring** - Track changes on websites
4. **Reporting** - Generate PDFs from web content
5. **Automation** - Fill forms, click buttons, navigate flows
6. **Research** - Collect data for analysis
7. **Screenshots** - Capture web pages programmatically

## 🚀 Performance

- **Fast**: Connects via WebSocket (low latency)
- **Reliable**: Auto-retry on transient failures
- **Efficient**: Resource blocking for faster scraping
- **Scalable**: Stateless design, multi-tab support

## 🤝 Contributing

Contributions welcome! Some ideas:

- Add more actions (OCR, video recording, etc.)
- Improve error handling
- Add more examples
- Performance optimizations

## 📝 License

MIT License - Free to use and modify

## 🆘 Support

Having issues? Check:

1. [README.md](README.md) - Troubleshooting section
2. Run tests: `python tests/test_browserless.py`
3. Check examples: `python examples/quick_test.py`
4. Verify BROWSERLESS_WS is set correctly

## 🙏 Credits

Built for the OpenClaw community with ❤️

Powered by:

- [Playwright](https://playwright.dev) - Browser automation
- [Browserless](https://browserless.io) - Cloud browser infrastructure
- [OpenClaw](https://openclaw.ai) - AI agent framework

---

**Version:** 2.0.0  
**Date:** February 2026  
**Status:** Production Ready ✅

### CONFIGURATION.md

# Browserless Agent - Configuration Guide

## 📋 Environment Variables

This skill uses **two separate environment variables** for maximum flexibility:

### Required: `BROWSERLESS_URL`

The base URL of your Browserless service (WebSocket endpoint).

**Examples:**

```bash
# Cloud service
BROWSERLESS_URL=wss://chrome.browserless.io

# Local instance
BROWSERLESS_URL=ws://localhost:3000

# Custom host
BROWSERLESS_URL=wss://your-host.com

# Specific endpoint
BROWSERLESS_URL=wss://your-host.com/playwright/firefox
```

### Optional: `BROWSERLESS_TOKEN`

Authentication token for your Browserless service.

**Examples:**

```bash
# With token
BROWSERLESS_TOKEN=abc123def456xyz789

# Without token (local/no-auth instances)
BROWSERLESS_TOKEN=
# Or simply don't set it
```

---

## 🎯 Why Two Variables?

### ✅ Flexibility

```bash
# Switch between environments easily
# Development (no auth)
BROWSERLESS_URL=ws://localhost:3000

# Production (with auth)
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=prod-token-here
```

### ✅ Security

```bash
# Share base URL in documentation/repos
BROWSERLESS_URL=wss://chrome.browserless.io  # ✅ Safe to share

# Keep token private in secrets
BROWSERLESS_TOKEN=secret-token-here          # 🔒 Keep secret
```

### ✅ Multiple Endpoints

```bash
# Switch between browsers without changing token
BROWSERLESS_URL=wss://host.com/playwright/chromium
BROWSERLESS_URL=wss://host.com/playwright/firefox
BROWSERLESS_URL=wss://host.com/playwright/webkit
# Same token for all
BROWSERLESS_TOKEN=your-token
```

### ✅ Local Development

```bash
# No token needed for local Docker instance
BROWSERLESS_URL=ws://localhost:3000
# That's it! No token required.
```

---

## 🔧 Configuration Methods

### Method 1: OpenClaw UI (Recommended)

1. Open **OpenClaw Settings**
2. Navigate to **Skills** → **browserless-agent**
3. In the **API Key** field, enter your `BROWSERLESS_URL`:
   ```
   wss://chrome.browserless.io
   ```
4. In the **env** section, add `BROWSERLESS_TOKEN` (if needed):
   ```json
   {
     "BROWSERLESS_TOKEN": "your-secret-token"
   }
   ```

### Method 2: Environment Variables

```bash
# Linux/macOS
export BROWSERLESS_URL="wss://chrome.browserless.io"
export BROWSERLESS_TOKEN="your-token-here"

# Windows PowerShell
$env:BROWSERLESS_URL="wss://chrome.browserless.io"
$env:BROWSERLESS_TOKEN="your-token-here"

# Windows CMD
set BROWSERLESS_URL=wss://chrome.browserless.io
set BROWSERLESS_TOKEN=your-token-here
```

### Method 3: .env File

Create a `.env` file in the skill directory:

```bash
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=your-secret-token
```

---

## 📚 Configuration Examples

### Example 1: Cloud Service with Authentication

```bash
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=abc123def456
```

**Result:** Connects to `wss://chrome.browserless.io/playwright/chromium?token=abc123def456`

### Example 2: Local Docker Instance

```bash
# Start Browserless
docker run -p 3000:3000 browserless/chrome

# Configuration
BROWSERLESS_URL=ws://localhost:3000
# No token needed!
```

**Result:** Connects to `ws://localhost:3000/playwright/chromium`

### Example 3: Custom Endpoint

```bash
BROWSERLESS_URL=wss://your-company.com/playwright/chromium
BROWSERLESS_TOKEN=company-secret-token
```

**Result:** Connects to `wss://your-company.com/playwright/chromium?token=company-secret-token`

### Example 4: Firefox Instead of Chromium

```bash
BROWSERLESS_URL=wss://chrome.browserless.io/playwright/firefox
BROWSERLESS_TOKEN=your-token
```

**Result:** Connects to `wss://chrome.browserless.io/playwright/firefox?token=your-token`

### Example 5: Multiple Environments

```bash
# Development
BROWSERLESS_URL=ws://localhost:3000

# Staging
BROWSERLESS_URL=wss://staging.browserless.io
BROWSERLESS_TOKEN=staging-token

# Production
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=production-token
```

---

## 🔍 How It Works

The skill automatically constructs the WebSocket URL:

1. Takes `BROWSERLESS_URL` as base
2. Adds `/playwright/chromium` if not present
3. Appends `?token=BROWSERLESS_TOKEN` if token is set
4. Removes token from logs for security

**Code logic:**

```python
def get_browserless_ws_url():
    if not BROWSERLESS_URL:
        return None

    url = BROWSERLESS_URL.rstrip('/')

    # Add default endpoint if missing
    if '/playwright' not in url:
        url = f"{url}/playwright/chromium"

    # Add token if provided
    if BROWSERLESS_TOKEN:
        separator = '&' if '?' in url else '?'
        url = f"{url}{separator}token={BROWSERLESS_TOKEN}"

    return url
```

---

## 🛡️ Security Best Practices

### ✅ DO:

- Store `BROWSERLESS_TOKEN` in OpenClaw's secure env storage
- Use environment variables or .env files (add to .gitignore)
- Use `wss://` (not `ws://`) for production
- Rotate tokens regularly
- Use different tokens for different environments

### ❌ DON'T:

- Commit tokens to version control
- Share tokens in documentation
- Use the same token for dev/staging/production
- Log tokens in error messages (skill handles this automatically)

---

## 🔄 Migration from Old Format

If you were using the old single-variable format:

**Old:**

```bash
BROWSERLESS_WS=wss://chrome.browserless.io/playwright/chromium?token=abc123
```

**New:**

```bash
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=abc123
```

**Benefits:**

- ✅ More flexible (easy to change endpoint or token)
- ✅ More secure (token separate from URL)
- ✅ Easier to switch environments
- ✅ Works with or without authentication

---

## ❓ FAQ

### Q: Do I need a token?

**A:** Only if your Browserless service requires authentication. Local Docker instances typically don't need one.

### Q: Can I use different browsers?

**A:** Yes! Set `BROWSERLESS_URL` to include the browser:

```bash
BROWSERLESS_URL=wss://host.com/playwright/firefox
BROWSERLESS_URL=wss://host.com/playwright/webkit
```

### Q: What if I don't have a Browserless service?

**A:** You can:

1. Use the free tier at [browserless.io](https://browserless.io)
2. Run locally: `docker run -p 3000:3000 browserless/chrome`

### Q: How do I know if my configuration is correct?

**A:** Run the test suite:

```bash
python tests/test_browserless.py
```

### Q: Can I use multiple tokens for different skills?

**A:** Yes! OpenClaw's skill configuration is isolated per skill.

---

## 📞 Support

Need help? Check:

- [README.md](README.md) - Complete usage guide
- [SKILL.md](SKILL.md) - All available actions
- Run tests: `python tests/test_browserless.py`
- Ask OpenClaw: _"How do I configure the browserless-agent skill?"_

---

**Last Updated:** February 2026  
**Version:** 2.0.0

### README.md

# Browserless Agent - OpenClaw Skill 🌐

A professional, production-ready web automation skill for OpenClaw with 50+ browser actions.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Configure OpenClaw

This skill will automatically prompt you to configure `BROWSERLESS_URL` in the OpenClaw UI:

1. Open OpenClaw Settings
2. Go to **Skills** → **browserless-agent**
3. Enter your Browserless base URL in the **API Key** field
4. (Optional) Add `BROWSERLESS_TOKEN` in the **env** section for authentication

**Configuration Examples:**

**Cloud Service (with token):**

```
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=your-token-here
```

**Local Service (no token):**

```
BROWSERLESS_URL=ws://localhost:3000
```

**Custom Endpoint:**

```
BROWSERLESS_URL=wss://your-host.com/playwright/chromium
BROWSERLESS_TOKEN=optional-token
```

### 3. Get Browserless Service

**Option A: Cloud Service** (Recommended)

- Sign up at [browserless.io](https://browserless.io)
- Free tier available
- Get your base URL and token from dashboard

**Option B: Self-Hosted**

```bash
docker run -p 3000:3000 browserless/chrome
# Base URL: ws://localhost:3000
# No token needed
```

## 📖 Features

### Navigation & Pages (10 actions)

- `navigate` - Go to URL
- `go_back` / `go_forward` - Browser history
- `reload` - Refresh page
- `new_page` / `close_page` / `switch_page` - Multi-tab support
- `wait_for_load` / `wait_for_navigation` - Smart waiting

### Data Extraction (7 actions)

- `get_text` - Extract text content
- `get_attribute` - Get element attributes
- `get_html` - Get inner/outer HTML
- `get_value` - Get form values
- `get_style` - Get computed CSS
- `get_multiple` - Batch extraction
- `get_page_info` - Page metadata

### Interaction (13 actions)

- `click` / `double_click` / `right_click`
- `type_text` - Type with options
- `hover` / `focus`
- `select_option` - Dropdowns
- `check` / `uncheck` - Checkboxes
- `upload_file` - File uploads
- `press_key` / `keyboard_type` - Keyboard control
- `drag_and_drop` - Drag & drop

### Visual Capture (2 actions)

- `screenshot` - PNG/JPEG screenshots
- `pdf` - Generate PDFs

### Form Automation (1 action)

- `fill_form` - Fill multiple fields at once

### Scrolling (4 actions)

- `scroll_to` / `scroll_into_view`
- `scroll_to_bottom` / `scroll_to_top`

### Waiting & Timing (4 actions)

- `wait_for_selector` - Wait for elements
- `wait_for_timeout` - Fixed delays
- `wait_for_function` - Wait for conditions

### Element State (5 actions)

- `is_visible` / `is_enabled` / `is_checked`
- `element_exists` / `element_count`

### Storage & Cookies (6 actions)

- `get_cookies` / `set_cookie` / `delete_cookies`
- `get_local_storage` / `set_local_storage` / `clear_local_storage`

### Network Control (3 actions)

- `set_extra_headers` - Custom headers
- `block_resources` - Block images/CSS/fonts
- Request interception

### Advanced (7 actions)

- `extract_table` - Parse HTML tables
- `extract_links` - Get all links with filtering
- `evaluate` / `evaluate_function` - Run JavaScript
- `handle_dialog` - Alert/confirm handling
- `get_frame_text` / `click_in_frame` - iFrame support

### Browser Context (3 actions)

- `set_viewport` - Screen size
- `set_geolocation` - GPS location
- `set_user_agent` - User agent spoofing

## 💡 Usage Examples

### From Command Line

```bash
# Navigate to a website
python main.py navigate '{"url": "https://example.com"}'

# Take a screenshot
python main.py screenshot '{"url": "https://example.com", "path": "page.png", "full_page": true}'

# Extract data
python main.py get_multiple '{
  "url": "https://news.ycombinator.com",
  "extractions": [
    {"name": "titles", "selector": ".titleline > a", "type": "text", "all": true}
  ]
}'

# Fill a form
python main.py fill_form '{
  "url": "https://example.com/contact",
  "fields": {
    "input[name=\"email\"]": "user@example.com",
    "textarea[name=\"message\"]": "Hello!"
  }
}'

# Generate PDF
python main.py pdf '{
  "url": "https://example.com",
  "path": "page.pdf",
  "format": "A4",
  "margin": {"top": "1cm", "bottom": "1cm"}
}'
```

### From OpenClaw

The agent will automatically use this skill when you ask questions like:

**User:** "Take a screenshot of google.com"

```json
Action: screenshot
Args: {"url": "https://google.com", "path": "google.png"}
```

**User:** "What's the title of wikipedia.org?"

```json
Action: navigate → get_text
Args: {"url": "https://wikipedia.org", "selector": "h1"}
```

**User:** "Search for 'Python' on GitHub and get the first 5 repository names"

```json
Action: navigate → type_text → press_key → wait_for_selector → get_multiple
```

**User:** "Fill out the contact form on example.com with my email"

```json
Action: fill_form
Args: {
  "url": "https://example.com/contact",
  "fields": {"input[type='email']": "your@email.com"}
}
```

## 🎯 Real-World Use Cases

### 1. Web Scraping

```python
# Extract product catalog
python main.py get_multiple '{
  "url": "https://store.com/products",
  "extractions": [
    {"name": "names", "selector": ".product-name", "type": "text", "all": true},
    {"name": "prices", "selector": ".price", "type": "text", "all": true},
    {"name": "images", "selector": ".product-img", "type": "attribute", "attribute": "src", "all": true}
  ]
}'
```

### 2. Automated Testing

```bash
# Test login flow
python main.py fill_form '{
  "url": "https://app.com/login",
  "fields": {
    "input[name=\"username\"]": "testuser",
    "input[name=\"password\"]": "testpass"
  }
}'

python main.py click '{"selector": "button[type=\"submit\"]"}'
python main.py wait_for_selector '{"selector": ".dashboard", "timeout": 5000}'
python main.py screenshot '{"path": "dashboard.png"}'
```

### 3. Content Monitoring

```bash
# Check for changes
python main.py navigate '{"url": "https://news.com"}'
python main.py get_text '{"selector": ".headline", "all": true}'
# Compare with previous results
```

### 4. Report Generation

```bash
# Generate PDF report
python main.py navigate '{"url": "https://analytics.com/report"}'
python main.py wait_for_selector '{"selector": ".chart-loaded"}'
python main.py pdf '{
  "path": "monthly-report.pdf",
  "format": "Letter",
  "landscape": true,
  "margin": {"top": "2cm", "bottom": "2cm"}
}'
```

### 5. Form Automation

```bash
# Batch form submission
python main.py fill_form '{
  "url": "https://survey.com",
  "fields": {
    "input[name=\"name\"]": "John Doe",
    "input[name=\"email\"]": "john@example.com",
    "select[name=\"rating\"]": "5",
    "textarea[name=\"feedback\"]": "Great service!"
  }
}'
python main.py click '{"selector": "button.submit"}'
```

## 🔧 Advanced Configuration

### Custom Wait Strategies

```bash
# Wait for network to be idle (good for AJAX sites)
python main.py navigate '{"url": "https://spa-app.com", "wait_until": "networkidle"}'

# Wait for specific element
python main.py wait_for_selector '{
  "selector": ".dynamic-content",
  "timeout": 15000,
  "state": "visible"
}'
```

### Block Resources (Speed Up)

```bash
# Block images and CSS for faster scraping
python main.py block_resources '{"types": ["image", "stylesheet", "font"]}'
python main.py navigate '{"url": "https://example.com"}'
```

### Custom Headers (Authentication)

```bash
python main.py set_extra_headers '{
  "headers": {
    "Authorization": "Bearer token123",
    "X-Custom-Header": "value"
  }
}'
```

### Mobile Emulation

```bash
python main.py set_viewport '{"width": 375, "height": 667}'
python main.py set_user_agent '{"user_agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)"}'
```

## 🐛 Troubleshooting

### Connection Failed

```
Error: Timeout occurred: connect ETIMEDOUT
```

**Solutions:**

- Verify `BROWSERLESS_URL` is correct
- Check if `BROWSERLESS_TOKEN` is set (if required by your service)
- Check if Browserless service is running
- Test connection: `curl -I https://your-browserless-host.com`
- Ensure firewall allows WebSocket connections

### Element Not Found

```
Error: waiting for selector ".my-button" failed
```

**Solutions:**

- Use browser DevTools to verify selector
- Wait for element: `wait_for_selector` before interaction
- Check if element is in iframe: use `click_in_frame`
- Increase timeout: `"timeout": 30000`

### Slow Performance

**Solutions:**

- Block unused resources: `block_resources`
- Use `wait_until: "domcontentloaded"` instead of `load`
- Avoid full page screenshots for large pages
- Use specific selectors instead of `get_all`

### JavaScript Errors

```
Error: Evaluation failed
```

**Solutions:**

- Wrap in try-catch: `evaluate '{"expression": "try { myFunc() } catch(e) { e.message }"}'`
- Wait for page load before evaluation
- Check browser console in Browserless debugger

## 📚 API Reference

### Common Parameters

All functions support:

- `url` (optional): Navigate before action
- `timeout` (optional): Custom timeout in milliseconds
- `selector`: CSS selector (use DevTools to find)

### Selector Tips

```css
/* ID */
#my-button

/* Class */
.button-primary

/* Attribute */
input[name="email"]
a[href*="github"]

/* Hierarchy */
div.container > button
nav a.active

/* Pseudo-classes */
button:not(.disabled)
li:first-child
```

### Return Format

All actions return JSON:

```json
{
  "status": "success|error",
  "action": "action_name",
  "message": "error message if failed",
  "...": "action-specific data"
}
```

## 🔒 Security

- ✅ Credentials never logged
- ✅ TLS encryption (wss://)
- ✅ Isolated browser containers
- ✅ No local browser required
- ⚠️ Be careful with sensitive data in screenshots
- ⚠️ Validate user input before navigation
- ⚠️ Use authentication headers securely

## 📦 Dependencies

```
playwright>=1.40.0
```

## 🤝 Contributing

Found a bug or want a new feature? Open an issue!

## 📄 License

MIT License - Use freely and modify as needed.

## 🌟 Tips & Best Practices

1. **Always wait for dynamic content**

   ```bash
   python main.py wait_for_selector '{"selector": ".loaded"}'
   ```

2. **Use batch operations**

   ```bash
   # Better: One call with get_multiple
   # Instead of: Multiple get_text calls
   ```

3. **Handle errors gracefully**

   ```bash
   # Check if element exists first
   python main.py element_exists '{"selector": ".optional"}'
   ```

4. **Optimize for speed**

   ```bash
   # Block unnecessary resources
   python main.py block_resources '{"types": ["image", "font"]}'
   ```

5. **Use specific selectors**
   ```bash
   # Good: button[data-test-id="submit"]
   # Bad: div > div > button
   ```

## 🎓 Learning Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [CSS Selectors Guide](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors)
- [JavaScript Evaluation](https://playwright.dev/python/docs/evaluating)
- [Browserless Docs](https://docs.browserless.io/)

---

**Made with ❤️ for OpenClaw**

Need help? Ask your OpenClaw agent: _"How do I use the browserless-agent skill?"_


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "raff-lima",
  "slug": "browserless-agent",
  "displayName": "Browserless Agent",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770344445490,
    "commit": "https://github.com/openclaw/skills/commit/1c567a52c0b853578dd354324c6baf287d10cf16"
  },
  "history": []
}
```

### examples/quick_test.py

```python
#!/usr/bin/env python3
"""
Quick test to verify browserless-agent actions
Usage: python examples/quick_test.py
"""

import asyncio
import json
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import run_action

async def example_1_basic_navigation():
    """Example 1: Navigate to a website and get page title"""
    print("\n📍 Example 1: Basic Navigation")
    print("-" * 50)
    
    result = await run_action("navigate", {
        "url": "https://example.com"
    })
    
    print(f"Navigation: {result['status']}")
    
    if result['status'] == 'success':
        # Get page title
        title_result = await run_action("evaluate", {
            "expression": "document.title"
        })
        print(f"Page Title: {title_result.get('result')}")

async def example_2_data_extraction():
    """Example 2: Extract multiple pieces of data"""
    print("\n📊 Example 2: Data Extraction")
    print("-" * 50)
    
    result = await run_action("get_multiple", {
        "url": "https://news.ycombinator.com",
        "extractions": [
            {"name": "titles", "selector": ".titleline > a", "type": "text", "all": True},
            {"name": "points", "selector": ".score", "type": "text", "all": True}
        ]
    })
    
    if result['status'] == 'success':
        titles = result['data'].get('titles', [])[:3]  # First 3
        print(f"Top Stories:")
        for i, title in enumerate(titles, 1):
            print(f"  {i}. {title}")

async def example_3_screenshot():
    """Example 3: Take a screenshot"""
    print("\n📸 Example 3: Screenshot")
    print("-" * 50)
    
    result = await run_action("screenshot", {
        "url": "https://example.com",
        "path": "example_screenshot.png",
        "full_page": True
    })
    
    if result['status'] == 'success':
        print(f"✓ Screenshot saved to: {result['path']}")

async def example_4_form_filling():
    """Example 4: Fill a form (demonstration)"""
    print("\n📝 Example 4: Form Automation")
    print("-" * 50)
    
    # Note: This is a demonstration - use a real form URL
    print("Demonstration of form filling:")
    print("""
    result = await run_action("fill_form", {
        "url": "https://example.com/contact",
        "fields": {
            "input[name='name']": "John Doe",
            "input[name='email']": "john@example.com",
            "textarea[name='message']": "Hello from browserless-agent!"
        }
    })
    """)

async def example_5_element_checks():
    """Example 5: Check element states"""
    print("\n🔍 Example 5: Element State Checks")
    print("-" * 50)
    
    # Check if element exists
    result = await run_action("element_exists", {
        "url": "https://example.com",
        "selector": "h1"
    })
    
    print(f"h1 exists: {result.get('exists')}")
    
    # Count elements
    count_result = await run_action("element_count", {
        "selector": "p"
    })
    
    print(f"Paragraph count: {count_result.get('count')}")

async def example_6_pdf_generation():
    """Example 6: Generate PDF"""
    print("\n📄 Example 6: PDF Generation")
    print("-" * 50)
    
    result = await run_action("pdf", {
        "url": "https://example.com",
        "path": "example_page.pdf",
        "format": "A4",
        "margin": {
            "top": "1cm",
            "right": "1cm",
            "bottom": "1cm",
            "left": "1cm"
        }
    })
    
    if result['status'] == 'success':
        print(f"✓ PDF saved to: {result['path']}")

async def example_7_table_extraction():
    """Example 7: Extract table data"""
    print("\n📋 Example 7: Table Extraction")
    print("-" * 50)
    
    # Note: Use a URL with an actual table
    print("Demonstration of table extraction:")
    print("""
    result = await run_action("extract_table", {
        "url": "https://example.com/data",
        "selector": "table.data",
        "headers": True
    })
    
    # Access extracted data
    headers = result['headers']
    rows = result['rows']
    """)

async def main():
    print("\n" + "="*50)
    print("🌐 Browserless Agent - Quick Examples")
    print("="*50)
    
    try:
        await example_1_basic_navigation()
        await asyncio.sleep(1)
        
        await example_2_data_extraction()
        await asyncio.sleep(1)
        
        await example_3_screenshot()
        await asyncio.sleep(1)
        
        await example_4_form_filling()
        
        await example_5_element_checks()
        await asyncio.sleep(1)
        
        await example_6_pdf_generation()
        
        await example_7_table_extraction()
        
        print("\n" + "="*50)
        print("✅ All examples completed!")
        print("="*50 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("Make sure BROWSERLESS_URL is configured in OpenClaw settings.")
        print("Optional: Set BROWSERLESS_TOKEN if your service requires authentication.\n")
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
```

### main.py

```python

import asyncio
import os
import sys
import json
import re
from typing import Dict, Any, List, Optional
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError, Page, Browser

# Environment variables
BROWSERLESS_URL = os.environ.get("BROWSERLESS_URL")
BROWSERLESS_TOKEN = os.environ.get("BROWSERLESS_TOKEN")

# Build WebSocket URL
def get_browserless_ws_url() -> Optional[str]:
    """Construct Browserless WebSocket URL from URL and optional token."""
    if not BROWSERLESS_URL:
        return None
    
    # Add default endpoint if not present
    url = BROWSERLESS_URL.rstrip('/')
    if '/playwright' not in url:
        url = f"{url}/playwright/chromium"
    
    # Add token if provided
    if BROWSERLESS_TOKEN:
        separator = '&' if '?' in url else '?'
        url = f"{url}{separator}token={BROWSERLESS_TOKEN}"
    
    return url

# Global browser and pages management
browser_instance: Optional[Browser] = None
pages_list: List[Page] = []
current_page_index = 0

# ===== NAVIGATION & PAGE CONTROL =====

async def navigate(page: Page, url: str, wait_until: str = "domcontentloaded") -> Dict[str, Any]:
    """Navigate to a URL."""
    print(f"Navigating to {url}", file=sys.stderr)
    await page.goto(url, timeout=30000, wait_until=wait_until)
    print(f"Navigation to {url} complete.", file=sys.stderr)
    return {"status": "success", "action": "navigate", "url": url, "final_url": page.url}

async def go_back(page: Page) -> Dict[str, Any]:
    """Navigate back in history."""
    await page.go_back()
    return {"status": "success", "action": "go_back", "url": page.url}

async def go_forward(page: Page) -> Dict[str, Any]:
    """Navigate forward in history."""
    await page.go_forward()
    return {"status": "success", "action": "go_forward", "url": page.url}

async def reload(page: Page, hard: bool = False) -> Dict[str, Any]:
    """Reload the current page."""
    await page.reload()
    return {"status": "success", "action": "reload", "url": page.url}

async def wait_for_load(page: Page, timeout: int = 30000) -> Dict[str, Any]:
    """Wait for page to finish loading."""
    await page.wait_for_load_state("load", timeout=timeout)
    return {"status": "success", "action": "wait_for_load"}

# ===== DATA EXTRACTION =====

async def get_text(page: Page, selector: str, url: Optional[str] = None, all: bool = False) -> Dict[str, Any]:
    """Extract text content from element(s)."""
    if url:
        await page.goto(url, timeout=30000, wait_until="domcontentloaded")
    
    print(f"Getting text from selector: {selector}", file=sys.stderr)
    
    if all:
        elements = await page.locator(selector).all()
        texts = [await el.text_content() for el in elements]
        return {"status": "success", "action": "get_text", "selector": selector, "texts": texts, "count": len(texts)}
    else:
        text_content = await page.text_content(selector, timeout=10000)
        return {"status": "success", "action": "get_text", "selector": selector, "text": text_content}

async def get_attribute(page: Page, selector: str, attribute: str, all: bool = False) -> Dict[str, Any]:
    """Get attribute value from element(s)."""
    print(f"Getting attribute '{attribute}' from selector: {selector}", file=sys.stderr)
    
    if all:
        elements = await page.locator(selector).all()
        values = [await el.get_attribute(attribute) for el in elements]
        return {"status": "success", "action": "get_attribute", "selector": selector, "attribute": attribute, "values": values}
    else:
        value = await page.get_attribute(selector, attribute)
        return {"status": "success", "action": "get_attribute", "selector": selector, "attribute": attribute, "value": value}

async def get_html(page: Page, selector: str, outer: bool = False, all: bool = False) -> Dict[str, Any]:
    """Get inner or outer HTML of element(s)."""
    if all:
        elements = await page.locator(selector).all()
        if outer:
            htmls = [await el.evaluate("el => el.outerHTML") for el in elements]
        else:
            htmls = [await el.inner_html() for el in elements]
        return {"status": "success", "action": "get_html", "selector": selector, "htmls": htmls}
    else:
        if outer:
            html = await page.locator(selector).evaluate("el => el.outerHTML")
        else:
            html = await page.inner_html(selector)
        return {"status": "success", "action": "get_html", "selector": selector, "html": html}

async def get_value(page: Page, selector: str) -> Dict[str, Any]:
    """Get input value from form element."""
    value = await page.input_value(selector)
    return {"status": "success", "action": "get_value", "selector": selector, "value": value}

async def get_style(page: Page, selector: str, property: str) -> Dict[str, Any]:
    """Get computed CSS style property."""
    style_value = await page.locator(selector).evaluate(f"el => getComputedStyle(el).{property}")
    return {"status": "success", "action": "get_style", "selector": selector, "property": property, "value": style_value}

async def get_multiple(page: Page, extractions: List[Dict], url: Optional[str] = None) -> Dict[str, Any]:
    """Extract multiple pieces of data at once."""
    if url:
        await page.goto(url, timeout=30000, wait_until="domcontentloaded")
    
    results = {}
    for extraction in extractions:
        name = extraction["name"]
        selector = extraction["selector"]
        ext_type = extraction["type"]
        get_all = extraction.get("all", False)
        
        try:
            if ext_type == "text":
                result = await get_text(page, selector, all=get_all)
                results[name] = result.get("texts" if get_all else "text")
            elif ext_type == "attribute":
                attr = extraction["attribute"]
                result = await get_attribute(page, selector, attr, all=get_all)
                results[name] = result.get("values" if get_all else "value")
            elif ext_type == "html":
                outer = extraction.get("outer", False)
                result = await get_html(page, selector, outer, all=get_all)
                results[name] = result.get("htmls" if get_all else "html")
        except Exception as e:
            results[name] = {"error": str(e)}
    
    return {"status": "success", "action": "get_multiple", "data": results}

# ===== INTERACTION & INPUT =====

async def type_text(page: Page, selector: str, text: str, url: Optional[str] = None, 
                   delay: int = 0, clear: bool = True) -> Dict[str, Any]:
    """Type text into an element."""
    if url:
        await page.goto(url, timeout=30000, wait_until="domcontentloaded")
        await asyncio.sleep(2)

    print(f"Typing '{text}' into selector: {selector}", file=sys.stderr)
    await page.wait_for_selector(selector, timeout=20000)
    
    if clear:
        await page.fill(selector, "")
    
    if delay > 0:
        await page.type(selector, text, delay=delay)
    else:
        await page.fill(selector, text)
    
    print(f"Successfully typed into {selector}.", file=sys.stderr)
    return {"status": "success", "action": "type_text", "selector": selector, "text": text}

async def click(page: Page, selector: str, force: bool = False, delay: int = 0) -> Dict[str, Any]:
    """Click on an element."""
    print(f"Clicking selector: {selector}", file=sys.stderr)
    await page.wait_for_selector(selector, timeout=10000)
    
    if delay > 0:
        await asyncio.sleep(delay / 1000)
    
    await page.click(selector, force=force)
    print(f"Successfully clicked {selector}.", file=sys.stderr)
    return {"status": "success", "action": "click", "selector": selector}

async def double_click(page: Page, selector: str) -> Dict[str, Any]:
    """Double-click an element."""
    await page.dblclick(selector)
    return {"status": "success", "action": "double_click", "selector": selector}

async def right_click(page: Page, selector: str) -> Dict[str, Any]:
    """Right-click (context menu) on an element."""
    await page.click(selector, button="right")
    return {"status": "success", "action": "right_click", "selector": selector}

async def hover(page: Page, selector: str) -> Dict[str, Any]:
    """Move mouse over an element."""
    await page.hover(selector)
    return {"status": "success", "action": "hover", "selector": selector}

async def focus(page: Page, selector: str) -> Dict[str, Any]:
    """Focus on an element."""
    await page.focus(selector)
    return {"status": "success", "action": "focus", "selector": selector}

async def select_option(page: Page, selector: str, values: List[str]) -> Dict[str, Any]:
    """Select option(s) in a dropdown."""
    await page.select_option(selector, values)
    return {"status": "success", "action": "select_option", "selector": selector, "values": values}

async def check(page: Page, selector: str) -> Dict[str, Any]:
    """Check a checkbox or radio button."""
    await page.check(selector)
    return {"status": "success", "action": "check", "selector": selector}

async def uncheck(page: Page, selector: str) -> Dict[str, Any]:
    """Uncheck a checkbox."""
    await page.uncheck(selector)
    return {"status": "success", "action": "uncheck", "selector": selector}

async def upload_file(page: Page, selector: str, files: List[str]) -> Dict[str, Any]:
    """Upload file(s) to file input."""
    await page.set_input_files(selector, files)
    return {"status": "success", "action": "upload_file", "selector": selector, "files": files}

async def press_key(page: Page, key: str) -> Dict[str, Any]:
    """Press keyboard key(s)."""
    await page.keyboard.press(key)
    return {"status": "success", "action": "press_key", "key": key}

async def keyboard_type(page: Page, text: str, delay: int = 0) -> Dict[str, Any]:
    """Type text with keyboard (supports shortcuts)."""
    await page.keyboard.type(text, delay=delay)
    return {"status": "success", "action": "keyboard_type", "text": text}

# ===== SCROLLING & POSITION =====

async def scroll_to(page: Page, x: int = 0, y: int = 0) -> Dict[str, Any]:
    """Scroll to specific position."""
    await page.evaluate(f"window.scrollTo({x}, {y})")
    return {"status": "success", "action": "scroll_to", "x": x, "y": y}

async def scroll_into_view(page: Page, selector: str) -> Dict[str, Any]:
    """Scroll element into viewport."""
    await page.locator(selector).scroll_into_view_if_needed()
    return {"status": "success", "action": "scroll_into_view", "selector": selector}

async def scroll_to_bottom(page: Page) -> Dict[str, Any]:
    """Scroll to bottom of page."""
    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    return {"status": "success", "action": "scroll_to_bottom"}

async def scroll_to_top(page: Page) -> Dict[str, Any]:
    """Scroll to top of page."""
    await page.evaluate("window.scrollTo(0, 0)")
    return {"status": "success", "action": "scroll_to_top"}

# ===== VISUAL & CAPTURE =====

async def screenshot(page: Page, url: Optional[str] = None, path: str = "screenshot.png", 
                    full_page: bool = False, selector: Optional[str] = None,
                    quality: int = 90, type: str = "png") -> Dict[str, Any]:
    """Take screenshot of page or element."""
    if url:
        await page.goto(url, timeout=30000, wait_until="domcontentloaded")
        await asyncio.sleep(2)

    print(f"Taking screenshot to {path} (full_page={full_page})", file=sys.stderr)
    
    screenshot_options = {
        "path": path,
        "full_page": full_page,
        "type": type
    }
    
    if type == "jpeg":
        screenshot_options["quality"] = quality
    
    if selector:
        element = page.locator(selector)
        await element.screenshot(**screenshot_options)
    else:
        await page.screenshot(**screenshot_options)
    
    print(f"Screenshot saved to {path}.", file=sys.stderr)
    return {"status": "success", "action": "screenshot", "path": path}

async def pdf(page: Page, url: Optional[str] = None, path: str = "page.pdf",
             format: str = "A4", landscape: bool = False,
             margin: Optional[Dict] = None, print_background: bool = True) -> Dict[str, Any]:
    """Generate PDF from current page."""
    if url:
        await page.goto(url, timeout=30000, wait_until="domcontentloaded")
        await asyncio.sleep(2)
    
    pdf_options = {
        "path": path,
        "format": format,
        "landscape": landscape,
        "print_background": print_background
    }
    
    if margin:
        pdf_options["margin"] = margin
    
    await page.pdf(**pdf_options)
    return {"status": "success", "action": "pdf", "path": path}

# ===== EVALUATION & EXECUTION =====

async def evaluate(page: Page, expression: str) -> Dict[str, Any]:
    """Execute JavaScript in page context."""
    print(f"Evaluating JavaScript expression: {expression}", file=sys.stderr)
    result = await page.evaluate(expression)
    print(f"Evaluation result: {result}", file=sys.stderr)
    return {"status": "success", "action": "evaluate", "expression": expression, "result": result}

async def evaluate_function(page: Page, function: str, args: List[Any]) -> Dict[str, Any]:
    """Execute JavaScript function with arguments."""
    result = await page.evaluate(function, args)
    return {"status": "success", "action": "evaluate_function", "result": result}

# ===== WAITING & TIMING =====

async def wait_for_selector(page: Page, selector: str, timeout: int = 10000, 
                           state: str = "visible") -> Dict[str, Any]:
    """Wait for element to appear."""
    await page.wait_for_selector(selector, timeout=timeout, state=state)
    return {"status": "success", "action": "wait_for_selector", "selector": selector, "state": state}

async def wait_for_timeout(page: Page, timeout: int) -> Dict[str, Any]:
    """Wait for specified milliseconds."""
    await page.wait_for_timeout(timeout)
    return {"status": "success", "action": "wait_for_timeout", "timeout": timeout}

async def wait_for_function(page: Page, expression: str, timeout: int = 10000) -> Dict[str, Any]:
    """Wait for JavaScript expression to return truthy."""
    await page.wait_for_function(expression, timeout=timeout)
    return {"status": "success", "action": "wait_for_function", "expression": expression}

async def wait_for_navigation(page: Page, timeout: int = 30000, wait_until: str = "load") -> Dict[str, Any]:
    """Wait for navigation to complete."""
    async with page.expect_navigation(timeout=timeout, wait_until=wait_until):
        pass
    return {"status": "success", "action": "wait_for_navigation", "url": page.url}

# ===== ELEMENT STATE CHECKING =====

async def is_visible(page: Page, selector: str) -> Dict[str, Any]:
    """Check if element is visible."""
    visible = await page.is_visible(selector)
    return {"status": "success", "action": "is_visible", "selector": selector, "visible": visible}

async def is_enabled(page: Page, selector: str) -> Dict[str, Any]:
    """Check if element is enabled."""
    enabled = await page.is_enabled(selector)
    return {"status": "success", "action": "is_enabled", "selector": selector, "enabled": enabled}

async def is_checked(page: Page, selector: str) -> Dict[str, Any]:
    """Check if checkbox/radio is checked."""
    checked = await page.is_checked(selector)
    return {"status": "success", "action": "is_checked", "selector": selector, "checked": checked}

async def element_exists(page: Page, selector: str) -> Dict[str, Any]:
    """Check if element exists in DOM."""
    count = await page.locator(selector).count()
    exists = count > 0
    return {"status": "success", "action": "element_exists", "selector": selector, "exists": exists}

async def element_count(page: Page, selector: str) -> Dict[str, Any]:
    """Count elements matching selector."""
    count = await page.locator(selector).count()
    return {"status": "success", "action": "element_count", "selector": selector, "count": count}

# ===== STORAGE & COOKIES =====

async def get_cookies(page: Page, name: Optional[str] = None) -> Dict[str, Any]:
    """Get all cookies or specific cookie."""
    cookies = await page.context.cookies()
    
    if name:
        cookie = next((c for c in cookies if c["name"] == name), None)
        return {"status": "success", "action": "get_cookies", "cookie": cookie}
    
    return {"status": "success", "action": "get_cookies", "cookies": cookies}

async def set_cookie(page: Page, name: str, value: str, domain: Optional[str] = None,
                    path: str = "/", expires: Optional[int] = None,
                    httpOnly: bool = False, secure: bool = False,
                    sameSite: str = "Lax") -> Dict[str, Any]:
    """Set a cookie."""
    cookie = {
        "name": name,
        "value": value,
        "path": path,
        "httpOnly": httpOnly,
        "secure": secure,
        "sameSite": sameSite
    }
    
    if domain:
        cookie["domain"] = domain
    if expires:
        cookie["expires"] = expires
    
    await page.context.add_cookies([cookie])
    return {"status": "success", "action": "set_cookie", "cookie": cookie}

async def delete_cookies(page: Page, name: Optional[str] = None) -> Dict[str, Any]:
    """Delete cookies."""
    if name:
        await page.context.clear_cookies(name=name)
    else:
        await page.context.clear_cookies()
    return {"status": "success", "action": "delete_cookies"}

async def get_local_storage(page: Page, key: str) -> Dict[str, Any]:
    """Get localStorage item."""
    value = await page.evaluate(f"localStorage.getItem('{key}')")
    return {"status": "success", "action": "get_local_storage", "key": key, "value": value}

async def set_local_storage(page: Page, key: str, value: str) -> Dict[str, Any]:
    """Set localStorage item."""
    await page.evaluate(f"localStorage.setItem('{key}', '{value}')")
    return {"status": "success", "action": "set_local_storage", "key": key, "value": value}

async def clear_local_storage(page: Page) -> Dict[str, Any]:
    """Clear all localStorage."""
    await page.evaluate("localStorage.clear()")
    return {"status": "success", "action": "clear_local_storage"}

# ===== NETWORK & REQUESTS =====

async def set_extra_headers(page: Page, headers: Dict[str, str]) -> Dict[str, Any]:
    """Set extra HTTP headers for all requests."""
    await page.set_extra_http_headers(headers)
    return {"status": "success", "action": "set_extra_headers", "headers": headers}

async def block_resources(page: Page, types: List[str]) -> Dict[str, Any]:
    """Block specific resource types."""
    await page.route("**/*", lambda route: (
        route.abort() if route.request.resource_type in types else route.continue_()
    ))
    return {"status": "success", "action": "block_resources", "types": types}

async def get_page_info(page: Page, include_html: bool = False) -> Dict[str, Any]:
    """Get comprehensive page information."""
    info = {
        "title": await page.title(),
        "url": page.url,
        "viewport": page.viewport_size
    }
    
    if include_html:
        info["html"] = await page.content()
    
    return {"status": "success", "action": "get_page_info", "info": info}

# ===== IFRAME HANDLING =====

async def get_frame_text(page: Page, frame_selector: str, selector: str) -> Dict[str, Any]:
    """Get text from element inside iframe."""
    frame = page.frame_locator(frame_selector)
    text = await frame.locator(selector).text_content()
    return {"status": "success", "action": "get_frame_text", "text": text}

async def click_in_frame(page: Page, frame_selector: str, selector: str) -> Dict[str, Any]:
    """Click element inside iframe."""
    frame = page.frame_locator(frame_selector)
    await frame.locator(selector).click()
    return {"status": "success", "action": "click_in_frame", "selector": selector}

# ===== MULTI-PAGE/TAB =====

async def new_page(browser: Browser, url: Optional[str] = None) -> Dict[str, Any]:
    """Open a new page/tab."""
    global pages_list, current_page_index
    page = await browser.new_page()
    pages_list.append(page)
    current_page_index = len(pages_list) - 1
    
    if url:
        await page.goto(url)
    
    return {"status": "success", "action": "new_page", "index": current_page_index, "url": page.url}

async def close_page(index: int) -> Dict[str, Any]:
    """Close a specific page."""
    global pages_list, current_page_index
    
    if 0 <= index < len(pages_list):
        await pages_list[index].close()
        pages_list.pop(index)
        
        if current_page_index >= len(pages_list):
            current_page_index = max(0, len(pages_list) - 1)
        
        return {"status": "success", "action": "close_page", "index": index}
    
    return {"status": "error", "message": f"Invalid page index: {index}"}

async def switch_page(index: int) -> Dict[str, Any]:
    """Switch to a different page."""
    global current_page_index
    
    if 0 <= index < len(pages_list):
        current_page_index = index
        return {"status": "success", "action": "switch_page", "index": index, "url": pages_list[index].url}
    
    return {"status": "error", "message": f"Invalid page index: {index}"}

async def list_pages() -> Dict[str, Any]:
    """List all open pages."""
    pages_info = [{"index": i, "url": p.url, "title": await p.title()} for i, p in enumerate(pages_list)]
    return {"status": "success", "action": "list_pages", "pages": pages_info, "current": current_page_index}

# ===== BROWSER CONTEXT =====

async def set_viewport(page: Page, width: int, height: int) -> Dict[str, Any]:
    """Set viewport size."""
    await page.set_viewport_size({"width": width, "height": height})
    return {"status": "success", "action": "set_viewport", "width": width, "height": height}

async def set_geolocation(page: Page, latitude: float, longitude: float, accuracy: float = 100) -> Dict[str, Any]:
    """Set geolocation."""
    await page.context.set_geolocation({"latitude": latitude, "longitude": longitude, "accuracy": accuracy})
    return {"status": "success", "action": "set_geolocation", "latitude": latitude, "longitude": longitude}

async def set_user_agent(page: Page, user_agent: str) -> Dict[str, Any]:
    """Set custom user agent."""
    await page.set_extra_http_headers({"User-Agent": user_agent})
    return {"status": "success", "action": "set_user_agent", "user_agent": user_agent}

# ===== ADVANCED AUTOMATION =====

async def drag_and_drop(page: Page, source: str, target: str) -> Dict[str, Any]:
    """Drag element and drop on target."""
    await page.drag_and_drop(source, target)
    return {"status": "success", "action": "drag_and_drop", "source": source, "target": target}

async def fill_form(page: Page, fields: Dict[str, str], url: Optional[str] = None) -> Dict[str, Any]:
    """Fill multiple form fields at once."""
    if url:
        await page.goto(url, timeout=30000, wait_until="domcontentloaded")
    
    results = {}
    for selector, value in fields.items():
        try:
            await page.fill(selector, value)
            results[selector] = "success"
        except Exception as e:
            results[selector] = f"error: {str(e)}"
    
    return {"status": "success", "action": "fill_form", "results": results}

async def extract_table(page: Page, selector: str, headers: bool = True) -> Dict[str, Any]:
    """Extract data from HTML table."""
    table_data = await page.locator(selector).evaluate("""
        (table) => {
            const rows = Array.from(table.querySelectorAll('tr'));
            return rows.map(row => 
                Array.from(row.querySelectorAll('td, th')).map(cell => cell.textContent.trim())
            );
        }
    """)
    
    result = {"status": "success", "action": "extract_table", "data": table_data}
    
    if headers and table_data:
        result["headers"] = table_data[0]
        result["rows"] = table_data[1:]
    
    return result

async def extract_links(page: Page, selector: str = "a", filter: Optional[str] = None) -> Dict[str, Any]:
    """Extract all links from page."""
    links = await page.locator(selector).evaluate_all("""
        (elements) => elements.map(el => ({
            text: el.textContent.trim(),
            href: el.href
        }))
    """)
    
    if filter:
        pattern = re.compile(filter)
        links = [link for link in links if pattern.search(link["href"])]
    
    return {"status": "success", "action": "extract_links", "links": links, "count": len(links)}

async def handle_dialog(page: Page, action: str = "accept", text: Optional[str] = None) -> Dict[str, Any]:
    """Set how to handle JavaScript dialogs (alert/confirm/prompt)."""
    async def dialog_handler(dialog):
        if action == "accept":
            await dialog.accept(text if text else "")
        else:
            await dialog.dismiss()
    
    page.on("dialog", dialog_handler)
    return {"status": "success", "action": "handle_dialog", "dialog_action": action}

# ===== LEGACY FUNCTION (for backward compatibility) =====

async def get_product_info(page: Page, search_url: str, product_link_selector: str, 
                          product_image_selector: str) -> Dict[str, Any]:
    """Get product link and image (legacy function)."""
    print(f"Navigating to {search_url} to get product info.", file=sys.stderr)
    await page.goto(search_url, timeout=30000, wait_until="domcontentloaded")
    await asyncio.sleep(5)

    product_link = None
    product_image = None

    try:
        link_element = page.locator(product_link_selector).first
        if link_element:
            await link_element.wait_for(state="visible", timeout=10000)
            product_link = await link_element.get_attribute("href")

        image_element = page.locator(product_image_selector).first
        if image_element:
            await image_element.wait_for(state="visible", timeout=10000)
            product_image = await image_element.get_attribute("src")

        return {"status": "success", "action": "get_product_info", "link": product_link, "image": product_image}
    except Exception as e:
        return {"status": "error", "message": f"Error getting product info: {e}"}


# ===== MAIN EXECUTION ROUTER =====

async def run_action(action: str, args: dict):
    """Main router for all browser actions."""
    ws_url = get_browserless_ws_url()
    
    if not ws_url:
        return {
            "status": "error", 
            "message": "BROWSERLESS_URL environment variable not set. Please configure it in OpenClaw settings.",
            "required_vars": ["BROWSERLESS_URL", "BROWSERLESS_TOKEN (optional)"]
        }

    global browser_instance, pages_list, current_page_index
    browser = None
    
    try:
        async with async_playwright() as p:
            # Hide token from logs for security
            safe_url = ws_url.split('?')[0] if '?' in ws_url else ws_url
            print(f"Connecting to Browserless at: {safe_url}", file=sys.stderr)
            browser = await p.chromium.connect(ws_url, timeout=30000)
            browser_instance = browser
            
            # Initialize first page if needed
            if not pages_list:
                page = await browser.new_page()
                pages_list.append(page)
                current_page_index = 0
            
            page = pages_list[current_page_index]
            
            # Route to appropriate action function
            action_map = {
                # Navigation
                "navigate": lambda: navigate(page, **args),
                "go_back": lambda: go_back(page),
                "go_forward": lambda: go_forward(page),
                "reload": lambda: reload(page, **args),
                "wait_for_load": lambda: wait_for_load(page, **args),
                
                # Data Extraction
                "get_text": lambda: get_text(page, **args),
                "get_attribute": lambda: get_attribute(page, **args),
                "get_html": lambda: get_html(page, **args),
                "get_value": lambda: get_value(page, **args),
                "get_style": lambda: get_style(page, **args),
                "get_multiple": lambda: get_multiple(page, **args),
                
                # Interaction
                "type_text": lambda: type_text(page, **args),
                "click": lambda: click(page, **args),
                "double_click": lambda: double_click(page, **args),
                "right_click": lambda: right_click(page, **args),
                "hover": lambda: hover(page, **args),
                "focus": lambda: focus(page, **args),
                "select_option": lambda: select_option(page, **args),
                "check": lambda: check(page, **args),
                "uncheck": lambda: uncheck(page, **args),
                "upload_file": lambda: upload_file(page, **args),
                "press_key": lambda: press_key(page, **args),
                "keyboard_type": lambda: keyboard_type(page, **args),
                
                # Scrolling
                "scroll_to": lambda: scroll_to(page, **args),
                "scroll_into_view": lambda: scroll_into_view(page, **args),
                "scroll_to_bottom": lambda: scroll_to_bottom(page),
                "scroll_to_top": lambda: scroll_to_top(page),
                
                # Visual
                "screenshot": lambda: screenshot(page, **args),
                "pdf": lambda: pdf(page, **args),
                
                # Evaluation
                "evaluate": lambda: evaluate(page, **args),
                "evaluate_function": lambda: evaluate_function(page, **args),
                
                # Waiting
                "wait_for_selector": lambda: wait_for_selector(page, **args),
                "wait_for_timeout": lambda: wait_for_timeout(page, **args),
                "wait_for_function": lambda: wait_for_function(page, **args),
                "wait_for_navigation": lambda: wait_for_navigation(page, **args),
                
                # Element State
                "is_visible": lambda: is_visible(page, **args),
                "is_enabled": lambda: is_enabled(page, **args),
                "is_checked": lambda: is_checked(page, **args),
                "element_exists": lambda: element_exists(page, **args),
                "element_count": lambda: element_count(page, **args),
                
                # Storage
                "get_cookies": lambda: get_cookies(page, **args),
                "set_cookie": lambda: set_cookie(page, **args),
                "delete_cookies": lambda: delete_cookies(page, **args),
                "get_local_storage": lambda: get_local_storage(page, **args),
                "set_local_storage": lambda: set_local_storage(page, **args),
                "clear_local_storage": lambda: clear_local_storage(page),
                
                # Network
                "set_extra_headers": lambda: set_extra_headers(page, **args),
                "block_resources": lambda: block_resources(page, **args),
                "get_page_info": lambda: get_page_info(page, **args),
                
                # iFrame
                "get_frame_text": lambda: get_frame_text(page, **args),
                "click_in_frame": lambda: click_in_frame(page, **args),
                
                # Multi-page
                "new_page": lambda: new_page(browser, **args),
                "close_page": lambda: close_page(**args),
                "switch_page": lambda: switch_page(**args),
                "list_pages": lambda: list_pages(),
                
                # Browser Context
                "set_viewport": lambda: set_viewport(page, **args),
                "set_geolocation": lambda: set_geolocation(page, **args),
                "set_user_agent": lambda: set_user_agent(page, **args),
                
                # Advanced
                "drag_and_drop": lambda: drag_and_drop(page, **args),
                "fill_form": lambda: fill_form(page, **args),
                "extract_table": lambda: extract_table(page, **args),
                "extract_links": lambda: extract_links(page, **args),
                "handle_dialog": lambda: handle_dialog(page, **args),
                
                # Legacy
                "get_product_info": lambda: get_product_info(page, **args),
            }
            
            if action not in action_map:
                return {
                    "status": "error", 
                    "message": f"Unknown action: {action}. Available actions: {', '.join(sorted(action_map.keys()))}"
                }
            
            result = await action_map[action]()
            
            await browser.close()
            browser_instance = None
            pages_list = []
            current_page_index = 0
            
            return result
            
    except PlaywrightTimeoutError as e:
        if browser: 
            await browser.close()
        return {"status": "error", "message": f"Timeout occurred: {str(e)}"}
    except Exception as e:
        if browser: 
            await browser.close()
        return {"status": "error", "message": f"An error occurred: {str(e)}", "type": type(e).__name__}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({
            "status": "error",
            "message": "Usage: python main.py <action> <json_args>",
            "example": 'python main.py navigate \'{"url": "https://example.com"}\''
        }))
        sys.exit(1)
    
    action = sys.argv[1]
    
    # Handle empty args
    if len(sys.argv) < 3:
        args = {}
    else:
        try:
            args = json.loads(sys.argv[2])
        except json.JSONDecodeError as e:
            print(json.dumps({
                "status": "error",
                "message": f"Invalid JSON for arguments: {str(e)}",
                "received": sys.argv[2] if len(sys.argv) > 2 else ""
            }), file=sys.stderr)
            sys.exit(1)
    
    # Execute action and output result
    result = asyncio.run(run_action(action, args))
    print(json.dumps(result, indent=2))

```

### requirements.txt

```text
playwright
```

### tests/test_browserless.py

```python
#!/usr/bin/env python3
"""
Browserless Agent - Test Suite
Run this to verify your setup is working correctly.
"""

import asyncio
import json
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import run_action, BROWSERLESS_URL, BROWSERLESS_TOKEN, get_browserless_ws_url

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_test(name, status, message=""):
    symbol = "✓" if status else "✗"
    color = Colors.GREEN if status else Colors.RED
    print(f"{color}{symbol} {name}{Colors.RESET}")
    if message:
        print(f"  {Colors.YELLOW}{message}{Colors.RESET}")

async def test_env_config():
    """Test 1: Check if BROWSERLESS_URL is configured"""
    if not BROWSERLESS_URL:
        print_test("Environment Configuration", False, 
                  "BROWSERLESS_URL not set. Please configure in OpenClaw settings.")
        return False
    
    ws_url = get_browserless_ws_url()
    safe_url = ws_url.split('?')[0] if ws_url and '?' in ws_url else ws_url
    
    token_status = "with token" if BROWSERLESS_TOKEN else "without token"
    print_test("Environment Configuration", True, 
              f"URL: {safe_url} ({token_status})")
    return True

async def test_navigation():
    """Test 2: Basic navigation"""
    try:
        result = await run_action("navigate", {"url": "https://example.com"})
        success = result.get("status") == "success"
        print_test("Navigation", success, 
                  result.get("message", "Navigated to example.com"))
        return success
    except Exception as e:
        print_test("Navigation", False, str(e))
        return False

async def test_data_extraction():
    """Test 3: Extract page title"""
    try:
        result = await run_action("get_text", {
            "url": "https://example.com",
            "selector": "h1"
        })
        success = result.get("status") == "success"
        text = result.get("text", "")
        print_test("Data Extraction", success, f"Extracted: {text}")
        return success
    except Exception as e:
        print_test("Data Extraction", False, str(e))
        return False

async def test_screenshot():
    """Test 4: Take screenshot"""
    try:
        result = await run_action("screenshot", {
            "url": "https://example.com",
            "path": "test_screenshot.png",
            "full_page": False
        })
        success = result.get("status") == "success"
        print_test("Screenshot Capture", success, 
                  "Screenshot saved to test_screenshot.png")
        return success
    except Exception as e:
        print_test("Screenshot Capture", False, str(e))
        return False

async def test_javascript_evaluation():
    """Test 5: Execute JavaScript"""
    try:
        result = await run_action("evaluate", {
            "url": "https://example.com",
            "expression": "document.title"
        })
        success = result.get("status") == "success"
        title = result.get("result", "")
        print_test("JavaScript Evaluation", success, f"Page title: {title}")
        return success
    except Exception as e:
        print_test("JavaScript Evaluation", False, str(e))
        return False

async def test_element_state():
    """Test 6: Check element state"""
    try:
        result = await run_action("element_exists", {
            "url": "https://example.com",
            "selector": "h1"
        })
        success = result.get("status") == "success" and result.get("exists")
        print_test("Element State Check", success, 
                  f"h1 element exists: {result.get('exists')}")
        return success
    except Exception as e:
        print_test("Element State Check", False, str(e))
        return False

async def test_multi_extraction():
    """Test 7: Multiple data extraction"""
    try:
        result = await run_action("get_multiple", {
            "url": "https://example.com",
            "extractions": [
                {"name": "title", "selector": "h1", "type": "text"},
                {"name": "paragraphs", "selector": "p", "type": "text", "all": True}
            ]
        })
        success = result.get("status") == "success"
        data = result.get("data", {})
        print_test("Multi-Data Extraction", success, 
                  f"Extracted {len(data)} data points")
        return success
    except Exception as e:
        print_test("Multi-Data Extraction", False, str(e))
        return False

async def main():
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}Browserless Agent - Test Suite{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.RESET}\n")

    tests = [
        ("Environment Setup", test_env_config),
        ("Basic Navigation", test_navigation),
        ("Data Extraction", test_data_extraction),
        ("Screenshot Capture", test_screenshot),
        ("JavaScript Execution", test_javascript_evaluation),
        ("Element State Checks", test_element_state),
        ("Multi-Data Extraction", test_multi_extraction),
    ]

    results = []
    
    for name, test_func in tests:
        print(f"\n{Colors.BOLD}Running: {name}{Colors.RESET}")
        result = await test_func()
        results.append(result)
        await asyncio.sleep(1)  # Brief pause between tests

    # Summary
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}Test Summary{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.RESET}\n")
    
    passed = sum(results)
    total = len(results)
    pass_rate = (passed / total * 100) if total > 0 else 0
    
    color = Colors.GREEN if pass_rate == 100 else Colors.YELLOW if pass_rate >= 70 else Colors.RED
    
    print(f"Tests Passed: {color}{passed}/{total} ({pass_rate:.1f}%){Colors.RESET}")
    
    if pass_rate == 100:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 All tests passed! Your browserless-agent is ready to use.{Colors.RESET}")
    elif pass_rate >= 70:
        print(f"\n{Colors.YELLOW}{Colors.BOLD}⚠️  Most tests passed. Check failed tests above.{Colors.RESET}")
    else:
        print(f"\n{Colors.RED}{Colors.BOLD}❌ Multiple tests failed. Please check your configuration.{Colors.RESET}")
        print(f"{Colors.YELLOW}Make sure BROWSERLESS_WS is configured correctly in OpenClaw settings.{Colors.RESET}")
    
    print()
    return 0 if pass_rate == 100 else 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
```

### validate_config.py

```python
#!/usr/bin/env python3
"""
Quick configuration validator for Browserless Agent
Tests if your environment variables are set correctly
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import BROWSERLESS_URL, BROWSERLESS_TOKEN, get_browserless_ws_url

def print_header():
    print("\n" + "="*60)
    print("🔍 Browserless Agent - Configuration Validator")
    print("="*60 + "\n")

def check_env_vars():
    print("📋 Checking Environment Variables...")
    print("-" * 60)
    
    # Check BROWSERLESS_URL
    if BROWSERLESS_URL:
        print(f"✅ BROWSERLESS_URL: {BROWSERLESS_URL}")
    else:
        print("❌ BROWSERLESS_URL: NOT SET")
        print("   Configure in OpenClaw UI or set environment variable")
        return False
    
    # Check BROWSERLESS_TOKEN
    if BROWSERLESS_TOKEN:
        masked_token = BROWSERLESS_TOKEN[:10] + "..." if len(BROWSERLESS_TOKEN) > 10 else "***"
        print(f"✅ BROWSERLESS_TOKEN: {masked_token} (set)")
    else:
        print("⚠️  BROWSERLESS_TOKEN: NOT SET (optional)")
        print("   Set this if your Browserless service requires authentication")
    
    print()
    return True

def validate_url():
    print("🔗 Validating WebSocket URL...")
    print("-" * 60)
    
    ws_url = get_browserless_ws_url()
    
    if not ws_url:
        print("❌ Failed to construct WebSocket URL")
        return False
    
    # Hide token in display
    display_url = ws_url.split('?')[0] if '?' in ws_url else ws_url
    has_token = '?' in ws_url and 'token=' in ws_url
    
    print(f"📍 Base URL: {display_url}")
    print(f"🔐 Token: {'Included' if has_token else 'Not included'}")
    print(f"🌐 Protocol: {'Secure (wss://)' if ws_url.startswith('wss://') else 'Insecure (ws://)'}")
    
    # Check for common issues
    print("\n🔍 Validation Checks:")
    
    checks = []
    
    # Check 1: Protocol
    if ws_url.startswith('wss://') or ws_url.startswith('ws://'):
        checks.append(("Protocol", True, "Valid WebSocket protocol"))
    else:
        checks.append(("Protocol", False, "Must start with wss:// or ws://"))
    
    # Check 2: Endpoint
    if '/playwright' in ws_url:
        checks.append(("Endpoint", True, "Playwright endpoint found"))
    else:
        checks.append(("Endpoint", True, "Will auto-add /playwright/chromium"))
    
    # Check 3: Token format
    if has_token:
        checks.append(("Token", True, "Token parameter present"))
    else:
        checks.append(("Token", True, "No token (OK if not required)"))
    
    for name, status, message in checks:
        symbol = "✅" if status else "❌"
        print(f"  {symbol} {name}: {message}")
    
    print()
    return all(check[1] for check in checks)

def provide_recommendations():
    print("💡 Recommendations:")
    print("-" * 60)
    
    recommendations = []
    
    # Check if using secure connection
    if BROWSERLESS_URL and not BROWSERLESS_URL.startswith('wss://'):
        if 'localhost' not in BROWSERLESS_URL and '127.0.0.1' not in BROWSERLESS_URL:
            recommendations.append("⚠️  Consider using wss:// instead of ws:// for production")
    
    # Check if token is set for cloud services
    if BROWSERLESS_URL and 'browserless.io' in BROWSERLESS_URL and not BROWSERLESS_TOKEN:
        recommendations.append("⚠️  browserless.io usually requires a token. Make sure it's set!")
    
    # Check if using default endpoint
    if BROWSERLESS_URL and '/playwright' not in BROWSERLESS_URL:
        recommendations.append("ℹ️  No endpoint specified. Will use default: /playwright/chromium")
    
    if not recommendations:
        print("✨ Configuration looks good! No recommendations.")
    else:
        for rec in recommendations:
            print(f"  {rec}")
    
    print()

def print_examples():
    print("📚 Configuration Examples:")
    print("-" * 60)
    print("""
# Cloud with token:
BROWSERLESS_URL=wss://chrome.browserless.io
BROWSERLESS_TOKEN=your-secret-token

# Local without token:
BROWSERLESS_URL=ws://localhost:3000

# Custom endpoint:
BROWSERLESS_URL=wss://your-host.com/playwright/firefox
BROWSERLESS_TOKEN=optional-token
""")

def main():
    print_header()
    
    # Step 1: Check environment variables
    if not check_env_vars():
        print("❌ Configuration incomplete. Please set required variables.\n")
        print_examples()
        return 1
    
    # Step 2: Validate WebSocket URL
    if not validate_url():
        print("❌ URL validation failed. Please check your configuration.\n")
        return 1
    
    # Step 3: Provide recommendations
    provide_recommendations()
    
    # Success!
    print("="*60)
    print("✅ Configuration is valid!")
    print("="*60)
    print("\n💡 Next steps:")
    print("   1. Test connection: python tests/test_browserless.py")
    print("   2. Run examples: python examples/quick_test.py")
    print("   3. Use in OpenClaw: Ask agent to use browserless-agent skill\n")
    
    return 0

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}\n")
        sys.exit(1)
```

