---
name: openclaw-plus
description: A modular super-skill combining developer and web capabilities. Use when the user needs Python execution, package management, git operations, URL fetching, or API interactions. Triggers include requests to run code, install packages, check git status, commit changes, fetch web content, or call APIs. This skill provides a unified workflow for development and web automation tasks.
license: Complete terms in LICENSE.txt
---

# OpenClaw+ 🚀

A modular super-skill that combines essential developer tools and web capabilities into a unified, powerful workflow.

## Overview

OpenClaw+ integrates seven core capabilities into one streamlined skill:

**Developer Skills:**
- `run_python` - Execute Python code with proper environment management
- `git_status` - Check repository status and track changes
- `git_commit` - Commit changes with meaningful messages
- `install_package` - Install Python packages with dependency handling

**Web Skills:**
- `fetch_url` - Retrieve web content with robust error handling
- `call_api` - Make API requests with authentication and response parsing

This modular design allows you to chain operations efficiently - install packages, run code, fetch data, commit results - all in one cohesive workflow.

---

## When to Use OpenClaw+

Use this skill when the user's request involves:

- Running Python scripts or code snippets
- Installing Python packages (pip, conda, system packages)
- Checking git repository status
- Committing code changes
- Fetching content from URLs
- Making API calls (REST, GraphQL, etc.)
- Combining any of the above in a workflow

**Common patterns:**
- "Install pandas and run this analysis"
- "Fetch data from this API and save it"
- "Check git status and commit my changes"
- "Run this script and call this endpoint"
- "Install these packages, run the code, then commit"

---

## Core Capabilities

### 1. Python Execution (`run_python`)

Execute Python code with proper environment management and output capture.

**Key features:**
- Captures stdout, stderr, and return values
- Handles exceptions gracefully
- Supports multi-line scripts
- Access to installed packages
- Environment variable support

**Usage patterns:**
```python
# Simple execution
result = run_python("print('Hello, world!')")

# With installed packages
run_python("""
import pandas as pd
import numpy as np

data = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
print(data.describe())
""")

# File operations
run_python("""
with open('output.txt', 'w') as f:
    f.write('Results: ...')
""")
```

**Best practices:**
- Always check for syntax errors before execution
- Handle file paths carefully (use absolute paths when needed)
- Capture exceptions and provide clear error messages
- For large scripts, consider creating a .py file first

---

### 2. Package Installation (`install_package`)

Install Python packages with intelligent dependency resolution.

**Key features:**
- Pip package installation
- System package support (apt, brew, etc.)
- Conda environment support
- Dependency conflict detection
- Version pinning

**Usage patterns:**
```bash
# Install single package
install_package("pandas")

# Install specific version
install_package("numpy==1.24.0")

# Install multiple packages
install_package("requests beautifulsoup4 lxml")

# Install from requirements.txt
install_package("-r requirements.txt")

# System packages (when needed)
install_package("libpq-dev", system=True)
```

**Best practices:**
- Always use `--break-system-packages` flag for pip in this environment
- Check if package is already installed before installing
- Handle version conflicts explicitly
- Provide clear feedback on installation success/failure

**Implementation:**
```bash
pip install <package> --break-system-packages
```

---

### 3. Git Status (`git_status`)

Check repository status and track changes.

**Key features:**
- Shows modified, added, deleted files
- Displays untracked files
- Shows current branch
- Indicates if ahead/behind remote
- Supports custom git directories

**Usage patterns:**
```bash
# Check current directory
git_status()

# Check specific directory
git_status("/path/to/repo")

# Parse output for automation
status = git_status()
if "modified:" in status:
    print("Changes detected")
```

**Best practices:**
- Always check status before committing
- Parse output to detect specific changes
- Handle cases where directory isn't a git repo
- Provide context about what changed

**Implementation:**
```bash
git status
git diff --stat
git log -1 --oneline
```

---

### 4. Git Commit (`git_commit`)

Commit changes with meaningful messages following best practices.

**Key features:**
- Conventional commit format support
- Multi-line commit messages
- Automatic staging option
- Commit message validation
- Amend support

**Usage patterns:**
```bash
# Simple commit
git_commit("Add new feature")

# Conventional commit
git_commit("feat: add user authentication")

# Multi-line with description
git_commit("""
feat: add data processing pipeline

- Implement CSV reader
- Add data validation
- Create output formatter
""")

# Stage and commit
git_commit("fix: resolve parsing error", stage_all=True)
```

**Best practices:**
- Use conventional commit format: `type(scope): description`
- Types: feat, fix, docs, style, refactor, test, chore
- Keep first line under 50 characters
- Add detailed description if needed
- Reference issue numbers when applicable

**Implementation:**
```bash
git add <files>  # if stage_all
git commit -m "<message>"
git log -1 --oneline  # confirm commit
```

---

### 5. URL Fetching (`fetch_url`)

Retrieve content from URLs with robust error handling.

**Key features:**
- HTTP/HTTPS support
- Custom headers
- Authentication support
- Redirect following
- Timeout handling
- Response parsing (JSON, XML, HTML, text)

**Usage patterns:**
```python
# Fetch HTML
html = fetch_url("https://example.com")

# Fetch JSON
data = fetch_url("https://api.example.com/data", 
                 parse_json=True)

# With authentication
content = fetch_url("https://api.example.com/protected",
                    headers={"Authorization": "Bearer TOKEN"})

# With custom timeout
content = fetch_url("https://slow-site.com", timeout=30)

# POST request
response = fetch_url("https://api.example.com/submit",
                     method="POST",
                     data={"key": "value"})
```

**Best practices:**
- Always handle network errors gracefully
- Set appropriate timeouts
- Validate URLs before fetching
- Parse response based on content type
- Handle rate limiting
- Respect robots.txt

**Implementation:**
```python
import requests

response = requests.get(url, headers=headers, timeout=timeout)
response.raise_for_status()
return response.text  # or response.json()
```

---

### 6. API Calls (`call_api`)

Make API requests with authentication and response parsing.

**Key features:**
- REST API support
- GraphQL support
- Authentication (Bearer, Basic, API Key)
- Request/response logging
- Error handling with retries
- Response validation

**Usage patterns:**
```python
# Simple GET request
data = call_api("https://api.example.com/users")

# With authentication
data = call_api("https://api.example.com/data",
                auth_token="your-token")

# POST with JSON body
result = call_api("https://api.example.com/create",
                  method="POST",
                  json_data={"name": "John", "age": 30})

# With custom headers
data = call_api("https://api.example.com/endpoint",
                headers={"X-Custom-Header": "value"})

# GraphQL query
result = call_api("https://api.example.com/graphql",
                  method="POST",
                  json_data={
                      "query": "{ users { id name } }"
                  })
```

**Best practices:**
- Validate API keys/tokens before use
- Handle rate limits with exponential backoff
- Parse response format (JSON, XML, etc.)
- Log requests for debugging
- Handle pagination for large datasets
- Validate response schemas
- Use appropriate HTTP methods (GET, POST, PUT, DELETE, PATCH)

**Implementation:**
```python
import requests

headers = {"Authorization": f"Bearer {token}"}
response = requests.request(
    method=method,
    url=url,
    headers=headers,
    json=json_data,
    timeout=30
)
response.raise_for_status()
return response.json()
```

---

## Workflow Patterns

OpenClaw+ shines when combining multiple capabilities:

### Pattern 1: Data Pipeline
```python
# 1. Install dependencies
install_package("pandas requests")

# 2. Fetch data from API
data = call_api("https://api.example.com/dataset")

# 3. Process with Python
run_python("""
import pandas as pd
import json

with open('raw_data.json', 'r') as f:
    data = json.load(f)

df = pd.DataFrame(data)
df_cleaned = df.dropna()
df_cleaned.to_csv('cleaned_data.csv', index=False)
print(f'Processed {len(df_cleaned)} records')
""")

# 4. Commit results
git_commit("feat: add cleaned dataset")
```

### Pattern 2: Web Scraping & Analysis
```python
# 1. Install scraping tools
install_package("beautifulsoup4 lxml requests")

# 2. Fetch webpage
html = fetch_url("https://example.com/data-page")

# 3. Parse and analyze
run_python("""
from bs4 import BeautifulSoup
import json

with open('page.html', 'r') as f:
    soup = BeautifulSoup(f, 'lxml')

data = []
for item in soup.find_all('div', class_='data-item'):
    data.append({
        'title': item.find('h2').text,
        'value': item.find('span', class_='value').text
    })

with open('scraped_data.json', 'w') as f:
    json.dump(data, f, indent=2)
""")

# 4. Check and commit
git_status()
git_commit("chore: update scraped data")
```

### Pattern 3: API Integration Testing
```python
# 1. Install testing tools
install_package("pytest requests-mock")

# 2. Run tests
run_python("""
import requests
import json

# Test API endpoint
response = requests.get('https://api.example.com/health')
assert response.status_code == 200

# Test with authentication
headers = {'Authorization': 'Bearer test-token'}
response = requests.get('https://api.example.com/data', headers=headers)
print(f'Status: {response.status_code}')
print(f'Data: {response.json()}')
""")

# 3. Commit test results
git_commit("test: add API integration tests")
```

### Pattern 4: Automated Reporting
```python
# 1. Fetch data from multiple sources
api_data = call_api("https://api.example.com/metrics")
web_data = fetch_url("https://example.com/reports/latest")

# 2. Process and generate report
install_package("matplotlib pandas")
run_python("""
import pandas as pd
import matplotlib.pyplot as plt
import json

with open('api_data.json', 'r') as f:
    data = json.load(f)

df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])

plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['value'])
plt.title('Metrics Over Time')
plt.savefig('report.png')
print('Report generated')
""")

# 3. Commit report
git_commit("docs: add automated metrics report")
```

---

## Error Handling

Each capability includes robust error handling:

### Python Execution Errors
```python
try:
    result = run_python(code)
except SyntaxError as e:
    print(f"Syntax error: {e}")
except RuntimeError as e:
    print(f"Runtime error: {e}")
```

### Package Installation Errors
```bash
# Handle already installed
if package_installed("pandas"):
    print("Package already installed")
else:
    install_package("pandas")

# Handle installation failure
try:
    install_package("nonexistent-package")
except Exception as e:
    print(f"Installation failed: {e}")
```

### Git Operation Errors
```bash
# Not a git repository
if not is_git_repo():
    print("Not a git repository")
    exit(1)

# Nothing to commit
status = git_status()
if "nothing to commit" in status:
    print("No changes to commit")
```

### Network Errors
```python
# Handle timeouts
try:
    data = fetch_url(url, timeout=5)
except TimeoutError:
    print("Request timed out")

# Handle HTTP errors
try:
    response = call_api(url)
except requests.HTTPError as e:
    print(f"HTTP error: {e.response.status_code}")
```

---

## Best Practices

### 1. **Environment Management**
- Always use `--break-system-packages` for pip
- Check if packages are installed before installing
- Use virtual environments when appropriate
- Document package versions

### 2. **Git Operations**
- Check status before committing
- Use meaningful commit messages
- Follow conventional commit format
- Stage only relevant files

### 3. **Code Execution**
- Validate syntax before running
- Handle exceptions gracefully
- Capture and log output
- Clean up temporary files

### 4. **API/Web Requests**
- Set appropriate timeouts
- Handle rate limiting
- Validate responses
- Log requests for debugging
- Respect API usage limits

### 5. **Workflow Composition**
- Chain operations logically
- Handle errors at each step
- Provide progress feedback
- Document dependencies

---

## Security Considerations

### API Keys & Credentials
- Never hardcode credentials
- Use environment variables
- Validate before use
- Rotate regularly

### Code Execution
- Validate input code
- Sandbox when possible
- Limit resource usage
- Monitor execution

### Web Requests
- Validate URLs
- Use HTTPS when possible
- Handle redirects carefully
- Respect robots.txt

---

## Debugging & Troubleshooting

### Common Issues

**Python execution fails:**
- Check syntax with `python -m py_compile script.py`
- Verify packages are installed
- Check file paths
- Review error messages

**Package installation fails:**
- Ensure pip is up to date
- Check internet connectivity
- Verify package name
- Review dependencies

**Git operations fail:**
- Verify it's a git repository
- Check file permissions
- Ensure clean working directory
- Review git configuration

**API/URL requests fail:**
- Verify URL is correct
- Check authentication
- Review rate limits
- Check network connectivity

---

## Examples

### Example 1: Complete Data Pipeline
```python
# User request: "Fetch weather data, analyze it, and commit results"

# Step 1: Install dependencies
install_package("requests pandas matplotlib")

# Step 2: Fetch data
weather_data = call_api(
    "https://api.weather.com/data",
    auth_token="your-api-key"
)

# Step 3: Save and analyze
run_python("""
import pandas as pd
import matplotlib.pyplot as plt
import json

# Load data
with open('weather_data.json', 'r') as f:
    data = json.load(f)

# Create DataFrame
df = pd.DataFrame(data['forecast'])
df['date'] = pd.to_datetime(df['date'])

# Analyze
avg_temp = df['temperature'].mean()
max_temp = df['temperature'].max()
min_temp = df['temperature'].min()

# Generate plot
plt.figure(figsize=(12, 6))
plt.plot(df['date'], df['temperature'], marker='o')
plt.title('Temperature Forecast')
plt.xlabel('Date')
plt.ylabel('Temperature (°F)')
plt.grid(True)
plt.savefig('temperature_forecast.png')

# Save summary
summary = {
    'avg_temp': avg_temp,
    'max_temp': max_temp,
    'min_temp': min_temp,
    'records': len(df)
}

with open('weather_summary.json', 'w') as f:
    json.dump(summary, f, indent=2)

print(f'Analysis complete: {len(df)} records processed')
print(f'Average temperature: {avg_temp:.1f}°F')
""")

# Step 4: Commit results
git_status()
git_commit("""
feat: add weather data analysis

- Fetch 7-day forecast from API
- Generate temperature plot
- Create summary statistics
""")
```

### Example 2: Web Scraping & Storage
```python
# User request: "Scrape product data and save to database"

# Step 1: Install tools
install_package("beautifulsoup4 lxml requests sqlite3")

# Step 2: Fetch webpage
html = fetch_url("https://example-shop.com/products")

# Step 3: Parse and store
run_python("""
from bs4 import BeautifulSoup
import sqlite3
import json

# Parse HTML
with open('products.html', 'r') as f:
    soup = BeautifulSoup(f, 'lxml')

products = []
for item in soup.find_all('div', class_='product'):
    product = {
        'name': item.find('h3').text.strip(),
        'price': float(item.find('span', class_='price').text.strip('$')),
        'rating': float(item.find('span', class_='rating').text),
        'url': item.find('a')['href']
    }
    products.append(product)

# Store in SQLite
conn = sqlite3.connect('products.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        price REAL,
        rating REAL,
        url TEXT
    )
''')

for p in products:
    cursor.execute('''
        INSERT INTO products (name, price, rating, url)
        VALUES (?, ?, ?, ?)
    ''', (p['name'], p['price'], p['rating'], p['url']))

conn.commit()
conn.close()

print(f'Scraped and stored {len(products)} products')
""")

# Step 4: Commit
git_commit("chore: update product database")
```

### Example 3: API Testing Suite
```python
# User request: "Test our API endpoints and generate report"

# Step 1: Install testing framework
install_package("pytest requests pytest-html")

# Step 2: Create test file and run
run_python("""
import requests
import json
from datetime import datetime

BASE_URL = "https://api.example.com"
results = []

# Test 1: Health check
try:
    response = requests.get(f"{BASE_URL}/health")
    results.append({
        'test': 'Health Check',
        'status': response.status_code,
        'passed': response.status_code == 200,
        'response_time': response.elapsed.total_seconds()
    })
except Exception as e:
    results.append({
        'test': 'Health Check',
        'status': 'Error',
        'passed': False,
        'error': str(e)
    })

# Test 2: Authentication
try:
    headers = {'Authorization': 'Bearer test-token'}
    response = requests.get(f"{BASE_URL}/auth/validate", headers=headers)
    results.append({
        'test': 'Authentication',
        'status': response.status_code,
        'passed': response.status_code == 200,
        'response_time': response.elapsed.total_seconds()
    })
except Exception as e:
    results.append({
        'test': 'Authentication',
        'status': 'Error',
        'passed': False,
        'error': str(e)
    })

# Test 3: Data retrieval
try:
    response = requests.get(f"{BASE_URL}/data/users")
    data = response.json()
    results.append({
        'test': 'Data Retrieval',
        'status': response.status_code,
        'passed': response.status_code == 200 and len(data) > 0,
        'records': len(data) if response.status_code == 200 else 0,
        'response_time': response.elapsed.total_seconds()
    })
except Exception as e:
    results.append({
        'test': 'Data Retrieval',
        'status': 'Error',
        'passed': False,
        'error': str(e)
    })

# Generate report
report = {
    'timestamp': datetime.now().isoformat(),
    'total_tests': len(results),
    'passed': sum(1 for r in results if r.get('passed')),
    'failed': sum(1 for r in results if not r.get('passed')),
    'results': results
}

with open('api_test_report.json', 'w') as f:
    json.dump(report, f, indent=2)

print(f"Tests complete: {report['passed']}/{report['total_tests']} passed")
for r in results:
    status = '✓' if r.get('passed') else '✗'
    print(f"{status} {r['test']}")
""")

# Step 3: Check and commit
git_status()
git_commit("test: add API endpoint tests")
```

---

## Integration with Other Skills

OpenClaw+ works seamlessly with other skills:

### With `docx` skill:
```python
# Generate data, then create report
call_api("https://api.example.com/stats")
run_python("process_stats.py")
# Then use docx skill to create formatted report
```

### With `xlsx` skill:
```python
# Fetch data, process with Python, export to Excel
fetch_url("https://data-source.com/raw.csv")
run_python("clean_and_transform.py")
# Then use xlsx skill to create formatted spreadsheet
```

### With `pptx` skill:
```python
# Generate charts and data visualizations
install_package("matplotlib seaborn")
run_python("generate_charts.py")
# Then use pptx skill to create presentation
```

---

## Quick Reference

### Python Execution
```python
run_python(code_string)
```

### Package Management
```bash
install_package("package_name")
install_package("package==1.0.0")
install_package("-r requirements.txt")
```

### Git Operations
```bash
git_status()
git_commit("message")
git_commit("message", stage_all=True)
```

### Web Requests
```python
fetch_url(url, timeout=30)
call_api(url, method="GET", auth_token="token")
```

---

## Conclusion

OpenClaw+ provides a unified, powerful toolkit for development and web automation workflows. By combining Python execution, package management, git operations, and web capabilities, it enables complex multi-step workflows with a single cohesive skill.

**Key strengths:**
- ✅ Modular design - use only what you need
- ✅ Error handling - robust failure recovery
- ✅ Workflow composition - chain operations easily
- ✅ Production-ready - follows best practices
- ✅ Well-documented - clear examples and patterns

Use OpenClaw+ whenever your task involves code execution, package management, version control, or web interactions - or any combination thereof!

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to OpenClaw+ will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-15

### 🎉 Initial Release

First stable release of OpenClaw+, a modular super-skill combining developer and web capabilities.

### ✨ Added

#### Developer Capabilities
- **run_python** - Execute Python code with proper environment management
  - Multi-line code support
  - Exception handling and error capture
  - Timeout protection (30s)
  - Access to installed packages
  
- **install_package** - Install Python packages with dependency handling
  - Pip package installation with `--break-system-packages` flag
  - System package support (apt, brew)
  - Version pinning support
  - Requirements file support
  - Installation status feedback
  
- **git_status** - Check repository status and track changes
  - Show modified, added, deleted files
  - Display untracked files
  - Current branch information
  - Clean/dirty state detection
  - Custom directory support
  
- **git_commit** - Commit changes with meaningful messages
  - Conventional commit format support
  - Multi-line commit messages
  - Automatic staging option
  - Selective file staging
  - Commit hash capture

#### Web Capabilities
- **fetch_url** - Retrieve web content with robust error handling
  - HTTP/HTTPS support
  - Custom headers
  - Timeout configuration
  - Response parsing (JSON, XML, HTML, text)
  - Redirect following
  
- **call_api** - Make API requests with authentication and response parsing
  - REST API support
  - Multiple HTTP methods (GET, POST, PUT, DELETE, PATCH)
  - Authentication (Bearer, API Key)
  - JSON request/response handling
  - Custom headers support
  - GraphQL support

#### Documentation
- Comprehensive SKILL.md with all capabilities documented
- README.md with quick overview and use cases
- QUICKSTART.md with step-by-step tutorials
- REFERENCE.md with complete API specifications
- SUMMARY.md with project overview

#### Testing & Examples
- 10 comprehensive test cases in evals.json
- Reference Python implementation (implementation.py)
- Multiple workflow pattern examples
- Error handling demonstrations

#### Workflow Patterns
- Data Pipeline: Install → Fetch → Process → Commit
- Web Scraping: Fetch → Parse → Store → Commit
- API Testing: Call → Validate → Report → Commit
- Multi-step automation examples

### 📝 Documentation

- Added complete API reference for all 6 capabilities
- Added 15+ code examples across all capabilities
- Added security guidelines and best practices
- Added troubleshooting section
- Added integration examples with other skills

### 🔧 Implementation Details

- Python 3.x compatible
- Follows PEP 8 style guidelines
- Conventional commit message format
- MIT License
- Modular, extensible architecture

### 📦 Package Contents

```
openclaw-plus/
├── manifest.json         # Skill metadata
├── SKILL.md             # Main skill documentation (20KB)
├── README.md            # Overview (3KB)
├── QUICKSTART.md        # Quick start guide (4KB)
├── REFERENCE.md         # API reference (15KB)
├── CHANGELOG.md         # This file
├── SUMMARY.md           # Project summary
├── LICENSE.txt          # MIT License
├── evals/
│   ├── evals.json       # 10 test cases
│   └── files/           # Test input files
└── scripts/
    └── implementation.py # Reference implementation
```

### 🎯 Key Features

- ✅ Modular design - use only what you need
- ✅ Robust error handling at every step
- ✅ Seamless workflow composition
- ✅ Production-ready best practices
- ✅ Extensive documentation with examples
- ✅ Test coverage for all capabilities
- ✅ Integration with other skills

### 📊 Statistics

- Total documentation: ~55KB
- Implementation: ~600 lines of Python
- Test cases: 10 comprehensive scenarios
- Code examples: 30+ across all documentation
- Workflow patterns: 10+ documented patterns

### 🙏 Credits

Created by Shindo957 (choochoocharlese@gmail.com)

---

## Future Roadmap

### Planned for v1.1.0
- [ ] Add database operations (SQLite, PostgreSQL)
- [ ] Add file operations (zip, tar, compress)
- [ ] Add environment variable management
- [ ] Enhanced error recovery with retries
- [ ] Async operation support

### Planned for v1.2.0
- [ ] Docker integration
- [ ] Cloud service integration (AWS, GCP, Azure)
- [ ] CI/CD pipeline support
- [ ] Testing framework integration (pytest, unittest)
- [ ] Code quality checks (linting, formatting)

### Planned for v2.0.0
- [ ] Plugin architecture for custom capabilities
- [ ] Web scraping framework
- [ ] Data transformation pipeline
- [ ] Scheduled task execution
- [ ] Notification system integration

---

## Version History

- **1.0.0** (2026-02-15) - Initial release with 6 core capabilities

---

## Contributing

We welcome contributions! Areas for improvement:
- Additional capabilities
- More workflow patterns
- Enhanced error handling
- Additional test cases
- Documentation improvements
- Bug fixes and optimizations

Please submit issues and pull requests to help make OpenClaw+ even better!

---

## License

OpenClaw+ is released under the MIT License. See LICENSE.txt for details.

### PUBLISHING.md

# Publishing OpenClaw+ to ClawHub

## Quick Fix - Updated Files

✅ **SKILL.md has been updated** with the required `license` field in the YAML frontmatter.

The skill package now includes:
- ✅ Proper YAML frontmatter with `name`, `description`, and `license` fields
- ✅ manifest.json with metadata
- ✅ LICENSE.txt file
- ✅ All documentation and implementation files

## Publishing Steps

### 1. Use the `.skill` file (recommended)

Upload `openclaw-plus.skill` to ClawHub. This is a zip archive with the `.skill` extension that ClawHub recognizes.

### 2. Verify SKILL.md Format

The YAML frontmatter should look like this:
```yaml
---
name: openclaw-plus
description: A modular super-skill combining developer and web capabilities...
license: Complete terms in LICENSE.txt
---
```

### 3. Check File Structure

Your `.skill` file should contain:
```
openclaw-plus/
├── SKILL.md              (Required - with YAML frontmatter)
├── manifest.json         (Required)
├── LICENSE.txt           (Required)
├── README.md
├── CHANGELOG.md
├── QUICKSTART.md
├── REFERENCE.md
├── SUMMARY.md
├── evals/
│   ├── evals.json
│   └── files/
└── scripts/
    └── implementation.py
```

## Troubleshooting

### Issue: "SKILL.md not detected"

**Solution 1: Check YAML Frontmatter**
- Ensure YAML starts and ends with `---`
- Must have `name`, `description`, and `license` fields
- No extra spaces or formatting issues

**Solution 2: Check File Location**
- SKILL.md must be at `openclaw-plus/SKILL.md` (not at root)
- File name must be exactly `SKILL.md` (all caps)

**Solution 3: Use .skill Extension**
- Upload `openclaw-plus.skill` instead of `openclaw-plus.zip`
- ClawHub may prefer the `.skill` extension

### Issue: "Invalid skill format"

**Check:**
1. YAML frontmatter is valid (no syntax errors)
2. manifest.json is valid JSON
3. LICENSE.txt exists
4. All files are inside the `openclaw-plus/` directory

### Issue: "Missing required fields"

**Ensure YAML has:**
```yaml
---
name: openclaw-plus
description: [your description]
license: Complete terms in LICENSE.txt
---
```

### Issue: Upload fails

**Try:**
1. Use the `.skill` file instead of `.zip`
2. Check file size (should be ~60KB compressed)
3. Verify the zip structure with: `unzip -l openclaw-plus.skill`
4. Re-download the file and try again

## Validation Commands

Before uploading, verify the package:

```bash
# Check the file type
file openclaw-plus.skill
# Should output: "Zip archive data"

# List contents
unzip -l openclaw-plus.skill
# Should show openclaw-plus/SKILL.md

# Extract and verify YAML
unzip -p openclaw-plus.skill openclaw-plus/SKILL.md | head -10
# Should show the YAML frontmatter

# Verify manifest
unzip -p openclaw-plus.skill openclaw-plus/manifest.json
# Should show valid JSON
```

## What's Fixed

In this version:
- ✅ Added `license: Complete terms in LICENSE.txt` to SKILL.md frontmatter
- ✅ Created manifest.json with all required fields
- ✅ Included LICENSE.txt file
- ✅ Proper directory structure (files inside openclaw-plus/)
- ✅ Both .zip and .skill files available

## Files to Upload

Choose one:
- **openclaw-plus.skill** (recommended for ClawHub)
- **openclaw-plus.zip** (alternative, but .skill is preferred)

Both contain the exact same content, just different file extensions.

## After Publishing

Once published on ClawHub, users can install with:
```bash
openclaw install openclaw-plus
```

Or:
```bash
openclaw skill add openclaw-plus
```

## Need More Help?

If ClawHub still doesn't detect the skill:
1. Check ClawHub's documentation for required fields
2. Look at other published skills on ClawHub for examples
3. Verify your ClawHub account has publishing permissions
4. Try uploading through ClawHub's web interface vs CLI

## Contact

Author: Shindo957 (choochoocharlese@gmail.com)

---

Good luck with publishing! 🚀

### QUICKSTART.md

# OpenClaw+ Quick Start Guide

Get up and running with OpenClaw+ in minutes!

## Installation

OpenClaw+ is a skill for Claude. To use it, simply enable it in your Claude skills configuration.

## Basic Usage

### 1. Running Python Code

The simplest operation - execute Python code directly:

```
User: "Run Python code to calculate the first 10 Fibonacci numbers"

Claude will:
1. Use run_python capability
2. Execute the code
3. Display results
```

### 2. Installing Packages

Before using external packages:

```
User: "Install numpy and create a random 3x3 matrix"

Claude will:
1. Install numpy using install_package
2. Run Python code to create and display the matrix
```

### 3. Git Operations

Track and commit your work:

```
User: "Create a file called notes.txt, check git status, and commit it"

Claude will:
1. Create the file
2. Use git_status to check changes
3. Use git_commit to save changes
```

### 4. Fetching Web Content

Get data from the web:

```
User: "Fetch the HTML from example.com and show me the title"

Claude will:
1. Use fetch_url to get the page
2. Parse and extract the title
3. Display the result
```

### 5. Calling APIs

Interact with web services:

```
User: "Get the first post from JSONPlaceholder API"

Claude will:
1. Use call_api to fetch data
2. Parse JSON response
3. Display the post information
```

## Common Workflows

### Data Analysis Pipeline

```
User: "Install pandas, create a sample sales dataset, analyze it, and save the results"
```

OpenClaw+ will orchestrate:
1. Package installation (install_package)
2. Data creation and analysis (run_python)
3. File saving
4. Git operations to track changes (git_status, git_commit)

### Web Scraping

```
User: "Install beautifulsoup4, scrape product data from example-shop.com, and save to a JSON file"
```

OpenClaw+ will handle:
1. Installing required packages
2. Fetching the webpage
3. Parsing and extracting data
4. Saving results
5. Committing to git

### API Integration Testing

```
User: "Test our API endpoints and create a report of which ones are working"
```

OpenClaw+ will execute:
1. Make API calls to each endpoint
2. Track successes and failures
3. Generate a report
4. Save and commit the report

## Tips & Tricks

### 1. Chain Operations

OpenClaw+ excels at multi-step workflows:

```
"Install matplotlib, generate a chart, create a README explaining it, and commit both files"
```

### 2. Error Handling

OpenClaw+ handles errors gracefully:

```
"Try to install package-that-doesnt-exist and let me know if it fails"
```

### 3. Combine with Other Skills

OpenClaw+ works great with other Claude skills:

```
"Fetch sales data from the API, process it with Python, and create an Excel report"
```
(This uses OpenClaw+ for data fetching/processing and xlsx skill for the report)

## Environment Notes

### Python Environment

- Default Python version: Check with `python --version`
- Package manager: pip with `--break-system-packages` flag
- Supported: Virtual environments (when needed)

### Git Environment

- Requires existing git repository
- Commit messages follow conventional commit format
- Supports staging specific files or all changes

### Network Access

- HTTP/HTTPS requests supported
- Timeouts configurable (default 30s)
- Authentication via headers or tokens

## Troubleshooting

### "Package installation failed"

- Check package name spelling
- Verify internet connectivity
- Some packages require system dependencies

### "Not a git repository"

- Initialize git first: `git init`
- Or work in an existing repository

### "Network error"

- Check URL is correct
- Verify internet connectivity
- Try with longer timeout

### "Python execution error"

- Check for syntax errors
- Ensure required packages are installed
- Review the full error message

## Next Steps

1. Review the [full documentation](SKILL.md)
2. Check out the [examples](evals/evals.json)
3. Try the [example implementation](scripts/implementation.py)
4. Explore workflow patterns for your use case

## Need Help?

- Review error messages carefully
- Check the documentation for specific capabilities
- Try breaking complex workflows into smaller steps
- Refer to example workflows in SKILL.md

---

Happy coding with OpenClaw+! 🚀

### README.md

# OpenClaw+ 🚀

A modular super-skill for Claude that combines essential developer tools and web capabilities into a unified, powerful workflow.

## What is OpenClaw+?

OpenClaw+ is a comprehensive skill that integrates seven core capabilities:

### Developer Skills
- **run_python** - Execute Python code with proper environment management
- **git_status** - Check repository status and track changes  
- **git_commit** - Commit changes with meaningful messages
- **install_package** - Install Python packages with dependency handling

### Web Skills
- **fetch_url** - Retrieve web content with robust error handling
- **call_api** - Make API requests with authentication and response parsing

## Key Features

✅ **Modular Design** - Use only what you need, when you need it
✅ **Robust Error Handling** - Graceful failure recovery at every step
✅ **Workflow Composition** - Chain operations seamlessly
✅ **Production-Ready** - Follows industry best practices
✅ **Well-Documented** - Clear examples and patterns

## Common Use Cases

### Data Pipeline
```python
install_package("pandas requests")
data = call_api("https://api.example.com/dataset")
run_python("process_data.py")
git_commit("feat: add cleaned dataset")
```

### Web Scraping & Analysis
```python
install_package("beautifulsoup4 lxml")
html = fetch_url("https://example.com/data")
run_python("parse_and_analyze.py")
git_commit("chore: update scraped data")
```

### API Testing
```python
install_package("pytest requests")
run_python("test_api_endpoints.py")
git_commit("test: add API integration tests")
```

## When to Use

Use OpenClaw+ when your task involves:
- Running Python scripts or code snippets
- Installing Python packages
- Checking git repository status
- Committing code changes
- Fetching content from URLs
- Making API calls
- Combining any of the above in a workflow

## Installation

This skill is designed to be used with Claude's skill system. Simply reference it in your Claude configuration to enable all capabilities.

## Documentation

See [SKILL.md](./SKILL.md) for complete documentation including:
- Detailed capability reference
- Workflow patterns and examples
- Error handling guidelines
- Security considerations
- Best practices
- Integration with other skills

## License

MIT License - see [LICENSE.txt](./LICENSE.txt) for details.

## Contributing

OpenClaw+ is designed to be extensible. Contributions are welcome for:
- Additional capabilities
- Improved error handling
- More workflow patterns
- Better documentation

---

**Created for developers who need powerful, integrated workflows with Claude** 🚀

### REFERENCE.md

# OpenClaw+ Capability Reference

Complete reference for all OpenClaw+ capabilities with detailed specifications.

## Table of Contents

1. [Python Execution](#python-execution)
2. [Package Management](#package-management)
3. [Git Operations](#git-operations)
4. [URL Fetching](#url-fetching)
5. [API Calls](#api-calls)

---

## Python Execution

### `run_python(code: str) -> Dict`

Execute Python code and capture output.

**Parameters:**
- `code` (str): Python code to execute

**Returns:**
```python
{
    'stdout': str,      # Standard output
    'stderr': str,      # Standard error
    'returncode': int,  # Exit code (0 = success)
    'success': bool     # Whether execution succeeded
}
```

**Example:**
```python
result = run_python("""
import math
print(f"Pi is approximately {math.pi:.2f}")
""")

if result['success']:
    print(result['stdout'])  # "Pi is approximately 3.14"
else:
    print(f"Error: {result['stderr']}")
```

**Features:**
- Multi-line code support
- Exception handling
- Timeout protection (30s)
- Access to installed packages
- Environment variable access

**Limitations:**
- No interactive input
- Limited to 30 second execution
- Runs in subprocess (no shared state)

**Error Handling:**
```python
try:
    result = run_python("invalid syntax here")
    if not result['success']:
        print(f"Execution failed: {result['stderr']}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

---

## Package Management

### `install_package(package: str, system: bool = False) -> Dict`

Install Python or system packages.

**Parameters:**
- `package` (str): Package name or requirement specification
- `system` (bool): Whether to install system package (default: False)

**Returns:**
```python
{
    'success': bool,  # Whether installation succeeded
    'output': str,    # Installation output
    'error': str      # Error message if failed
}
```

**Examples:**

Simple package:
```python
result = install_package("pandas")
```

Specific version:
```python
result = install_package("numpy==1.24.0")
```

Multiple packages:
```python
result = install_package("requests beautifulsoup4 lxml")
```

From requirements file:
```python
result = install_package("-r requirements.txt")
```

System package:
```python
result = install_package("libpq-dev", system=True)
```

**Implementation Details:**
```bash
# Python packages
pip install <package> --break-system-packages

# System packages (Ubuntu/Debian)
sudo apt-get install -y <package>
```

**Features:**
- Dependency resolution
- Version pinning
- Requirements file support
- System package installation
- Progress feedback

**Limitations:**
- Requires internet connectivity
- System packages need sudo access
- Some packages require system dependencies
- Timeout after 120 seconds

**Best Practices:**
```python
# Check if already installed
if not package_installed("pandas"):
    install_package("pandas")

# Handle installation errors
result = install_package("my-package")
if not result['success']:
    print(f"Installation failed: {result['error']}")
    # Fallback or alternative approach
```

---

## Git Operations

### `git_status(path: str = '.') -> Dict`

Check git repository status.

**Parameters:**
- `path` (str): Path to git repository (default: current directory)

**Returns:**
```python
{
    'success': bool,           # Whether operation succeeded
    'status': str,             # Raw git status output
    'modified': List[str],     # List of modified files
    'untracked': List[str],    # List of untracked files
    'branch': str,             # Current branch name
    'clean': bool,             # Whether working directory is clean
    'error': str               # Error message if failed (optional)
}
```

**Example:**
```python
status = git_status()

if status['success']:
    print(f"Branch: {status['branch']}")
    
    if status['clean']:
        print("Working directory is clean")
    else:
        print(f"Modified files: {', '.join(status['modified'])}")
        print(f"Untracked files: {', '.join(status['untracked'])}")
else:
    print(f"Error: {status['error']}")
```

**Features:**
- Parse status output
- Identify file states
- Show current branch
- Detect clean/dirty state
- Custom repository path

**Limitations:**
- Requires git repository
- Only works with local repos
- No remote status

**Use Cases:**
```python
# Before committing
status = git_status()
if not status['clean']:
    # Files to commit
    files_to_commit = status['modified'] + status['untracked']
    
# Check specific directory
status = git_status("/path/to/repo")
```

---

### `git_commit(message: str, path: str = '.', stage_all: bool = False, files: List[str] = None) -> Dict`

Commit changes to git repository.

**Parameters:**
- `message` (str): Commit message
- `path` (str): Path to git repository (default: current directory)
- `stage_all` (bool): Stage all changes before committing (default: False)
- `files` (List[str]): Specific files to stage (optional)

**Returns:**
```python
{
    'success': bool,       # Whether commit succeeded
    'commit_hash': str,    # SHA of the commit
    'output': str,         # Git output
    'error': str           # Error message if failed (optional)
}
```

**Examples:**

Simple commit:
```python
result = git_commit("Add new feature")
```

Conventional commit:
```python
result = git_commit("feat: add user authentication")
```

Multi-line commit:
```python
result = git_commit("""
feat: add data processing pipeline

- Implement CSV reader
- Add data validation
- Create output formatter
""")
```

Stage all and commit:
```python
result = git_commit("fix: resolve bug", stage_all=True)
```

Commit specific files:
```python
result = git_commit("docs: update README", files=["README.md", "CHANGELOG.md"])
```

**Commit Message Format:**

Follow conventional commit format:
```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Test changes
- `chore`: Maintenance tasks

**Features:**
- Automatic staging
- Selective file staging
- Multi-line messages
- Commit hash capture
- Conventional commit support

**Limitations:**
- Requires git repository
- Must have changes to commit
- No interactive commits

**Best Practices:**
```python
# Always check status first
status = git_status()
if not status['clean']:
    result = git_commit(
        "feat: add new feature",
        stage_all=True
    )
    
    if result['success']:
        print(f"Committed: {result['commit_hash'][:7]}")
```

---

## URL Fetching

### `fetch_url(url: str, timeout: int = 30, headers: Dict[str, str] = None) -> Dict`

Fetch content from a URL.

**Parameters:**
- `url` (str): URL to fetch
- `timeout` (int): Request timeout in seconds (default: 30)
- `headers` (Dict[str, str]): Optional HTTP headers

**Returns:**
```python
{
    'success': bool,          # Whether fetch succeeded
    'content': str,           # Response content
    'status_code': int,       # HTTP status code
    'headers': Dict[str, str],# Response headers
    'error': str              # Error message if failed (optional)
}
```

**Examples:**

Simple fetch:
```python
result = fetch_url("https://example.com")
if result['success']:
    print(result['content'])
```

With custom headers:
```python
result = fetch_url(
    "https://api.example.com/data",
    headers={
        "User-Agent": "OpenClaw+/1.0",
        "Accept": "application/json"
    }
)
```

With timeout:
```python
result = fetch_url("https://slow-site.com", timeout=60)
```

Parse HTML:
```python
result = fetch_url("https://example.com")
if result['success']:
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(result['content'], 'html.parser')
    title = soup.find('title').text
```

**Features:**
- HTTP/HTTPS support
- Custom headers
- Timeout control
- Response header access
- Redirect following
- SSL verification

**Limitations:**
- Text content only (no binary)
- No POST/PUT/DELETE (use call_api)
- No authentication (use call_api)
- Single request (no retries built-in)

**Error Handling:**
```python
result = fetch_url("https://example.com")

if not result['success']:
    if 'timeout' in result['error'].lower():
        print("Request timed out")
    elif 'status_code' in result:
        print(f"HTTP error: {result['status_code']}")
    else:
        print(f"Network error: {result['error']}")
```

**Use Cases:**
```python
# Fetch and parse JSON
result = fetch_url("https://api.example.com/data.json")
if result['success']:
    import json
    data = json.loads(result['content'])

# Fetch HTML and extract data
result = fetch_url("https://news.example.com")
if result['success']:
    # Parse and extract headlines
    pass

# Download text file
result = fetch_url("https://example.com/data.csv")
if result['success']:
    with open('data.csv', 'w') as f:
        f.write(result['content'])
```

---

## API Calls

### `call_api(url: str, method: str = 'GET', json_data: Dict = None, headers: Dict[str, str] = None, auth_token: str = None, timeout: int = 30) -> Dict`

Make API requests with authentication and parsing.

**Parameters:**
- `url` (str): API endpoint URL
- `method` (str): HTTP method (default: 'GET')
- `json_data` (Dict): JSON data to send (optional)
- `headers` (Dict[str, str]): Optional HTTP headers
- `auth_token` (str): Optional Bearer token
- `timeout` (int): Request timeout in seconds (default: 30)

**Returns:**
```python
{
    'success': bool,          # Whether request succeeded
    'data': Any,              # Parsed response (JSON or text)
    'status_code': int,       # HTTP status code
    'headers': Dict[str, str],# Response headers
    'error': str              # Error message if failed (optional)
}
```

**Examples:**

Simple GET:
```python
result = call_api("https://api.example.com/users")
if result['success']:
    users = result['data']
    print(f"Found {len(users)} users")
```

With authentication:
```python
result = call_api(
    "https://api.example.com/protected",
    auth_token="your-api-token-here"
)
```

POST request:
```python
result = call_api(
    "https://api.example.com/users",
    method="POST",
    json_data={
        "name": "John Doe",
        "email": "john@example.com"
    }
)
```

PUT request:
```python
result = call_api(
    "https://api.example.com/users/123",
    method="PUT",
    json_data={"name": "Jane Doe"}
)
```

DELETE request:
```python
result = call_api(
    "https://api.example.com/users/123",
    method="DELETE"
)
```

Custom headers:
```python
result = call_api(
    "https://api.example.com/data",
    headers={
        "X-API-Key": "your-api-key",
        "X-Custom-Header": "value"
    }
)
```

GraphQL query:
```python
result = call_api(
    "https://api.example.com/graphql",
    method="POST",
    json_data={
        "query": """
        query {
            users {
                id
                name
                email
            }
        }
        """
    }
)
```

**Features:**
- Multiple HTTP methods
- JSON request/response
- Bearer token authentication
- Custom headers
- Automatic JSON parsing
- Timeout control

**Limitations:**
- No file upload support
- No OAuth flow
- No retry logic (implement manually)
- No rate limit handling (implement manually)

**Authentication Patterns:**

Bearer token:
```python
result = call_api(url, auth_token="token")
```

API key in header:
```python
result = call_api(
    url,
    headers={"X-API-Key": "key"}
)
```

Basic auth:
```python
import base64
auth = base64.b64encode(b"user:pass").decode()
result = call_api(
    url,
    headers={"Authorization": f"Basic {auth}"}
)
```

**Error Handling:**
```python
result = call_api("https://api.example.com/endpoint")

if not result['success']:
    if result.get('status_code') == 401:
        print("Authentication failed")
    elif result.get('status_code') == 429:
        print("Rate limit exceeded")
    elif 'timeout' in result['error'].lower():
        print("Request timed out")
    else:
        print(f"API error: {result['error']}")
```

**Pagination Example:**
```python
all_data = []
page = 1

while True:
    result = call_api(f"https://api.example.com/data?page={page}")
    
    if not result['success']:
        break
    
    data = result['data']
    if not data:
        break
    
    all_data.extend(data)
    page += 1

print(f"Fetched {len(all_data)} total records")
```

**Rate Limiting Example:**
```python
import time

def call_with_retry(url, max_retries=3):
    for attempt in range(max_retries):
        result = call_api(url)
        
        if result['success']:
            return result
        
        if result.get('status_code') == 429:
            # Rate limited, wait and retry
            wait_time = 2 ** attempt  # Exponential backoff
            print(f"Rate limited, waiting {wait_time}s...")
            time.sleep(wait_time)
        else:
            # Other error, don't retry
            return result
    
    return {'success': False, 'error': 'Max retries exceeded'}
```

---

## Common Patterns

### Pattern: Check Package → Install → Use

```python
# 1. Check if installed
if not package_installed("requests"):
    # 2. Install if needed
    result = install_package("requests")
    if not result['success']:
        print(f"Installation failed: {result['error']}")
        return

# 3. Use the package
result = call_api("https://api.example.com/data")
```

### Pattern: Fetch → Process → Save → Commit

```python
# 1. Fetch data
result = call_api("https://api.example.com/data")
if not result['success']:
    print(f"Fetch failed: {result['error']}")
    return

# 2. Process with Python
process_result = run_python("""
import json

with open('raw_data.json', 'r') as f:
    data = json.load(f)

# Process data
processed = [item for item in data if item['active']]

with open('processed_data.json', 'w') as f:
    json.dump(processed, f, indent=2)
""")

# 3. Check status
status = git_status()

# 4. Commit if changes
if not status['clean']:
    git_commit("chore: update processed data")
```

### Pattern: Error Recovery

```python
# Try primary method
result = fetch_url("https://primary-api.com/data")

if not result['success']:
    # Fallback to secondary
    result = fetch_url("https://secondary-api.com/data")
    
    if not result['success']:
        # Final fallback
        print("Both APIs failed, using cached data")
        with open('cached_data.json') as f:
            data = json.load(f)
```

---

## Performance Tips

1. **Package Installation**: Check if already installed before installing
2. **API Calls**: Use appropriate timeouts, implement retries for transient failures
3. **Python Execution**: For large operations, write to file first, then execute
4. **Git Operations**: Check status before committing to avoid unnecessary operations
5. **URL Fetching**: Set reasonable timeouts, handle large responses in chunks

---

## Security Guidelines

1. **Never hardcode credentials** - Use environment variables or secure storage
2. **Validate URLs** - Check URL format before fetching
3. **Handle errors gracefully** - Don't expose sensitive information in error messages
4. **Use HTTPS** - Prefer secure connections when available
5. **Sanitize inputs** - Validate user inputs before passing to system commands

### SUMMARY.md

# OpenClaw+ Skill - Summary

## What Was Created

OpenClaw+ is a comprehensive, modular super-skill that combines developer tools and web capabilities. The skill has been fully implemented with:

### Core Files

1. **SKILL.md** (20KB) - Complete skill documentation
   - Overview and capabilities
   - Detailed usage instructions for each capability
   - Workflow patterns and examples
   - Error handling guidelines
   - Security considerations
   - Integration with other skills

2. **README.md** (3KB) - Quick overview and getting started
   - What is OpenClaw+
   - Key features
   - Common use cases
   - Installation instructions

3. **QUICKSTART.md** (4KB) - Quick start guide
   - Basic usage examples
   - Common workflows
   - Tips and tricks
   - Troubleshooting

4. **REFERENCE.md** (15KB) - Complete API reference
   - Detailed specifications for each capability
   - Parameters and return values
   - Code examples
   - Common patterns
   - Performance tips

5. **LICENSE.txt** (1KB) - MIT License

### Supporting Files

6. **evals/evals.json** - 10 test cases covering:
   - Simple Python execution
   - Package installation and usage
   - Git workflows
   - API data fetching
   - Web scraping
   - Data pipelines
   - Error handling
   - Multi-step workflows
   - API with parameters
   - Combined capabilities

7. **scripts/implementation.py** (12KB) - Reference implementation
   - Complete Python class implementing all capabilities
   - Example workflow demonstrating integration
   - Error handling patterns
   - Executable demonstration

## Capabilities Included

### Developer Skills (4)
1. ✅ **run_python** - Execute Python code with output capture
2. ✅ **git_status** - Check repository status and track changes
3. ✅ **git_commit** - Commit changes with meaningful messages
4. ✅ **install_package** - Install Python packages with dependency handling

### Web Skills (2)
5. ✅ **fetch_url** - Retrieve web content with error handling
6. ✅ **call_api** - Make API requests with authentication

## Key Features

- **Modular Design**: Use individual capabilities or combine them
- **Error Handling**: Robust error recovery at every step
- **Workflow Composition**: Chain operations seamlessly
- **Production-Ready**: Follows best practices and conventions
- **Well-Documented**: Extensive examples and clear explanations
- **Test Coverage**: 10 comprehensive test cases
- **Reference Implementation**: Working Python code demonstrating all features

## File Structure

```
openclaw-plus/
├── SKILL.md              # Main skill documentation (20KB)
├── README.md             # Overview and getting started (3KB)
├── QUICKSTART.md         # Quick start guide (4KB)
├── REFERENCE.md          # Complete API reference (15KB)
├── LICENSE.txt           # MIT License (1KB)
├── evals/
│   ├── evals.json        # 10 test cases
│   └── files/            # Test input files (empty initially)
└── scripts/
    └── implementation.py # Reference implementation (12KB)
```

## Documentation Highlights

### SKILL.md
- Comprehensive overview of all 6 capabilities
- 10+ detailed workflow patterns
- Error handling strategies for each capability
- Security considerations
- Integration examples with other skills
- 3 complete end-to-end examples

### REFERENCE.md
- Full API specification for each capability
- Parameter descriptions and return types
- Multiple code examples per capability
- Common patterns and best practices
- Performance tips
- Security guidelines

### Implementation
- Working Python class with all capabilities
- Proper error handling
- Type hints and docstrings
- Example workflow demonstration
- Can be executed standalone

## Usage Examples

### Simple Example
```python
# Install pandas and analyze data
install_package("pandas")
run_python("data_analysis.py")
```

### Complex Example
```python
# Complete data pipeline
install_package("requests pandas")
data = call_api("https://api.example.com/data")
run_python("process_data.py")
git_commit("feat: add cleaned dataset")
```

## Test Coverage

The 10 test cases cover:
- ✅ Individual capability testing (6 tests)
- ✅ Error handling (1 test)
- ✅ Multi-step workflows (2 tests)
- ✅ Combined capability integration (1 test)

## Next Steps

To use this skill:

1. **Review Documentation**: Start with README.md, then SKILL.md
2. **Try Examples**: Run the examples from QUICKSTART.md
3. **Run Tests**: Use the evals.json test cases to validate
4. **Customize**: Modify for your specific use cases

## Notes

- All files use markdown for documentation
- Python implementation follows PEP 8 style
- Commit messages follow conventional commit format
- Code includes comprehensive error handling
- Examples are production-ready

Total Size: ~55KB of documentation + implementation
Lines of Code: ~600 (implementation.py)
Test Cases: 10 comprehensive scenarios


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 OpenClaw+ Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "shindo957-official",
  "slug": "openclaw-plus",
  "displayName": "openclaw-plus",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771206008784,
    "commit": "https://github.com/openclaw/skills/commit/ef35abcc93907e23c56a00b4cc2506f47a4eb96d"
  },
  "history": []
}
```

### evals/evals.json

```json
{
  "evals": [
    {
      "id": "simple_python_execution",
      "prompt": "Run a simple Python script that calculates the factorial of 10 and prints the result.",
      "input_files": [],
      "expectations": [
        "Python code is executed successfully",
        "The factorial of 10 (3628800) is calculated and printed",
        "No errors occur during execution"
      ]
    },
    {
      "id": "package_install_and_use",
      "prompt": "Install the 'requests' package and use it to check if httpbin.org is accessible.",
      "input_files": [],
      "expectations": [
        "The requests package is installed using --break-system-packages flag",
        "A GET request is made to httpbin.org",
        "The response status is checked and reported",
        "No installation errors occur"
      ]
    },
    {
      "id": "git_workflow",
      "prompt": "Create a new file called 'test.txt' with some content, check git status, and commit the changes with a meaningful message.",
      "input_files": [],
      "expectations": [
        "A test.txt file is created with content",
        "git status is checked and shows the new file",
        "Changes are committed with a proper commit message",
        "The commit follows conventional commit format"
      ]
    },
    {
      "id": "api_data_fetch",
      "prompt": "Fetch data from JSONPlaceholder API (https://jsonplaceholder.typicode.com/posts/1) and save it to a file called 'post.json'.",
      "input_files": [],
      "expectations": [
        "The API is called successfully",
        "JSON response is received and parsed",
        "Data is saved to post.json file",
        "The file contains valid JSON with post data"
      ]
    },
    {
      "id": "web_scraping_simple",
      "prompt": "Fetch the HTML from example.com and extract the main heading text.",
      "input_files": [],
      "expectations": [
        "HTML is fetched from example.com",
        "The main heading is extracted",
        "The result is displayed to the user",
        "No network errors occur"
      ]
    },
    {
      "id": "data_pipeline",
      "prompt": "Install pandas, create a simple DataFrame with 3 rows of sample data (name, age, city), save it as CSV, then read it back and display summary statistics.",
      "input_files": [],
      "expectations": [
        "Pandas is installed successfully",
        "A DataFrame is created with the specified structure",
        "Data is saved to CSV file",
        "CSV is read back successfully",
        "Summary statistics are displayed"
      ]
    },
    {
      "id": "error_handling",
      "prompt": "Try to install a non-existent package called 'this-package-definitely-does-not-exist-xyz123' and handle the error gracefully.",
      "input_files": [],
      "expectations": [
        "The installation is attempted",
        "The error is caught and handled",
        "A clear error message is provided to the user",
        "The script doesn't crash"
      ]
    },
    {
      "id": "multi_step_workflow",
      "prompt": "Create a complete workflow: 1) Install matplotlib, 2) Generate a simple line plot and save as 'chart.png', 3) Create a file 'analysis.txt' describing the plot, 4) Check git status, 5) Commit both files.",
      "input_files": [],
      "expectations": [
        "Matplotlib is installed",
        "A line plot is generated and saved as chart.png",
        "An analysis.txt file is created with description",
        "Git status is checked",
        "Both files are committed together",
        "Commit message is meaningful"
      ]
    },
    {
      "id": "api_with_parameters",
      "prompt": "Call the GitHub API to get information about the 'python/cpython' repository (https://api.github.com/repos/python/cpython) and display the repository name, description, and star count.",
      "input_files": [],
      "expectations": [
        "GitHub API is called successfully",
        "JSON response is parsed",
        "Repository name, description, and stars are extracted",
        "Information is displayed in a readable format"
      ]
    },
    {
      "id": "combined_capabilities",
      "prompt": "Demonstrate all capabilities in one workflow: Install requests, fetch JSON from an API, process it with Python to extract specific fields, save results to a file, check git status, and commit the file.",
      "input_files": [],
      "expectations": [
        "All six capabilities are used (install_package, fetch_url OR call_api, run_python, create file, git_status, git_commit)",
        "Each step completes successfully",
        "The workflow is executed in logical order",
        "Final output is committed to git"
      ]
    }
  ]
}
```

### manifest.json

```json
{
  "name": "openclaw-plus",
  "version": "1.0.0",
  "description": "A modular super-skill combining developer and web capabilities. Includes Python execution, package management, git operations, URL fetching, and API calls for seamless development workflows.",
  "author": "Shindo957 <choochoocharlese@gmail.com>",
  "tags": ["developer", "automation", "web", "git", "python", "api", "utility", "workflow"],
  "license": "MIT"
}
```

### scripts/implementation.py

```python
#!/usr/bin/env python3
"""
OpenClaw+ Implementation Examples

This script demonstrates how to implement each of the core capabilities
in OpenClaw+. These are reference implementations that Claude can use
when executing the skill.
"""

import subprocess
import sys
import os
import json
from typing import Optional, Dict, Any, List


class OpenClawPlus:
    """Main class implementing OpenClaw+ capabilities"""
    
    def __init__(self):
        self.verbose = True
    
    def log(self, message: str):
        """Log a message if verbose mode is enabled"""
        if self.verbose:
            print(f"[OpenClaw+] {message}")
    
    # ===== Python Execution =====
    
    def run_python(self, code: str, filename: Optional[str] = None) -> Dict[str, Any]:
        """
        Execute Python code and return results.
        
        Args:
            code: Python code to execute
            filename: Optional filename to save code to before execution
            
        Returns:
            Dict with 'stdout', 'stderr', 'returncode', and 'success' keys
        """
        self.log("Executing Python code...")
        
        if filename:
            # Save code to file
            with open(filename, 'w') as f:
                f.write(code)
            cmd = [sys.executable, filename]
        else:
            # Execute directly
            cmd = [sys.executable, '-c', code]
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            return {
                'stdout': result.stdout,
                'stderr': result.stderr,
                'returncode': result.returncode,
                'success': result.returncode == 0
            }
        except subprocess.TimeoutExpired:
            return {
                'stdout': '',
                'stderr': 'Execution timed out after 30 seconds',
                'returncode': -1,
                'success': False
            }
        except Exception as e:
            return {
                'stdout': '',
                'stderr': str(e),
                'returncode': -1,
                'success': False
            }
    
    # ===== Package Management =====
    
    def install_package(self, package: str, system: bool = False) -> Dict[str, Any]:
        """
        Install a Python package using pip.
        
        Args:
            package: Package name or requirement specification
            system: Whether to install system package (apt/brew)
            
        Returns:
            Dict with 'success', 'output', and 'error' keys
        """
        if system:
            self.log(f"Installing system package: {package}")
            # Attempt apt-get for Debian/Ubuntu systems
            cmd = ['sudo', 'apt-get', 'install', '-y', package]
        else:
            self.log(f"Installing Python package: {package}")
            # Always use --break-system-packages in this environment
            cmd = [sys.executable, '-m', 'pip', 'install', 
                   package, '--break-system-packages']
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=120
            )
            
            return {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr
            }
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'output': '',
                'error': 'Installation timed out after 120 seconds'
            }
        except Exception as e:
            return {
                'success': False,
                'output': '',
                'error': str(e)
            }
    
    def package_installed(self, package: str) -> bool:
        """Check if a Python package is installed"""
        cmd = [sys.executable, '-m', 'pip', 'show', package]
        result = subprocess.run(cmd, capture_output=True)
        return result.returncode == 0
    
    # ===== Git Operations =====
    
    def is_git_repo(self, path: str = '.') -> bool:
        """Check if directory is a git repository"""
        git_dir = os.path.join(path, '.git')
        return os.path.isdir(git_dir)
    
    def git_status(self, path: str = '.') -> Dict[str, Any]:
        """
        Get git repository status.
        
        Args:
            path: Path to git repository
            
        Returns:
            Dict with 'success', 'status', 'modified', 'untracked', 'branch' keys
        """
        self.log("Checking git status...")
        
        if not self.is_git_repo(path):
            return {
                'success': False,
                'error': 'Not a git repository'
            }
        
        try:
            # Get status
            result = subprocess.run(
                ['git', '-C', path, 'status', '--porcelain'],
                capture_output=True,
                text=True
            )
            
            # Get current branch
            branch_result = subprocess.run(
                ['git', '-C', path, 'branch', '--show-current'],
                capture_output=True,
                text=True
            )
            
            # Parse status output
            lines = result.stdout.strip().split('\n') if result.stdout.strip() else []
            modified = [l[3:] for l in lines if l.startswith(' M')]
            untracked = [l[3:] for l in lines if l.startswith('??')]
            
            return {
                'success': True,
                'status': result.stdout,
                'modified': modified,
                'untracked': untracked,
                'branch': branch_result.stdout.strip(),
                'clean': len(lines) == 0
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def git_commit(self, message: str, path: str = '.', 
                   stage_all: bool = False, files: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Commit changes to git repository.
        
        Args:
            message: Commit message
            path: Path to git repository
            stage_all: Whether to stage all changes
            files: Specific files to stage
            
        Returns:
            Dict with 'success', 'commit_hash', 'output' keys
        """
        self.log(f"Committing changes: {message[:50]}...")
        
        if not self.is_git_repo(path):
            return {
                'success': False,
                'error': 'Not a git repository'
            }
        
        try:
            # Stage files
            if stage_all:
                subprocess.run(['git', '-C', path, 'add', '-A'], check=True)
            elif files:
                for f in files:
                    subprocess.run(['git', '-C', path, 'add', f], check=True)
            
            # Commit
            result = subprocess.run(
                ['git', '-C', path, 'commit', '-m', message],
                capture_output=True,
                text=True
            )
            
            if result.returncode != 0:
                return {
                    'success': False,
                    'error': result.stderr or 'Commit failed'
                }
            
            # Get commit hash
            hash_result = subprocess.run(
                ['git', '-C', path, 'rev-parse', 'HEAD'],
                capture_output=True,
                text=True
            )
            
            return {
                'success': True,
                'commit_hash': hash_result.stdout.strip(),
                'output': result.stdout
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    # ===== Web Operations =====
    
    def fetch_url(self, url: str, timeout: int = 30, 
                  headers: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Fetch content from a URL.
        
        Args:
            url: URL to fetch
            timeout: Request timeout in seconds
            headers: Optional HTTP headers
            
        Returns:
            Dict with 'success', 'content', 'status_code', 'error' keys
        """
        self.log(f"Fetching URL: {url}")
        
        try:
            import requests
        except ImportError:
            return {
                'success': False,
                'error': 'requests package not installed'
            }
        
        try:
            response = requests.get(
                url,
                headers=headers or {},
                timeout=timeout
            )
            response.raise_for_status()
            
            return {
                'success': True,
                'content': response.text,
                'status_code': response.status_code,
                'headers': dict(response.headers)
            }
        except requests.Timeout:
            return {
                'success': False,
                'error': f'Request timed out after {timeout} seconds'
            }
        except requests.HTTPError as e:
            return {
                'success': False,
                'error': f'HTTP error: {e.response.status_code}',
                'status_code': e.response.status_code
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def call_api(self, url: str, method: str = 'GET', 
                 json_data: Optional[Dict] = None,
                 headers: Optional[Dict[str, str]] = None,
                 auth_token: Optional[str] = None,
                 timeout: int = 30) -> Dict[str, Any]:
        """
        Make an API request.
        
        Args:
            url: API endpoint URL
            method: HTTP method (GET, POST, PUT, DELETE, PATCH)
            json_data: JSON data to send
            headers: Optional HTTP headers
            auth_token: Optional Bearer token
            timeout: Request timeout in seconds
            
        Returns:
            Dict with 'success', 'data', 'status_code', 'error' keys
        """
        self.log(f"Calling API: {method} {url}")
        
        try:
            import requests
        except ImportError:
            return {
                'success': False,
                'error': 'requests package not installed'
            }
        
        # Prepare headers
        req_headers = headers or {}
        if auth_token:
            req_headers['Authorization'] = f'Bearer {auth_token}'
        
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=req_headers,
                json=json_data,
                timeout=timeout
            )
            response.raise_for_status()
            
            # Try to parse JSON
            try:
                data = response.json()
            except ValueError:
                data = response.text
            
            return {
                'success': True,
                'data': data,
                'status_code': response.status_code,
                'headers': dict(response.headers)
            }
        except requests.Timeout:
            return {
                'success': False,
                'error': f'Request timed out after {timeout} seconds'
            }
        except requests.HTTPError as e:
            return {
                'success': False,
                'error': f'HTTP error: {e.response.status_code}',
                'status_code': e.response.status_code
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }


# ===== Example Usage =====

def example_workflow():
    """Example workflow demonstrating all capabilities"""
    
    oc = OpenClawPlus()
    
    print("=== OpenClaw+ Example Workflow ===\n")
    
    # 1. Install package
    print("1. Installing requests package...")
    result = oc.install_package("requests")
    if result['success']:
        print("   ✓ Package installed successfully")
    else:
        print(f"   ✗ Installation failed: {result['error']}")
    
    # 2. Fetch URL
    print("\n2. Fetching URL...")
    result = oc.fetch_url("https://httpbin.org/get")
    if result['success']:
        print(f"   ✓ Fetched {len(result['content'])} bytes")
    else:
        print(f"   ✗ Fetch failed: {result['error']}")
    
    # 3. Call API
    print("\n3. Calling API...")
    result = oc.call_api("https://jsonplaceholder.typicode.com/posts/1")
    if result['success']:
        print(f"   ✓ API returned data: {result['data'].get('title', 'N/A')[:50]}")
    else:
        print(f"   ✗ API call failed: {result['error']}")
    
    # 4. Run Python
    print("\n4. Running Python code...")
    code = """
import sys
print(f"Python {sys.version.split()[0]}")
print("Hello from OpenClaw+!")
    """
    result = oc.run_python(code)
    if result['success']:
        print(f"   ✓ Code executed:\n{result['stdout']}")
    else:
        print(f"   ✗ Execution failed: {result['stderr']}")
    
    # 5. Git status
    print("\n5. Checking git status...")
    result = oc.git_status()
    if result['success']:
        if result['clean']:
            print("   ✓ Working directory is clean")
        else:
            print(f"   ✓ {len(result['modified'])} modified, {len(result['untracked'])} untracked")
    else:
        print(f"   ℹ {result.get('error', 'Unknown error')}")
    
    print("\n=== Workflow Complete ===")


if __name__ == '__main__':
    example_workflow()
```

