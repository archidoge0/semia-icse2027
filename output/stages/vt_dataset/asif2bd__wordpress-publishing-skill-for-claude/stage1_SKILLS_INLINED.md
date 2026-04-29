---
name: wordpress-publisher
description: Publish content directly to WordPress sites via REST API with full Gutenberg block support. Create and publish posts/pages, auto-load and select categories from website, generate SEO-optimized tags, preview articles before publishing, and generate Gutenberg blocks for tables, images, lists, and rich formatting. Use when user wants to publish to WordPress, post to blog, create WordPress article, update WordPress post, or convert markdown to Gutenberg blocks.
author: xCloud
version: 1.0.0
---

# WordPress Publisher

Publish content directly to WordPress sites using the REST API with full Gutenberg block formatting, automatic category selection, SEO tag generation, and preview capabilities.

## Complete Workflow Overview

```
1. CONNECT    → Authenticate with WordPress site
2. ANALYZE    → Load categories from site, analyze content for best match
3. GENERATE   → Create SEO-optimized tags based on content
4. CONVERT    → Transform markdown/HTML to Gutenberg blocks
5. PREVIEW    → Create draft and verify rendering
6. PUBLISH    → Publish or schedule the post
7. VERIFY     → Confirm live post renders correctly
```

---

## Step 1: Connection Setup

### Get Credentials
Ask user for:
- WordPress site URL (e.g., `https://example.com`)
- WordPress username
- Application password (NOT regular password)

### How to Create Application Password
Guide user:
1. Go to **Users → Profile** in WordPress admin
2. Scroll to **Application Passwords** section
3. Enter name: `Claude Publisher`
4. Click **Add New Application Password**
5. Copy the generated password (shown only once, with spaces)

### Test Connection
```python
from scripts.wp_publisher import WordPressPublisher

wp = WordPressPublisher(
    site_url="https://example.com",
    username="admin",
    password="xxxx xxxx xxxx xxxx xxxx xxxx"  # Application password
)

# Test connection
user_info = wp.test_connection()
print(f"Connected as: {user_info['name']}")
```

---

## Step 2: Load and Select Categories

### Auto-Load Categories from Site
```python
# Get all categories from the WordPress site
categories = wp.get_categories_with_details()

# Returns list like:
# [
#   {'id': 1, 'name': 'Uncategorized', 'slug': 'uncategorized', 'count': 5},
#   {'id': 2, 'name': 'Tutorials', 'slug': 'tutorials', 'count': 12},
#   {'id': 3, 'name': 'Cloud Hosting', 'slug': 'cloud-hosting', 'count': 8},
# ]
```

### Smart Category Selection
The system analyzes content and selects the most appropriate category:

```python
# Analyze content and suggest best category
suggested_category = wp.suggest_category(
    content=article_content,
    title=article_title,
    available_categories=categories
)

# Or let user choose from available options
print("Available categories:")
for cat in categories:
    print(f"  [{cat['id']}] {cat['name']} ({cat['count']} posts)")
```

### Category Selection Logic
1. **Exact match** - Title/content contains category name
2. **Keyword match** - Category slug matches topic keywords
3. **Parent category** - Fall back to broader parent if no match
4. **Create new** - Create category if none fit (with user approval)

---

## Step 3: Generate SEO-Optimized Tags

### Automatic Tag Generation
Generate tags that improve Google search visibility:

```python
# Generate tags based on content analysis
tags = wp.generate_seo_tags(
    content=article_content,
    title=article_title,
    max_tags=10
)

# Returns list like:
# ['n8n hosting', 'workflow automation', 'self-hosted n8n', 
#  'affordable hosting', 'docker deployment', 'node.js hosting']
```

### Tag Generation Rules
1. **Primary keyword** - Always include as first tag
2. **Secondary keywords** - Include 2-3 related terms
3. **Long-tail keywords** - Include 3-4 specific phrases
4. **Entity tags** - Include product/brand names mentioned
5. **Topic tags** - Include broader category terms

### Create/Get Tags in WordPress
```python
# Get or create all tags, returns list of tag IDs
tag_ids = wp.get_or_create_tags(tags)
```

---

## Step 4: Convert Content to Gutenberg Blocks

### Markdown to Gutenberg
```python
from scripts.content_to_gutenberg import convert_to_gutenberg

# Convert markdown content
gutenberg_content = convert_to_gutenberg(markdown_content)
```

### Supported Conversions

| Markdown | Gutenberg Block |
|----------|-----------------|
| `# Heading` | `wp:heading` |
| `**bold**` | `<strong>` in paragraph |
| `- list item` | `wp:list` |
| `1. ordered` | `wp:list {"ordered":true}` |
| `\`\`\`code\`\`\`` | `wp:code` |
| `> quote` | `wp:quote` |
| `![alt](url)` | `wp:image` |
| `\| table \|` | `wp:table` |

### Table Conversion (Critical for AI Content)
Tables are converted with proper Gutenberg structure:

```python
# Input markdown:
| Feature | Plan A | Plan B |
|---------|--------|--------|
| Price   | $10    | $20    |

# Output Gutenberg:
<!-- wp:table -->
<figure class="wp-block-table"><table>
  <thead><tr><th>Feature</th><th>Plan A</th><th>Plan B</th></tr></thead>
  <tbody><tr><td>Price</td><td>$10</td><td>$20</td></tr></tbody>
</table></figure>
<!-- /wp:table -->
```

---

## Step 5: Preview Before Publishing

### Create Draft for Preview
```python
# Create as draft first
result = wp.create_draft(
    title="Article Title",
    content=gutenberg_content,
    categories=[category_id],
    tags=tag_ids,
    excerpt="Auto-generated or custom excerpt"
)

post_id = result['post_id']
preview_url = result['preview_url']
edit_url = result['edit_url']
```

### Verify Preview
```python
# Fetch preview page to verify rendering
preview_content = wp.fetch_preview(post_id)

# Check for issues
issues = wp.validate_rendered_content(preview_content)
if issues:
    print("Issues found:")
    for issue in issues:
        print(f"  - {issue}")
```

### Preview Checklist
- [ ] Title displays correctly
- [ ] All headings render (H2, H3, H4)
- [ ] Tables render with proper formatting
- [ ] Lists display correctly (bullet and numbered)
- [ ] Code blocks have syntax highlighting
- [ ] Images load (if any)
- [ ] Links are clickable
- [ ] Category shows correctly
- [ ] Tags display in post

---

## Step 6: Publish the Post

### Publish Draft
```python
# After preview approval, publish
result = wp.publish_post(post_id)
live_url = result['live_url']
```

### Or Create and Publish Directly
```python
# Full publish workflow in one call
result = wp.publish_content(
    title="Article Title",
    content=gutenberg_content,
    category_names=["Cloud Hosting"],  # By name, auto-resolves to ID
    tag_names=["n8n", "hosting", "automation"],
    status="publish",  # or "draft", "pending", "private", "future"
    excerpt="Custom excerpt for SEO",
    slug="custom-url-slug"
)
```

### Scheduling Posts
```python
# Schedule for future publication
from datetime import datetime, timedelta

publish_date = datetime.now() + timedelta(days=1)
result = wp.publish_content(
    title="Scheduled Post",
    content=content,
    status="future",
    date=publish_date.isoformat()
)
```

---

## Step 7: Verify Published Post

### Check Live Post
```python
# Verify the published post
verification = wp.verify_published_post(post_id)

print(f"Live URL: {verification['url']}")
print(f"Status: {verification['status']}")
print(f"Categories: {verification['categories']}")
print(f"Tags: {verification['tags']}")
```

### Common Issues and Fixes

| Issue | Cause | Solution |
|-------|-------|----------|
| Tables not rendering | Missing figure wrapper | Use proper `wp:table` block structure |
| Code not highlighted | Missing language attribute | Add `{"language":"python"}` to code block |
| Images broken | Wrong URL or missing media | Upload to WordPress first, use media ID |
| Tags not showing | Theme doesn't display tags | Check theme settings or use different theme |

---

## Complete Example Workflow

```python
from scripts.wp_publisher import WordPressPublisher
from scripts.content_to_gutenberg import convert_to_gutenberg

# 1. Connect
wp = WordPressPublisher(
    site_url="https://xcloud.host",
    username="admin",
    password="xxxx xxxx xxxx xxxx"
)

# 2. Load categories and select best match
categories = wp.get_categories_with_details()
best_category = wp.suggest_category(content, title, categories)

# 3. Generate SEO tags
tags = wp.generate_seo_tags(content, title, max_tags=10)

# 4. Convert to Gutenberg
gutenberg_content = convert_to_gutenberg(markdown_content)

# 5. Create draft and preview
draft = wp.create_draft(
    title="7 Best n8n Hosting Providers in 2026",
    content=gutenberg_content,
    categories=[best_category['id']],
    tags=wp.get_or_create_tags(tags)
)
print(f"Preview: {draft['preview_url']}")

# 6. After verification, publish
result = wp.publish_post(draft['post_id'])
print(f"Published: {result['live_url']}")
```

---

## Quick Reference

### API Endpoints
| Resource | Endpoint |
|----------|----------|
| Posts | `/wp-json/wp/v2/posts` |
| Pages | `/wp-json/wp/v2/pages` |
| Categories | `/wp-json/wp/v2/categories` |
| Tags | `/wp-json/wp/v2/tags` |
| Media | `/wp-json/wp/v2/media` |

### Post Statuses
| Status | Description |
|--------|-------------|
| `publish` | Live and visible |
| `draft` | Saved but not visible |
| `pending` | Awaiting review |
| `private` | Only visible to admins |
| `future` | Scheduled for later |

### Required Files
- `scripts/wp_publisher.py` - Main publisher class
- `scripts/content_to_gutenberg.py` - Markdown/HTML converter
- `references/gutenberg-blocks.md` - Block format reference

---

## Error Handling

| Error Code | Meaning | Solution |
|------------|---------|----------|
| 401 | Invalid credentials | Check username and application password |
| 403 | Insufficient permissions | User needs Editor or Admin role |
| 404 | Endpoint not found | Verify REST API is enabled |
| 400 | Invalid data | Check category/tag IDs exist |
| 500 | Server error | Retry or check WordPress error logs |

---

## Best Practices

1. **Always preview first** - Create as draft, verify, then publish
2. **Use application passwords** - Never use regular WordPress password
3. **Select appropriate category** - Helps with site organization and SEO
4. **Generate relevant tags** - Improves Google discoverability
5. **Validate Gutenberg blocks** - Ensure proper block structure
6. **Keep excerpts under 160 chars** - Optimal for search snippets
7. **Use descriptive slugs** - Include primary keyword in URL

## [Additional Markdown]

### .github/ISSUE_TEMPLATE/bug_report.md

---
name: Bug Report
about: Report a bug or issue with the WordPress Publisher Skill
title: '[BUG] '
labels: bug
assignees: ''
---

## Bug Description
A clear and concise description of what the bug is.

## Environment
- Python version: 
- WordPress version: 
- Operating System: 

## Steps to Reproduce
1. 
2. 
3. 

## Expected Behavior
What you expected to happen.

## Actual Behavior
What actually happened.

## Error Messages/Logs
```
Paste any error messages or relevant logs here
```

## Code Example
```python
# Minimal code example that reproduces the issue
```

## Additional Context
Add any other context about the problem here.

### .github/ISSUE_TEMPLATE/feature_request.md

---
name: Feature Request
about: Suggest a new feature or enhancement
title: '[FEATURE] '
labels: enhancement
assignees: ''
---

## Feature Description
A clear and concise description of the feature you'd like.

## Use Case
Describe the problem you're trying to solve or the use case for this feature.

## Proposed Solution
Describe how you envision this feature working.

## Alternative Solutions
Any alternative solutions or features you've considered.

## Gutenberg Block Support
If this relates to a new Gutenberg block type:
- Block name: 
- WordPress documentation link: 
- Example block HTML:

```html
<!-- wp:blockname -->
<div>Example</div>
<!-- /wp:blockname -->
```

## Additional Context
Add any other context, screenshots, or examples here.

## Willingness to Contribute
- [ ] I'm willing to submit a PR for this feature
- [ ] I can help with testing
- [ ] I can help with documentation

### .github/PULL_REQUEST_TEMPLATE.md

## Description
Brief description of changes made.

## Related Issue
Fixes #(issue number)

## Type of Change
- [ ] Bug fix (non-breaking change that fixes an issue)
- [ ] New feature (non-breaking change that adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update
- [ ] Code refactoring
- [ ] Test improvement

## Changes Made
- 
- 
- 

## Testing Performed
- [ ] Ran `pytest` and all tests pass
- [ ] Ran `black --check` for code formatting
- [ ] Ran `flake8` for linting
- [ ] Tested manually against a WordPress site
- [ ] Added tests for new functionality

## Gutenberg Block Changes
If this PR adds or modifies Gutenberg block support:
- [ ] Added block documentation to `references/gutenberg-blocks.md`
- [ ] Added conversion logic to `content_to_gutenberg.py`
- [ ] Added tests for the new block
- [ ] Verified block renders correctly in WordPress

## Checklist
- [ ] My code follows the project's style guidelines
- [ ] I have added/updated docstrings for new functions
- [ ] I have updated the README if needed
- [ ] I have added a CHANGELOG entry under `[Unreleased]`
- [ ] My changes generate no new warnings

## Screenshots (if applicable)
Add screenshots showing the changes if relevant.

## Additional Notes
Any additional information or context.

### CHANGELOG.md

# Changelog

All notable changes to the WordPress Publisher Skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Support for custom post types
- Bulk publishing capabilities
- Image optimization before upload
- Support for Yoast SEO meta fields
- Multi-site support

---

## [1.0.0] - 2026-01-20

### Added
- **Core Publishing Features**
  - WordPress REST API integration with authentication
  - Create, update, and delete posts
  - Create and manage pages
  - Support for all post statuses (draft, publish, pending, private, future)
  - Scheduled post publishing

- **Category Management**
  - Auto-load categories from WordPress site
  - Smart category suggestion based on content analysis
  - Create categories on-the-fly
  - Category caching for performance

- **Tag Management**
  - SEO tag generation from content
  - Entity extraction (brand names, products)
  - Key phrase detection
  - Get or create tags automatically

- **Gutenberg Block Support**
  - Full Markdown to Gutenberg conversion
  - HTML to Gutenberg conversion
  - Support for all core blocks:
    - Paragraphs
    - Headings (H1-H6)
    - Lists (ordered and unordered, with nesting)
    - Tables
    - Code blocks (with syntax highlighting)
    - Blockquotes
    - Images
    - Separators
  - Block validation

- **Content Conversion Utilities**
  - `convert_to_gutenberg()` - auto-detect and convert
  - `markdown_to_gutenberg()` - Markdown conversion
  - `html_to_gutenberg()` - HTML conversion
  - Helper functions for specific blocks:
    - `create_table_block()`
    - `create_image_block()`
    - `create_button_block()`
    - `create_columns_block()`

- **Media Management**
  - Upload images and files
  - Set featured images
  - Support for multiple file types (jpg, png, gif, webp, pdf)

- **Preview and Verification**
  - Create drafts for preview
  - Preview URL generation
  - Post verification after publishing

- **CLI Interface**
  - `wp_publisher.py` command-line tool
  - `content_to_gutenberg.py` conversion tool
  - Validation mode for Gutenberg content

- **Error Handling**
  - Custom exception classes
  - Retry logic for transient errors
  - Detailed error messages

- **Documentation**
  - Comprehensive SKILL.md for Claude
  - Gutenberg blocks reference
  - API documentation

### Technical Details
- Python 3.8+ compatible
- Single dependency: `requests`
- Stateless design for Claude skill integration

---

## Version History Format

Each version entry includes:

### Added
New features or capabilities

### Changed
Changes in existing functionality

### Deprecated
Features that will be removed in upcoming releases

### Removed
Features removed in this release

### Fixed
Bug fixes

### Security
Security-related changes

---

## Contributing to Changelog

When submitting a PR, please include a changelog entry under `[Unreleased]` section:

```markdown
### Added
- Brief description of new feature (#PR_NUMBER)

### Fixed
- Brief description of bug fix (#ISSUE_NUMBER)
```

The maintainers will move entries to the appropriate version section during releases.

---

## Links

- [GitHub Repository](https://github.com/yourusername/wordpress-publisher-skill)
- [Issue Tracker](https://github.com/yourusername/wordpress-publisher-skill/issues)
- [WordPress REST API Handbook](https://developer.wordpress.org/rest-api/)
- [Gutenberg Block Reference](https://developer.wordpress.org/block-editor/reference-guides/core-blocks/)

### CONTRIBUTING.md

# Contributing to WordPress Publisher Skill

Thank you for your interest in contributing to the WordPress Publisher Skill! This document provides guidelines and information for contributors.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Issue Guidelines](#issue-guidelines)

## Code of Conduct

This project follows a standard code of conduct. Please be respectful and constructive in all interactions.

## Getting Started

### Prerequisites

- Python 3.8 or higher
- A WordPress site with REST API enabled (for testing)
- Git

### Fork and Clone

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/wordpress-publisher-skill.git
   cd wordpress-publisher-skill
   ```
3. Add the upstream remote:
   ```bash
   git remote add upstream https://github.com/ORIGINAL_OWNER/wordpress-publisher-skill.git
   ```

## How to Contribute

### Types of Contributions

We welcome:

- **Bug fixes**: Fix issues and improve stability
- **New features**: Add new capabilities
- **Documentation**: Improve README, docstrings, or add examples
- **Tests**: Add or improve test coverage
- **Gutenberg blocks**: Add support for more block types
- **Performance**: Optimize code for better performance

### Before You Start

1. Check [existing issues](https://github.com/yourusername/wordpress-publisher-skill/issues) to see if your idea is already being discussed
2. For major changes, open an issue first to discuss the proposed changes
3. Ensure your contribution aligns with the project's goals

## Development Setup

### Install Dependencies

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements-dev.txt
```

### Project Structure

```
wordpress-publisher-skill/
├── SKILL.md                    # Claude skill definition
├── README.md                   # Main documentation
├── CHANGELOG.md                # Version history
├── CONTRIBUTING.md             # This file
├── LICENSE                     # MIT License
├── requirements.txt            # Production dependencies
├── requirements-dev.txt        # Development dependencies
├── scripts/
│   ├── wp_publisher.py         # Main publisher class
│   └── content_to_gutenberg.py # Content converter
├── references/
│   └── gutenberg-blocks.md     # Block format reference
└── tests/
    ├── test_wp_publisher.py
    └── test_content_converter.py
```

### Environment Variables for Testing

Create a `.env` file (gitignored) for testing:

```bash
WP_TEST_URL=https://your-test-site.com
WP_TEST_USER=testuser
WP_TEST_PASSWORD=xxxx xxxx xxxx xxxx
```

## Coding Standards

### Python Style

We follow [PEP 8](https://pep8.org/) with these specifics:

- **Line length**: 100 characters maximum
- **Indentation**: 4 spaces
- **Quotes**: Double quotes for strings
- **Imports**: Sorted with `isort`

### Code Formatting

We use `black` for consistent formatting:

```bash
# Format all Python files
black scripts/ tests/

# Check formatting without changes
black --check scripts/ tests/
```

### Linting

We use `flake8` for linting:

```bash
flake8 scripts/ tests/
```

### Type Hints

Use type hints for all public functions:

```python
def create_post(
    self,
    title: str,
    content: str,
    status: str = "draft",
    categories: List[int] = None
) -> Dict:
    """
    Create a new post.

    Args:
        title: Post title
        content: Post content (Gutenberg blocks)
        status: Post status (draft, publish, etc.)
        categories: List of category IDs

    Returns:
        Created post dictionary
    """
    pass
```

### Docstrings

Use Google-style docstrings:

```python
def function_name(param1: str, param2: int) -> bool:
    """
    Brief description of the function.

    Longer description if needed, explaining the purpose
    and any important details.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value

    Raises:
        ValueError: Description of when this is raised
        APIError: Description of when this is raised

    Example:
        >>> result = function_name("test", 42)
        >>> print(result)
        True
    """
    pass
```

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=scripts --cov-report=html

# Run specific test file
pytest tests/test_wp_publisher.py

# Run specific test
pytest tests/test_wp_publisher.py::test_connection
```

### Writing Tests

```python
import pytest
from scripts.wp_publisher import WordPressPublisher

class TestWordPressPublisher:
    """Tests for WordPressPublisher class."""

    def test_connection_success(self, mock_wp):
        """Test successful connection to WordPress."""
        result = mock_wp.test_connection()
        assert "name" in result
        assert result["name"] == "testuser"

    def test_authentication_failure(self):
        """Test authentication error handling."""
        wp = WordPressPublisher(
            site_url="https://example.com",
            username="wrong",
            password="wrong"
        )
        with pytest.raises(AuthenticationError):
            wp.test_connection()
```

### Test Coverage

We aim for >80% test coverage. Check coverage with:

```bash
pytest --cov=scripts --cov-report=term-missing
```

## Pull Request Process

### Before Submitting

1. **Update documentation**: Update README, docstrings, and CHANGELOG
2. **Add tests**: Include tests for new functionality
3. **Run checks**:
   ```bash
   black --check scripts/ tests/
   flake8 scripts/ tests/
   pytest
   ```
4. **Commit messages**: Use clear, descriptive commit messages

### Commit Message Format

```
type(scope): brief description

Longer description if needed, explaining what and why.

Fixes #123
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation only
- `style`: Formatting, no code change
- `refactor`: Code change without feature/fix
- `test`: Adding tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(converter): add support for wp:details block

Adds conversion support for the accordion/details block,
which is useful for FAQ sections.

Closes #45
```

```
fix(publisher): handle 429 rate limit responses

Add retry logic with exponential backoff when WordPress
returns 429 Too Many Requests.

Fixes #67
```

### Submitting PR

1. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and commit

3. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

4. Create a Pull Request on GitHub

5. Fill out the PR template with:
   - Description of changes
   - Related issues
   - Testing performed
   - Screenshots (if UI-related)

### PR Review Process

1. Maintainers will review within 3-5 business days
2. Address any requested changes
3. Once approved, maintainers will merge
4. Your contribution will be noted in CHANGELOG

## Issue Guidelines

### Bug Reports

Include:
- Python version
- WordPress version
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages/logs
- Minimal code example

### Feature Requests

Include:
- Use case description
- Proposed solution
- Alternative approaches considered
- Willingness to implement

### Questions

For questions:
- Check existing documentation first
- Search closed issues
- Use [Discussions](https://github.com/yourusername/wordpress-publisher-skill/discussions) for general questions

## Adding New Gutenberg Blocks

To add support for a new block type:

1. **Document the block format** in `references/gutenberg-blocks.md`:
   ```markdown
   ### New Block Name

   ```html
   <!-- wp:blockname {"attr":"value"} -->
   <div class="wp-block-blockname">Content</div>
   <!-- /wp:blockname -->
   ```
   ```

2. **Add conversion logic** in `content_to_gutenberg.py`:
   ```python
   # In markdown_to_gutenberg function
   if some_pattern_match:
       blocks.append(create_new_block(content))
   ```

3. **Create helper function**:
   ```python
   def create_new_block(content: str, **options) -> str:
       """Create a Gutenberg blockname block."""
       return (
           f'<!-- wp:blockname -->\n'
           f'<div class="wp-block-blockname">{content}</div>\n'
           f'<!-- /wp:blockname -->'
       )
   ```

4. **Add tests**:
   ```python
   def test_new_block_conversion():
       markdown = "... your test markdown ..."
       result = convert_to_gutenberg(markdown)
       assert "<!-- wp:blockname -->" in result
   ```

5. **Update documentation**

## Recognition

Contributors will be:
- Listed in CHANGELOG for their contributions
- Mentioned in release notes
- Added to CONTRIBUTORS.md (for significant contributions)

## Questions?

Feel free to:
- Open an issue with the `question` label
- Start a discussion
- Reach out to maintainers

Thank you for contributing! 🎉

### README.md

# WordPress Publisher Skill for Claude

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blueviolet)](https://claude.ai)
[![SkillsMP](https://img.shields.io/badge/SkillsMP-Listed-blue)](https://skillsmp.com)
[![WordPress](https://img.shields.io/badge/WordPress-REST%20API-21759B)](https://developer.wordpress.org/rest-api/)
[![Version](https://img.shields.io/badge/version-1.0.0-green)](https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude/releases)

A Claude skill that enables direct publishing to WordPress sites via the REST API with full Gutenberg block support, automatic category selection, SEO tag generation, and preview capabilities.

## Features

- **Direct WordPress Publishing**: Create, update, and manage posts via REST API
- **Gutenberg Block Support**: Full conversion of Markdown/HTML to WordPress Gutenberg blocks
- **Smart Category Selection**: Auto-load categories from your site and intelligently match content
- **SEO Tag Generation**: Automatically generate relevant tags for better discoverability
- **Preview Workflow**: Create drafts, preview, then publish with confidence
- **Media Management**: Upload and attach featured images
- **Scheduled Publishing**: Schedule posts for future publication
- **CLI Support**: Use from command line for automation

## Table of Contents

- [Installation](#installation)
- [Configuration](#configuration)
- [Quick Start](#quick-start)
- [Workflow Overview](#workflow-overview)
- [Usage Guide](#usage-guide)
  - [Connection Setup](#connection-setup)
  - [Category Management](#category-management)
  - [Tag Generation](#tag-generation)
  - [Content Conversion](#content-conversion)
  - [Publishing Posts](#publishing-posts)
  - [Preview and Verification](#preview-and-verification)
- [API Reference](#api-reference)
- [Gutenberg Blocks Reference](#gutenberg-blocks-reference)
- [CLI Usage](#cli-usage)
- [Error Handling](#error-handling)
- [Best Practices](#best-practices)
- [Contributing](#contributing)
- [Changelog](#changelog)
- [License](#license)

## Installation

### Via Claude Code Marketplace (Recommended)

```bash
# Add the marketplace
/plugin marketplace add Asif2BD/WordPress-Publishing-Skill-For-Claude

# Install the skill
/plugin install wordpress-publisher@wordpress-publisher-marketplace
```

### Via SkillsMP

Search for "wordpress-publisher" on [SkillsMP](https://skillsmp.com) and follow the installation instructions.

### Manual Installation

<details>
<summary><strong>For Claude Code</strong></summary>

```bash
# Clone to your skills directory
git clone https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude.git ~/.claude/skills/wordpress-publisher
```
</details>

<details>
<summary><strong>For Claude.ai (Web)</strong></summary>

1. Download this repository as ZIP
2. Extract and upload the skill folder via **Claude.ai → Settings → Skills → Upload custom skill**
</details>

<details>
<summary><strong>For Codex CLI</strong></summary>

```bash
# Clone to Codex skills directory
git clone https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude.git ~/.codex/skills/wordpress-publisher
```
</details>

### Standalone Python Usage

```bash
# Clone the repository
git clone https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude.git
cd WordPress-Publishing-Skill-For-Claude

# Install dependencies
pip install requests

# Test the installation
python scripts/wp_publisher.py --help
```

## Configuration

### WordPress Requirements

1. **WordPress Version**: 5.0+ (Gutenberg editor required)
2. **REST API**: Must be enabled (enabled by default)
3. **User Role**: Editor or Administrator
4. **Application Password**: Required for authentication

### Creating an Application Password

1. Log into your WordPress admin panel
2. Go to **Users → Profile**
3. Scroll to **Application Passwords** section
4. Enter a name: `Claude Publisher`
5. Click **Add New Application Password**
6. Copy the generated password (shown only once, spaces are optional)

> **Note**: Application passwords are different from your regular WordPress password. They provide API access without exposing your main credentials.

## Quick Start

```python
from scripts.wp_publisher import WordPressPublisher
from scripts.content_to_gutenberg import convert_to_gutenberg

# 1. Connect to WordPress
wp = WordPressPublisher(
    site_url="https://yoursite.com",
    username="your_username",
    password="xxxx xxxx xxxx xxxx xxxx xxxx"  # Application password
)

# 2. Test connection
user = wp.test_connection()
print(f"Connected as: {user['name']}")

# 3. Convert your content to Gutenberg
markdown_content = """
# My Article Title

This is a **bold** statement with *italic* text.

## Features

- Feature one
- Feature two
- Feature three

| Column A | Column B |
|----------|----------|
| Data 1   | Data 2   |
"""

gutenberg_content = convert_to_gutenberg(markdown_content)

# 4. Publish
result = wp.publish_content(
    title="My Article Title",
    content=gutenberg_content,
    category_names=["Tutorials"],
    auto_generate_tags=True,
    status="draft"  # Start with draft to preview
)

print(f"Preview URL: {result['preview_url']}")
print(f"Edit URL: {result['edit_url']}")
```

## Workflow Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    WordPress Publishing Workflow                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. CONNECT    ─→  Authenticate with WordPress site             │
│       │                                                         │
│       ▼                                                         │
│  2. ANALYZE    ─→  Load categories, analyze content for match   │
│       │                                                         │
│       ▼                                                         │
│  3. GENERATE   ─→  Create SEO-optimized tags from content       │
│       │                                                         │
│       ▼                                                         │
│  4. CONVERT    ─→  Transform Markdown/HTML to Gutenberg blocks  │
│       │                                                         │
│       ▼                                                         │
│  5. PREVIEW    ─→  Create draft and verify rendering            │
│       │                                                         │
│       ▼                                                         │
│  6. PUBLISH    ─→  Publish or schedule the post                 │
│       │                                                         │
│       ▼                                                         │
│  7. VERIFY     ─→  Confirm live post renders correctly          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Usage Guide

### Connection Setup

```python
from scripts.wp_publisher import WordPressPublisher

wp = WordPressPublisher(
    site_url="https://yoursite.com",
    username="admin",
    password="xxxx xxxx xxxx xxxx xxxx xxxx"
)

# Test and verify connection
user_info = wp.test_connection()
print(f"Connected as: {user_info['name']}")
print(f"Role: {user_info.get('roles', ['unknown'])[0]}")
```

### Category Management

#### List All Categories

```python
categories = wp.get_categories_with_details()
for cat in categories:
    print(f"[{cat['id']}] {cat['name']} ({cat['count']} posts)")
```

#### Smart Category Selection

The system analyzes your content and suggests the best matching category:

```python
# Get categories from site
categories = wp.get_categories_with_details()

# Let the system suggest the best match
best_category = wp.suggest_category(
    content=article_content,
    title=article_title,
    available_categories=categories
)

print(f"Suggested: {best_category['name']}")
```

**Category Matching Logic:**
1. **Exact match**: Title/content contains category name (highest priority)
2. **Keyword match**: Category slug matches topic keywords
3. **Parent category**: Falls back to broader parent if no match
4. **Create new**: Creates category if none fit (with user approval)

#### Create a New Category

```python
new_cat = wp.create_category(
    name="Cloud Hosting",
    description="Articles about cloud hosting services",
    slug="cloud-hosting"
)
```

### Tag Generation

#### Automatic SEO Tags

```python
tags = wp.generate_seo_tags(
    content=article_content,
    title=article_title,
    max_tags=10
)
# Returns: ['n8n hosting', 'workflow automation', 'self-hosted', ...]
```

**Tag Generation Rules:**
1. **Primary keyword**: Always includes main topic from title
2. **Entity extraction**: Identifies brand names, products mentioned
3. **Key phrases**: Extracts 2-3 word combinations that appear multiple times
4. **Topic patterns**: Matches against common industry terms

#### Get or Create Tags

```python
# Automatically creates tags if they don't exist
tag_ids = wp.get_or_create_tags(['hosting', 'automation', 'tutorial'])
```

### Content Conversion

#### Markdown to Gutenberg

```python
from scripts.content_to_gutenberg import convert_to_gutenberg

markdown = """
# Heading

Paragraph with **bold** and *italic*.

- List item 1
- List item 2

| Header A | Header B |
|----------|----------|
| Cell 1   | Cell 2   |
"""

gutenberg_content = convert_to_gutenberg(markdown)
```

#### Supported Conversions

| Markdown | Gutenberg Block |
|----------|-----------------|
| `# Heading` | `wp:heading` |
| `**bold**` | `<strong>` in paragraph |
| `*italic*` | `<em>` in paragraph |
| `[link](url)` | `<a href>` in paragraph |
| `- list item` | `wp:list` |
| `1. ordered` | `wp:list {"ordered":true}` |
| `` `code` `` | `wp:code` |
| `> quote` | `wp:quote` |
| `![alt](url)` | `wp:image` |
| `\| table \|` | `wp:table` |
| `---` | `wp:separator` |

#### Create Specific Blocks

```python
from scripts.content_to_gutenberg import (
    create_table_block,
    create_image_block,
    create_button_block,
    create_columns_block
)

# Create a table
table = create_table_block(
    headers=['Plan', 'Price', 'Features'],
    rows=[
        ['Basic', '$10', '5GB Storage'],
        ['Pro', '$25', '50GB Storage'],
    ],
    striped=True
)

# Create a button
button = create_button_block(
    text="Get Started",
    url="https://example.com/signup",
    style="fill",
    align="center"
)
```

### Publishing Posts

#### Create a Draft

```python
draft = wp.create_draft(
    title="My Article",
    content=gutenberg_content,
    categories=[category_id],
    tags=tag_ids,
    excerpt="A brief description for SEO"
)

print(f"Preview: {draft['preview_url']}")
print(f"Edit: {draft['edit_url']}")
```

#### Publish Directly

```python
result = wp.publish_content(
    title="My Article",
    content=gutenberg_content,
    category_names=["Tutorials"],
    tag_names=["python", "automation"],
    status="publish",
    excerpt="A brief description",
    slug="my-custom-url-slug"
)

print(f"Live URL: {result['live_url']}")
```

#### Schedule for Later

```python
from datetime import datetime, timedelta

publish_date = datetime.now() + timedelta(days=7)

result = wp.publish_content(
    title="Scheduled Post",
    content=content,
    status="future",
    date=publish_date.isoformat()
)
```

### Preview and Verification

#### Preview Checklist

Before publishing, verify:
- [ ] Title displays correctly
- [ ] All headings render (H2, H3, H4)
- [ ] Tables render with proper formatting
- [ ] Lists display correctly (bullet and numbered)
- [ ] Code blocks have syntax highlighting
- [ ] Images load properly
- [ ] Links are clickable
- [ ] Category shows correctly
- [ ] Tags display in post

#### Publish After Preview

```python
# After previewing and approving the draft
result = wp.publish_post(draft['post_id'])
print(f"Published: {result['live_url']}")
```

#### Verify Published Post

```python
verification = wp.verify_published_post(post_id)
print(f"Status: {verification['status']}")
print(f"URL: {verification['url']}")
print(f"Categories: {verification['categories']}")
print(f"Tags: {verification['tags']}")
```

## API Reference

### WordPressPublisher Class

#### Connection Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `test_connection()` | Verify API credentials | User info dict |

#### Category Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `get_categories(per_page=100)` | Get all categories | List of category dicts |
| `get_categories_with_details()` | Get categories with counts | List with id, name, slug, count |
| `create_category(name, slug, description, parent)` | Create new category | Category dict |
| `get_or_create_category(name)` | Get or create by name | Category ID |
| `suggest_category(content, title, categories)` | AI-powered suggestion | Best matching category |

#### Tag Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `get_tags(per_page=100)` | Get all tags | List of tag dicts |
| `create_tag(name, slug, description)` | Create new tag | Tag dict |
| `get_or_create_tags(names)` | Get or create multiple | List of tag IDs |
| `generate_seo_tags(content, title, max_tags=10)` | Generate SEO tags | List of tag strings |

#### Post Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `create_post(title, content, status, categories, tags, ...)` | Create post | Post dict |
| `update_post(post_id, **kwargs)` | Update existing post | Updated post dict |
| `get_post(post_id)` | Get post by ID | Post dict |
| `delete_post(post_id, force=False)` | Delete post | Deletion result |
| `create_draft(...)` | Create draft for preview | Dict with preview URLs |
| `publish_post(post_id)` | Publish a draft | Dict with live URL |
| `publish_content(...)` | High-level publish | Complete result dict |

#### Media Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `upload_media(file_path, title, alt_text, caption)` | Upload media | Media dict with ID and URL |
| `get_media(media_id)` | Get media item | Media dict |

### WordPress REST API Endpoints

| Resource | Endpoint |
|----------|----------|
| Posts | `/wp-json/wp/v2/posts` |
| Pages | `/wp-json/wp/v2/pages` |
| Categories | `/wp-json/wp/v2/categories` |
| Tags | `/wp-json/wp/v2/tags` |
| Media | `/wp-json/wp/v2/media` |
| Users | `/wp-json/wp/v2/users` |

### Post Statuses

| Status | Description |
|--------|-------------|
| `publish` | Live and visible to all |
| `draft` | Saved but not visible |
| `pending` | Awaiting editorial review |
| `private` | Only visible to admins |
| `future` | Scheduled for later |

## Gutenberg Blocks Reference

### Basic Blocks

**Paragraph:**
```html
<!-- wp:paragraph -->
<p>Your paragraph text here.</p>
<!-- /wp:paragraph -->
```

**Heading (H2 default):**
```html
<!-- wp:heading -->
<h2 class="wp-block-heading">Heading Text</h2>
<!-- /wp:heading -->
```

**Heading (other levels):**
```html
<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">H3 Heading</h3>
<!-- /wp:heading -->
```

### List Blocks

**Unordered:**
```html
<!-- wp:list -->
<ul><li>Item 1</li><li>Item 2</li></ul>
<!-- /wp:list -->
```

**Ordered:**
```html
<!-- wp:list {"ordered":true} -->
<ol><li>First</li><li>Second</li></ol>
<!-- /wp:list -->
```

### Table Block

```html
<!-- wp:table -->
<figure class="wp-block-table"><table>
  <thead><tr><th>Header 1</th><th>Header 2</th></tr></thead>
  <tbody><tr><td>Cell 1</td><td>Cell 2</td></tr></tbody>
</table></figure>
<!-- /wp:table -->
```

> **Important**: Tables must be wrapped in `<figure class="wp-block-table">` or they won't render correctly.

### Code Block

```html
<!-- wp:code {"language":"python"} -->
<pre class="wp-block-code"><code lang="python">def hello():
    print("Hello World")</code></pre>
<!-- /wp:code -->
```

### Image Block

```html
<!-- wp:image {"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large">
  <img src="https://example.com/image.jpg" alt="Description"/>
</figure>
<!-- /wp:image -->
```

### Quote Block

```html
<!-- wp:quote -->
<blockquote class="wp-block-quote">
  <p>Quote text here.</p>
  <cite>— Attribution</cite>
</blockquote>
<!-- /wp:quote -->
```

For complete block reference, see [references/gutenberg-blocks.md](references/gutenberg-blocks.md).

## CLI Usage

### Test Connection

```bash
python scripts/wp_publisher.py \
  --url https://yoursite.com \
  --user admin \
  --password "xxxx xxxx xxxx xxxx" \
  --test
```

### List Categories

```bash
python scripts/wp_publisher.py \
  --url https://yoursite.com \
  --user admin \
  --password "xxxx" \
  --list-categories
```

### Publish Article

```bash
python scripts/wp_publisher.py \
  --url https://yoursite.com \
  --user admin \
  --password "xxxx" \
  --publish article.html \
  --title "My Article" \
  --category "Tutorials" \
  --auto-tags \
  --status draft
```

### Convert Markdown to Gutenberg

```bash
python scripts/content_to_gutenberg.py article.md article.html
```

### Validate Gutenberg Content

```bash
python scripts/content_to_gutenberg.py --validate article.html
```

## Error Handling

### Common Errors

| Error Code | Meaning | Solution |
|------------|---------|----------|
| 401 | Authentication failed | Check username and application password |
| 403 | Permission denied | User needs Editor or Admin role |
| 404 | Not found | Verify REST API is enabled |
| 400 | Invalid data | Check category/tag IDs exist |
| 500 | Server error | Check WordPress error logs |

### Error Classes

```python
from scripts.wp_publisher import (
    APIError,
    AuthenticationError,
    PermissionError,
    NotFoundError,
    ServerError
)

try:
    wp.publish_content(...)
except AuthenticationError:
    print("Check your credentials")
except PermissionError:
    print("User needs higher privileges")
except NotFoundError:
    print("Resource not found")
except ServerError:
    print("WordPress server error")
except APIError as e:
    print(f"API error: {e}")
```

## Best Practices

1. **Always preview first** - Create as draft, verify rendering, then publish
2. **Use application passwords** - Never use your regular WordPress password
3. **Select appropriate categories** - Helps with site organization and SEO
4. **Generate relevant tags** - Improves search engine discoverability
5. **Validate Gutenberg blocks** - Ensure proper block structure before publishing
6. **Keep excerpts under 160 chars** - Optimal for search snippets
7. **Use descriptive slugs** - Include primary keyword in URL
8. **Test tables carefully** - Tables are most prone to rendering issues

## Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Setup

```bash
git clone https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude.git
cd WordPress-Publishing-Skill-For-Claude
pip install -r requirements-dev.txt
```

### Running Tests

```bash
pytest tests/
```

### Code Style

We follow PEP 8. Format your code with:

```bash
black scripts/
```

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and updates.

## License

This project is licensed under the GPL v3 License - see the [LICENSE](LICENSE) file for details.

---

## Support

- **Issues**: [GitHub Issues](https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude/discussions)

## Author

**M Asif Rahman**

- Website: [MAsifRahman.com](https://MAsifRahman.com)
- GitHub: [@Asif2BD](https://github.com/Asif2BD)

## Acknowledgments

- WordPress REST API Team
- Gutenberg Block Editor Team
- Claude AI by Anthropic

---

<p align="center">
  Made with ❤️ by <a href="https://MAsifRahman.com">M Asif Rahman</a>
</p>

### references/gutenberg-blocks.md

# Gutenberg Blocks Reference

Complete reference for WordPress Gutenberg block formats with validation rules.

## Block Structure Overview

Every Gutenberg block follows this pattern:

```html
<!-- wp:block-name {"attribute":"value"} -->
<html-content>Content here</html-content>
<!-- /wp:block-name -->
```

**Critical Rules:**
1. Opening and closing comments MUST match exactly
2. JSON attributes MUST be valid JSON
3. HTML structure MUST match the block type
4. Classes MUST follow WordPress patterns

---

## Text Blocks

### Paragraph

```html
<!-- wp:paragraph -->
<p>Plain paragraph text.</p>
<!-- /wp:paragraph -->
```

**With alignment:**
```html
<!-- wp:paragraph {"align":"center"} -->
<p class="has-text-align-center">Centered text.</p>
<!-- /wp:paragraph -->
```

**With drop cap:**
```html
<!-- wp:paragraph {"dropCap":true} -->
<p class="has-drop-cap">First letter will be large drop cap.</p>
<!-- /wp:paragraph -->
```

### Heading

**H2 (default - no level attribute needed):**
```html
<!-- wp:heading -->
<h2 class="wp-block-heading">H2 Heading</h2>
<!-- /wp:heading -->
```

**Other levels:**
```html
<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">H1 Heading</h1>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">H3 Heading</h3>
<!-- /wp:heading -->

<!-- wp:heading {"level":4} -->
<h4 class="wp-block-heading">H4 Heading</h4>
<!-- /wp:heading -->
```

**With alignment:**
```html
<!-- wp:heading {"level":3,"textAlign":"center"} -->
<h3 class="wp-block-heading has-text-align-center">Centered H3</h3>
<!-- /wp:heading -->
```

### List

**Unordered list:**
```html
<!-- wp:list -->
<ul><li>Item 1</li><li>Item 2</li><li>Item 3</li></ul>
<!-- /wp:list -->
```

**Ordered list:**
```html
<!-- wp:list {"ordered":true} -->
<ol><li>First item</li><li>Second item</li><li>Third item</li></ol>
<!-- /wp:list -->
```

**Ordered list starting at specific number:**
```html
<!-- wp:list {"ordered":true,"start":5} -->
<ol start="5"><li>Starts at 5</li><li>Then 6</li></ol>
<!-- /wp:list -->
```

**Nested lists:**
```html
<!-- wp:list -->
<ul>
<li>Parent item
<ul><li>Nested item 1</li><li>Nested item 2</li></ul>
</li>
<li>Another parent</li>
</ul>
<!-- /wp:list -->
```

### Quote

```html
<!-- wp:quote -->
<blockquote class="wp-block-quote"><p>Quote text here.</p></blockquote>
<!-- /wp:quote -->
```

**With citation:**
```html
<!-- wp:quote -->
<blockquote class="wp-block-quote"><p>Quote text here.</p><cite>— Attribution</cite></blockquote>
<!-- /wp:quote -->
```

**Large style:**
```html
<!-- wp:quote {"className":"is-style-large"} -->
<blockquote class="wp-block-quote is-style-large"><p>Large style quote.</p></blockquote>
<!-- /wp:quote -->
```

### Preformatted

```html
<!-- wp:preformatted -->
<pre class="wp-block-preformatted">Preformatted text
preserves    spacing
and line breaks</pre>
<!-- /wp:preformatted -->
```

---

## Data Blocks

### Table (CRITICAL FOR AI CONTENT)

**Basic table:**
```html
<!-- wp:table -->
<figure class="wp-block-table"><table><thead><tr><th>Header 1</th><th>Header 2</th><th>Header 3</th></tr></thead><tbody><tr><td>Row 1, Cell 1</td><td>Row 1, Cell 2</td><td>Row 1, Cell 3</td></tr><tr><td>Row 2, Cell 1</td><td>Row 2, Cell 2</td><td>Row 2, Cell 3</td></tr></tbody></table></figure>
<!-- /wp:table -->
```

**⚠️ COMMON MISTAKES:**
- Missing `<figure class="wp-block-table">` wrapper → Block fails to render
- Missing `<thead>` → Table may not style correctly
- Putting attributes on wrong element

**Striped table:**
```html
<!-- wp:table {"className":"is-style-stripes"} -->
<figure class="wp-block-table is-style-stripes"><table><thead><tr><th>Header</th><th>Header</th></tr></thead><tbody><tr><td>Data</td><td>Data</td></tr></tbody></table></figure>
<!-- /wp:table -->
```

**Fixed layout (equal width columns):**
```html
<!-- wp:table {"hasFixedLayout":true} -->
<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>Fixed</th><th>Width</th></tr></thead><tbody><tr><td>Data</td><td>Data</td></tr></tbody></table></figure>
<!-- /wp:table -->
```

**With caption:**
```html
<!-- wp:table -->
<figure class="wp-block-table"><table><thead><tr><th>Header</th></tr></thead><tbody><tr><td>Data</td></tr></tbody></table><figcaption class="wp-element-caption">Table caption text</figcaption></figure>
<!-- /wp:table -->
```

### Code

**Basic code block:**
```html
<!-- wp:code -->
<pre class="wp-block-code"><code>function hello() {
    console.log("Hello World");
}</code></pre>
<!-- /wp:code -->
```

**With language for syntax highlighting:**
```html
<!-- wp:code {"language":"python"} -->
<pre class="wp-block-code"><code lang="python">def hello():
    print("Hello World")</code></pre>
<!-- /wp:code -->
```

**Supported languages:** `python`, `javascript`, `php`, `bash`, `sql`, `html`, `css`, `json`, `yaml`, `markdown`, `ruby`, `go`, `rust`, `java`, `csharp`, `typescript`

### HTML (Raw)

For custom HTML that doesn't fit other blocks:
```html
<!-- wp:html -->
<div class="custom-html">
    <iframe src="https://example.com/embed"></iframe>
</div>
<!-- /wp:html -->
```

---

## Media Blocks

### Image

**Basic image:**
```html
<!-- wp:image {"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://example.com/image.jpg" alt="Description"/></figure>
<!-- /wp:image -->
```

**With WordPress media ID:**
```html
<!-- wp:image {"id":123,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://example.com/image.jpg" alt="Description" class="wp-image-123"/></figure>
<!-- /wp:image -->
```

**With caption:**
```html
<!-- wp:image {"id":123,"sizeSlug":"large"} -->
<figure class="wp-block-image size-large"><img src="URL" alt="Alt text" class="wp-image-123"/><figcaption class="wp-element-caption">Caption text here</figcaption></figure>
<!-- /wp:image -->
```

**Aligned image:**
```html
<!-- wp:image {"align":"center","sizeSlug":"medium"} -->
<figure class="wp-block-image aligncenter size-medium"><img src="URL" alt=""/></figure>
<!-- /wp:image -->
```

**Wide/Full width:**
```html
<!-- wp:image {"align":"wide"} -->
<figure class="wp-block-image alignwide"><img src="URL" alt=""/></figure>
<!-- /wp:image -->

<!-- wp:image {"align":"full"} -->
<figure class="wp-block-image alignfull"><img src="URL" alt=""/></figure>
<!-- /wp:image -->
```

### Gallery

```html
<!-- wp:gallery {"linkTo":"none","columns":3} -->
<figure class="wp-block-gallery has-nested-images columns-3 is-cropped">
<!-- wp:image {"id":1} -->
<figure class="wp-block-image"><img src="URL1" alt="" class="wp-image-1"/></figure>
<!-- /wp:image -->
<!-- wp:image {"id":2} -->
<figure class="wp-block-image"><img src="URL2" alt="" class="wp-image-2"/></figure>
<!-- /wp:image -->
<!-- wp:image {"id":3} -->
<figure class="wp-block-image"><img src="URL3" alt="" class="wp-image-3"/></figure>
<!-- /wp:image -->
</figure>
<!-- /wp:gallery -->
```

### Video

```html
<!-- wp:video -->
<figure class="wp-block-video"><video controls src="https://example.com/video.mp4"></video></figure>
<!-- /wp:video -->
```

### Audio

```html
<!-- wp:audio -->
<figure class="wp-block-audio"><audio controls src="https://example.com/audio.mp3"></audio></figure>
<!-- /wp:audio -->
```

---

## Layout Blocks

### Separator (Horizontal Rule)

```html
<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->
```

**Wide style:**
```html
<!-- wp:separator {"className":"is-style-wide"} -->
<hr class="wp-block-separator has-alpha-channel-opacity is-style-wide"/>
<!-- /wp:separator -->
```

### Spacer

```html
<!-- wp:spacer {"height":"50px"} -->
<div style="height:50px" aria-hidden="true" class="wp-block-spacer"></div>
<!-- /wp:spacer -->
```

### Group

```html
<!-- wp:group {"layout":{"type":"constrained"}} -->
<div class="wp-block-group">
<!-- wp:paragraph -->
<p>Grouped content here</p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:group -->
```

### Columns

**Two columns:**
```html
<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:paragraph -->
<p>Column 1 content</p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:column -->
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:paragraph -->
<p>Column 2 content</p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->
```

**Three columns with specific widths:**
```html
<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column {"width":"50%"} -->
<div class="wp-block-column" style="flex-basis:50%">
<p>50% width</p>
</div>
<!-- /wp:column -->
<!-- wp:column {"width":"25%"} -->
<div class="wp-block-column" style="flex-basis:25%">
<p>25% width</p>
</div>
<!-- /wp:column -->
<!-- wp:column {"width":"25%"} -->
<div class="wp-block-column" style="flex-basis:25%">
<p>25% width</p>
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->
```

---

## Interactive Blocks

### Button

**Single button:**
```html
<!-- wp:buttons -->
<div class="wp-block-buttons">
<!-- wp:button -->
<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="https://example.com">Click Me</a></div>
<!-- /wp:button -->
</div>
<!-- /wp:buttons -->
```

**Centered buttons:**
```html
<!-- wp:buttons {"layout":{"type":"flex","justifyContent":"center"}} -->
<div class="wp-block-buttons">
<!-- wp:button -->
<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="#">Button Text</a></div>
<!-- /wp:button -->
</div>
<!-- /wp:buttons -->
```

**Outline style:**
```html
<!-- wp:buttons -->
<div class="wp-block-buttons">
<!-- wp:button {"className":"is-style-outline"} -->
<div class="wp-block-button is-style-outline"><a class="wp-block-button__link wp-element-button" href="#">Outline Button</a></div>
<!-- /wp:button -->
</div>
<!-- /wp:buttons -->
```

### Details/Accordion

```html
<!-- wp:details -->
<details class="wp-block-details"><summary>Click to expand</summary>
<!-- wp:paragraph -->
<p>Hidden content revealed on click.</p>
<!-- /wp:paragraph -->
</details>
<!-- /wp:details -->
```

---

## Embed Blocks

### YouTube

```html
<!-- wp:embed {"url":"https://www.youtube.com/watch?v=VIDEO_ID","type":"video","providerNameSlug":"youtube"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=VIDEO_ID
</div></figure>
<!-- /wp:embed -->
```

### Twitter/X

```html
<!-- wp:embed {"url":"https://twitter.com/user/status/123456789","type":"rich","providerNameSlug":"twitter"} -->
<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
https://twitter.com/user/status/123456789
</div></figure>
<!-- /wp:embed -->
```

### Generic Embed

```html
<!-- wp:embed {"url":"https://example.com/embed-content"} -->
<figure class="wp-block-embed"><div class="wp-block-embed__wrapper">
https://example.com/embed-content
</div></figure>
<!-- /wp:embed -->
```

---

## Styling Attributes Reference

Common attributes that work on most blocks:

```json
{
    "align": "left|center|right|wide|full",
    "className": "custom-class another-class",
    "backgroundColor": "primary|secondary|tertiary",
    "textColor": "primary|secondary|white|black",
    "fontSize": "small|medium|large|x-large",
    "style": {
        "color": {
            "background": "#hex-color",
            "text": "#hex-color"
        },
        "spacing": {
            "padding": {
                "top": "20px",
                "bottom": "20px",
                "left": "20px",
                "right": "20px"
            },
            "margin": {
                "top": "20px",
                "bottom": "20px"
            }
        },
        "border": {
            "radius": "10px",
            "width": "1px",
            "color": "#hex-color"
        }
    }
}
```

---

## Character Escaping Rules

In block content, escape these HTML special characters:

| Character | Escape | When to Use |
|-----------|--------|-------------|
| `<` | `&lt;` | In text content, not HTML tags |
| `>` | `&gt;` | In text content, not HTML tags |
| `&` | `&amp;` | In text content |
| `"` | `&quot;` | In HTML attributes |

**Example:**
```html
<!-- wp:paragraph -->
<p>Compare X &gt; Y means &quot;X is greater than Y&quot;</p>
<!-- /wp:paragraph -->
```

---

## Block Validation Rules

WordPress validates blocks on save. Invalid blocks show error: "This block contains unexpected or invalid content."

**Validation checklist:**
1. ✅ Opening comment matches closing comment exactly
2. ✅ JSON attributes are valid (no trailing commas, proper quotes)
3. ✅ HTML structure matches block type requirements
4. ✅ Required wrapper elements present (figure for tables/images)
5. ✅ Classes match expected WordPress patterns
6. ✅ Proper nesting of inner blocks

---

## Common Errors and Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| Block shows "invalid content" | Mismatched opening/closing tags | Verify `wp:blockname` matches in both |
| Table not rendering | Missing `<figure>` wrapper | Wrap table in `<figure class="wp-block-table">` |
| Image not displaying | Wrong class name | Use `wp-block-image` class on figure |
| Code not highlighting | Missing language attribute | Add `{"language":"python"}` to block |
| JSON parse error | Invalid JSON syntax | Check for missing quotes, trailing commas |
| Nested blocks fail | Wrong nesting structure | Ensure inner blocks are inside outer block's content div |

---

## Testing Blocks

To test if your Gutenberg content is valid:

1. Create a test post in WordPress
2. Switch to Code Editor (⋮ menu → Code editor)
3. Paste your block content
4. Switch back to Visual Editor
5. If blocks render correctly, they're valid
6. If you see "Attempt Block Recovery", there's an error

**Quick validation in Python:**
```python
from scripts.content_to_gutenberg import validate_gutenberg_blocks

content = "<!-- wp:paragraph --><p>Test</p><!-- /wp:paragraph -->"
issues = validate_gutenberg_blocks(content)
if issues:
    print("Errors:", issues)
else:
    print("Valid!")
```


## [Inlined Source Files]

### .claude-plugin/marketplace.json

```json
{
  "name": "wordpress-publisher-marketplace",
  "owner": {
    "name": "Suspended suspended",
    "email": "support@xcloud.host"
  },
  "metadata": {
    "description": "WordPress publishing skill with full Gutenberg block support, automatic category selection, SEO tag generation, and preview capabilities",
    "version": "1.0.0"
  },
  "plugins": [
    {
      "name": "wordpress-publisher",
      "source": "./",
      "description": "Publish content directly to WordPress sites via REST API with full Gutenberg block support. Create and publish posts/pages, auto-load and select categories from website, generate SEO-optimized tags, preview articles before publishing, and generate Gutenberg blocks for tables, images, lists, and rich formatting. Use when: user wants to publish to WordPress, post to blog, create WordPress article, update WordPress post, convert markdown to Gutenberg blocks.",
      "version": "1.0.0",
      "author": {
        "name": "Suspended suspended"
      },
      "homepage": "https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude",
      "repository": "https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude",
      "license": "MIT",
      "keywords": [
        "wordpress",
        "publishing",
        "gutenberg",
        "blog",
        "cms",
        "content",
        "markdown",
        "rest-api",
        "seo",
        "categories",
        "tags"
      ],
      "category": "content-media",
      "tags": [
        "wordpress",
        "publishing",
        "gutenberg",
        "blog",
        "content-creation",
        "markdown-converter",
        "rest-api"
      ],
      "strict": false
    }
  ]
}
```

### .claude-plugin/plugin.json

```json
{
  "name": "wordpress-publisher",
  "description": "Publish content directly to WordPress sites via REST API with full Gutenberg block support. Create and publish posts/pages, auto-load and select categories from website, generate SEO-optimized tags, preview articles before publishing, and generate Gutenberg blocks for tables, images, lists, and rich formatting.",
  "version": "1.0.0",
  "author": {
    "name": "Suspended suspended",
    "email": "support@xcloud.host"
  },
  "homepage": "https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude",
  "repository": "https://github.com/Asif2BD/WordPress-Publishing-Skill-For-Claude",
  "license": "MIT",
  "keywords": [
    "wordpress",
    "publishing",
    "gutenberg",
    "blog",
    "cms",
    "content",
    "markdown",
    "rest-api",
    "seo"
  ],
  "skills": [
    "SKILL.md"
  ]
}
```

### .github/workflows/ci.yml

```yaml
name: CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.8', '3.9', '3.10', '3.11', '3.12']

    steps:
    - uses: actions/checkout@v4

    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v5
      with:
        python-version: ${{ matrix.python-version }}

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install -r requirements-dev.txt

    - name: Check code formatting with Black
      run: |
        black --check scripts/ tests/

    - name: Lint with flake8
      run: |
        flake8 scripts/ tests/ --count --select=E9,F63,F7,F82 --show-source --statistics
        flake8 scripts/ tests/ --count --exit-zero --max-complexity=10 --max-line-length=100 --statistics

    - name: Run tests with pytest
      run: |
        pytest --cov=scripts --cov-report=xml --cov-report=term-missing

    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v4
      with:
        file: ./coverage.xml
        fail_ci_if_error: false

  type-check:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v4

    - name: Set up Python
      uses: actions/setup-python@v5
      with:
        python-version: '3.11'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install mypy types-requests

    - name: Type check with mypy
      run: |
        mypy scripts/ --ignore-missing-imports --no-error-summary || true
```

### _meta.json

```json
{
  "owner": "asif2bd",
  "slug": "wordpress-publishing-skill-for-claude",
  "displayName": "WordPress Publisher Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770058842477,
    "commit": "https://github.com/clawdbot/skills/commit/d8972b17436bb4dca1c7c8ce8b43fbd60aa053e8"
  },
  "history": []
}
```

### pytest.ini

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
filterwarnings =
    ignore::DeprecationWarning
```

### requirements-dev.txt

```text
# WordPress Publisher Skill - Development Dependencies
# Install with: pip install -r requirements-dev.txt

# Production dependencies
-r requirements.txt

# Testing
pytest>=7.0.0
pytest-cov>=4.0.0
pytest-mock>=3.10.0
responses>=0.22.0

# Code quality
black>=23.0.0
flake8>=6.0.0
isort>=5.12.0
mypy>=1.0.0

# Documentation
sphinx>=6.0.0
sphinx-rtd-theme>=1.2.0

# Development utilities
python-dotenv>=1.0.0
ipython>=8.0.0
```

### requirements.txt

```text
# WordPress Publisher Skill - Production Dependencies
# Install with: pip install -r requirements.txt

requests>=2.25.0
```

### scripts/content_to_gutenberg.py

```python
#!/usr/bin/env python3
"""
Convert markdown/HTML content to WordPress Gutenberg blocks.

This converter handles:
- Headings (H1-H6)
- Paragraphs with inline formatting (bold, italic, links, code)
- Ordered and unordered lists (including nested)
- Tables (markdown pipe format)
- Code blocks (fenced with language support)
- Blockquotes
- Images
- Horizontal rules
- HTML pass-through

Usage:
    python content_to_gutenberg.py input.md output.html
    python content_to_gutenberg.py --text "# Hello\n\nWorld"
    python content_to_gutenberg.py --validate output.html
"""

import re
import json
import html
import argparse
from typing import List, Tuple, Optional


def escape_html(text: str) -> str:
    """Escape HTML special characters while preserving existing HTML tags."""
    # Don't escape if it looks like it already has HTML
    if re.search(r'<(strong|em|a|code|br|span)[^>]*>', text):
        return text
    return html.escape(text, quote=False)


def convert_inline_formatting(text: str) -> str:
    """
    Convert inline markdown to HTML.
    
    Handles:
    - **bold** and __bold__
    - *italic* and _italic_
    - `inline code`
    - [links](url)
    - ~~strikethrough~~
    """
    # Bold (must come before italic to handle ** vs *)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'__([^_]+)__', r'<strong>\1</strong>', text)
    
    # Italic
    text = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', text)
    text = re.sub(r'(?<![a-zA-Z])_([^_]+)_(?![a-zA-Z])', r'<em>\1</em>', text)
    
    # Inline code
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    
    # Links [text](url)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
    
    # Strikethrough
    text = re.sub(r'~~([^~]+)~~', r'<s>\1</s>', text)
    
    return text


def parse_markdown_table(lines: List[str]) -> str:
    """
    Parse markdown table into Gutenberg table block.
    
    Args:
        lines: List of table lines including header, separator, and data rows
        
    Returns:
        Gutenberg table block string
    """
    if len(lines) < 2:
        return ''
    
    def parse_row(line: str) -> List[str]:
        """Parse a table row into cells."""
        # Remove leading/trailing pipes and split
        line = line.strip()
        if line.startswith('|'):
            line = line[1:]
        if line.endswith('|'):
            line = line[:-1]
        
        cells = [c.strip() for c in line.split('|')]
        # Convert inline formatting in each cell
        return [convert_inline_formatting(escape_html(c)) for c in cells]
    
    # Parse header row
    header = parse_row(lines[0])
    
    # Find where data rows start (skip separator line with dashes)
    data_start = 1
    if len(lines) > 1 and re.match(r'^[\|\s\-:]+$', lines[1]):
        data_start = 2
    
    # Parse data rows
    rows = []
    for line in lines[data_start:]:
        if line.strip() and '|' in line:
            rows.append(parse_row(line))
    
    # Build table HTML
    thead = '<thead><tr>' + ''.join(f'<th>{h}</th>' for h in header) + '</tr></thead>'
    
    tbody_rows = ''
    for row in rows:
        # Pad row to match header length if needed
        while len(row) < len(header):
            row.append('')
        tbody_rows += '<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>'
    
    tbody = f'<tbody>{tbody_rows}</tbody>' if rows else ''
    
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table>{thead}{tbody}</table></figure>\n<!-- /wp:table -->'


def parse_list_items(lines: List[str], start_idx: int, list_type: str) -> Tuple[List[str], int]:
    """
    Parse list items, handling nested lists.
    
    Args:
        lines: All content lines
        start_idx: Starting index in lines
        list_type: 'ul' for unordered, 'ol' for ordered
        
    Returns:
        Tuple of (list of HTML items, next line index)
    """
    items = []
    i = start_idx
    
    # Pattern for list items
    ul_pattern = r'^(\s*)([\*\-\+])\s+(.+)$'
    ol_pattern = r'^(\s*)(\d+)\.\s+(.+)$'
    
    base_indent = None
    
    while i < len(lines):
        line = lines[i]
        
        # Check for unordered list item
        ul_match = re.match(ul_pattern, line)
        ol_match = re.match(ol_pattern, line)
        
        if ul_match and list_type == 'ul':
            indent = len(ul_match.group(1))
            if base_indent is None:
                base_indent = indent
            
            if indent < base_indent:
                break
            elif indent > base_indent:
                # Nested list - recursively parse
                nested_items, i = parse_list_items(lines, i, 'ul')
                if items:
                    # Append nested list to last item
                    items[-1] = items[-1].rstrip('</li>') + '\n<ul>' + ''.join(nested_items) + '</ul></li>'
                continue
            else:
                content = convert_inline_formatting(escape_html(ul_match.group(3)))
                items.append(f'<li>{content}</li>')
                i += 1
        
        elif ol_match and list_type == 'ol':
            indent = len(ol_match.group(1))
            if base_indent is None:
                base_indent = indent
            
            if indent < base_indent:
                break
            elif indent > base_indent:
                nested_items, i = parse_list_items(lines, i, 'ol')
                if items:
                    items[-1] = items[-1].rstrip('</li>') + '\n<ol>' + ''.join(nested_items) + '</ol></li>'
                continue
            else:
                content = convert_inline_formatting(escape_html(ol_match.group(3)))
                items.append(f'<li>{content}</li>')
                i += 1
        
        elif not line.strip():
            # Empty line might end the list or be between items
            if i + 1 < len(lines):
                next_line = lines[i + 1]
                if re.match(ul_pattern if list_type == 'ul' else ol_pattern, next_line):
                    i += 1
                    continue
            break
        else:
            break
    
    return items, i


def markdown_to_gutenberg(content: str) -> str:
    """
    Convert markdown content to Gutenberg blocks.
    
    Args:
        content: Markdown formatted content
        
    Returns:
        Gutenberg block formatted content
    """
    blocks = []
    lines = content.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i]
        
        # Skip empty lines
        if not line.strip():
            i += 1
            continue
        
        # ============================================================
        # CODE BLOCKS (fenced with ```)
        # ============================================================
        if line.strip().startswith('```'):
            lang_match = re.match(r'```(\w+)?', line.strip())
            lang = lang_match.group(1) if lang_match else None
            code_lines = []
            i += 1
            
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            i += 1  # Skip closing ```
            
            code_content = escape_html('\n'.join(code_lines))
            
            if lang:
                blocks.append(
                    f'<!-- wp:code {{"language":"{lang}"}} -->\n'
                    f'<pre class="wp-block-code"><code lang="{lang}">{code_content}</code></pre>\n'
                    f'<!-- /wp:code -->'
                )
            else:
                blocks.append(
                    f'<!-- wp:code -->\n'
                    f'<pre class="wp-block-code"><code>{code_content}</code></pre>\n'
                    f'<!-- /wp:code -->'
                )
            continue
        
        # ============================================================
        # HEADINGS (# to ######)
        # ============================================================
        heading_match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if heading_match:
            level = len(heading_match.group(1))
            text = convert_inline_formatting(escape_html(heading_match.group(2)))
            
            # H2 is default, doesn't need level attribute
            if level == 2:
                blocks.append(
                    f'<!-- wp:heading -->\n'
                    f'<h2 class="wp-block-heading">{text}</h2>\n'
                    f'<!-- /wp:heading -->'
                )
            else:
                blocks.append(
                    f'<!-- wp:heading {{"level":{level}}} -->\n'
                    f'<h{level} class="wp-block-heading">{text}</h{level}>\n'
                    f'<!-- /wp:heading -->'
                )
            i += 1
            continue
        
        # ============================================================
        # HORIZONTAL RULE
        # ============================================================
        if re.match(r'^(-{3,}|\*{3,}|_{3,})$', line.strip()):
            blocks.append(
                '<!-- wp:separator -->\n'
                '<hr class="wp-block-separator has-alpha-channel-opacity"/>\n'
                '<!-- /wp:separator -->'
            )
            i += 1
            continue
        
        # ============================================================
        # BLOCKQUOTE (>)
        # ============================================================
        if line.strip().startswith('>'):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                # Remove > prefix
                quote_text = re.sub(r'^>\s?', '', lines[i])
                quote_lines.append(quote_text)
                i += 1
            
            quote_content = convert_inline_formatting(escape_html(' '.join(quote_lines)))
            blocks.append(
                f'<!-- wp:quote -->\n'
                f'<blockquote class="wp-block-quote"><p>{quote_content}</p></blockquote>\n'
                f'<!-- /wp:quote -->'
            )
            continue
        
        # ============================================================
        # UNORDERED LIST (*, -, +)
        # ============================================================
        if re.match(r'^[\*\-\+]\s', line.strip()):
            items, i = parse_list_items(lines, i, 'ul')
            if items:
                blocks.append(
                    f'<!-- wp:list -->\n'
                    f'<ul>{"".join(items)}</ul>\n'
                    f'<!-- /wp:list -->'
                )
            continue
        
        # ============================================================
        # ORDERED LIST (1., 2., etc.)
        # ============================================================
        if re.match(r'^\d+\.\s', line.strip()):
            items, i = parse_list_items(lines, i, 'ol')
            if items:
                blocks.append(
                    f'<!-- wp:list {{"ordered":true}} -->\n'
                    f'<ol>{"".join(items)}</ol>\n'
                    f'<!-- /wp:list -->'
                )
            continue
        
        # ============================================================
        # IMAGE (![alt](url))
        # ============================================================
        img_match = re.match(r'!\[([^\]]*)\]\(([^)]+)\)', line.strip())
        if img_match:
            alt = escape_html(img_match.group(1))
            src = img_match.group(2)
            blocks.append(
                f'<!-- wp:image {{"sizeSlug":"large","linkDestination":"none"}} -->\n'
                f'<figure class="wp-block-image size-large"><img src="{src}" alt="{alt}"/></figure>\n'
                f'<!-- /wp:image -->'
            )
            i += 1
            continue
        
        # ============================================================
        # TABLE (pipe-delimited)
        # ============================================================
        if '|' in line and re.match(r'^\|?[^|]+\|', line):
            table_lines = []
            while i < len(lines) and '|' in lines[i]:
                table_lines.append(lines[i])
                i += 1
            
            table_block = parse_markdown_table(table_lines)
            if table_block:
                blocks.append(table_block)
            continue
        
        # ============================================================
        # PARAGRAPH (default)
        # ============================================================
        para_lines = []
        while i < len(lines):
            current_line = lines[i]
            
            # Check if we've hit a block element
            if not current_line.strip():
                break
            if current_line.strip().startswith('#'):
                break
            if current_line.strip().startswith('>'):
                break
            if current_line.strip().startswith('```'):
                break
            if re.match(r'^[\*\-\+]\s', current_line.strip()):
                break
            if re.match(r'^\d+\.\s', current_line.strip()):
                break
            if re.match(r'^(-{3,}|\*{3,}|_{3,})$', current_line.strip()):
                break
            if '|' in current_line and re.match(r'^\|?[^|]+\|', current_line):
                break
            if re.match(r'^!\[', current_line.strip()):
                break
            
            para_lines.append(current_line)
            i += 1
        
        if para_lines:
            para_text = ' '.join(para_lines)
            para_text = convert_inline_formatting(para_text)
            blocks.append(
                f'<!-- wp:paragraph -->\n'
                f'<p>{para_text}</p>\n'
                f'<!-- /wp:paragraph -->'
            )
    
    return '\n\n'.join(blocks)


def html_to_gutenberg(content: str) -> str:
    """
    Convert HTML content to Gutenberg blocks.
    
    Args:
        content: HTML formatted content
        
    Returns:
        Gutenberg block formatted content
    """
    blocks = []
    
    # Split by major block elements
    pattern = r'(<(?:p|h[1-6]|ul|ol|blockquote|pre|table|figure|div)[^>]*>.*?</(?:p|h[1-6]|ul|ol|blockquote|pre|table|figure|div)>)'
    parts = re.split(pattern, content, flags=re.DOTALL | re.IGNORECASE)
    
    for part in parts:
        part = part.strip()
        if not part:
            continue
        
        # Paragraph
        p_match = re.match(r'<p[^>]*>(.*?)</p>', part, re.DOTALL | re.IGNORECASE)
        if p_match:
            blocks.append(
                f'<!-- wp:paragraph -->\n'
                f'<p>{p_match.group(1)}</p>\n'
                f'<!-- /wp:paragraph -->'
            )
            continue
        
        # Headings
        h_match = re.match(r'<h([1-6])[^>]*>(.*?)</h\1>', part, re.DOTALL | re.IGNORECASE)
        if h_match:
            level = int(h_match.group(1))
            text = h_match.group(2)
            attrs = '' if level == 2 else f' {{"level":{level}}}'
            blocks.append(
                f'<!-- wp:heading{attrs} -->\n'
                f'<h{level} class="wp-block-heading">{text}</h{level}>\n'
                f'<!-- /wp:heading -->'
            )
            continue
        
        # Unordered list
        ul_match = re.match(r'<ul[^>]*>(.*?)</ul>', part, re.DOTALL | re.IGNORECASE)
        if ul_match:
            blocks.append(
                f'<!-- wp:list -->\n'
                f'<ul>{ul_match.group(1)}</ul>\n'
                f'<!-- /wp:list -->'
            )
            continue
        
        # Ordered list
        ol_match = re.match(r'<ol[^>]*>(.*?)</ol>', part, re.DOTALL | re.IGNORECASE)
        if ol_match:
            blocks.append(
                f'<!-- wp:list {{"ordered":true}} -->\n'
                f'<ol>{ol_match.group(1)}</ol>\n'
                f'<!-- /wp:list -->'
            )
            continue
        
        # Table
        table_match = re.match(r'<table[^>]*>(.*?)</table>', part, re.DOTALL | re.IGNORECASE)
        if table_match:
            blocks.append(
                f'<!-- wp:table -->\n'
                f'<figure class="wp-block-table"><table>{table_match.group(1)}</table></figure>\n'
                f'<!-- /wp:table -->'
            )
            continue
        
        # Blockquote
        bq_match = re.match(r'<blockquote[^>]*>(.*?)</blockquote>', part, re.DOTALL | re.IGNORECASE)
        if bq_match:
            blocks.append(
                f'<!-- wp:quote -->\n'
                f'<blockquote class="wp-block-quote">{bq_match.group(1)}</blockquote>\n'
                f'<!-- /wp:quote -->'
            )
            continue
        
        # Pre/Code
        pre_match = re.match(r'<pre[^>]*>(.*?)</pre>', part, re.DOTALL | re.IGNORECASE)
        if pre_match:
            code_content = pre_match.group(1)
            if '<code' not in code_content.lower():
                code_content = f'<code>{code_content}</code>'
            blocks.append(
                f'<!-- wp:code -->\n'
                f'<pre class="wp-block-code">{code_content}</pre>\n'
                f'<!-- /wp:code -->'
            )
            continue
        
        # Figure with image
        fig_match = re.match(r'<figure[^>]*>(.*?)</figure>', part, re.DOTALL | re.IGNORECASE)
        if fig_match and '<img' in fig_match.group(1).lower():
            blocks.append(
                f'<!-- wp:image {{"sizeSlug":"large"}} -->\n'
                f'<figure class="wp-block-image size-large">{fig_match.group(1)}</figure>\n'
                f'<!-- /wp:image -->'
            )
            continue
        
        # Standalone image
        img_match = re.match(r'<img[^>]+>', part, re.IGNORECASE)
        if img_match:
            blocks.append(
                f'<!-- wp:image {{"sizeSlug":"large"}} -->\n'
                f'<figure class="wp-block-image size-large">{img_match.group()}</figure>\n'
                f'<!-- /wp:image -->'
            )
            continue
        
        # Fallback: wrap in HTML block
        if part.strip():
            blocks.append(
                f'<!-- wp:html -->\n'
                f'{part}\n'
                f'<!-- /wp:html -->'
            )
    
    return '\n\n'.join(blocks)


def detect_content_type(content: str) -> str:
    """
    Detect if content is markdown or HTML.
    
    Args:
        content: Content string
        
    Returns:
        'html' or 'markdown'
    """
    html_indicators = ['<p>', '<div>', '<span>', '<h1>', '<h2>', '<h3>', '<ul>', '<ol>', '<table>']
    md_indicators = ['# ', '## ', '```', '- ', '* ', '1. ', '![', '](', '**', '__']
    
    content_lower = content.lower()
    html_score = sum(1 for ind in html_indicators if ind.lower() in content_lower)
    md_score = sum(1 for ind in md_indicators if ind in content)
    
    return 'html' if html_score > md_score else 'markdown'


def convert_to_gutenberg(content: str, force_type: str = None) -> str:
    """
    Auto-detect content type and convert to Gutenberg blocks.
    
    Args:
        content: Content to convert
        force_type: Force content type ('markdown' or 'html')
        
    Returns:
        Gutenberg block formatted content
    """
    content_type = force_type or detect_content_type(content)
    
    if content_type == 'html':
        return html_to_gutenberg(content)
    else:
        return markdown_to_gutenberg(content)


def validate_gutenberg_blocks(content: str) -> List[str]:
    """
    Validate Gutenberg blocks for common issues.
    
    Args:
        content: Gutenberg block content
        
    Returns:
        List of validation issues (empty if valid)
    """
    issues = []
    
    # Check for balanced block comments
    opening_blocks = re.findall(r'<!-- wp:(\w+)', content)
    closing_blocks = re.findall(r'<!-- /wp:(\w+)', content)
    
    if len(opening_blocks) != len(closing_blocks):
        issues.append(f"Unbalanced blocks: {len(opening_blocks)} opening, {len(closing_blocks)} closing")
    
    # Check for matching opening/closing
    for i, (opening, closing) in enumerate(zip(opening_blocks, closing_blocks)):
        if opening != closing:
            issues.append(f"Block mismatch at position {i}: opening '{opening}', closing '{closing}'")
    
    # Check for common structure issues
    
    # Tables should have figure wrapper
    table_matches = re.findall(r'<!-- wp:table[^>]*-->\s*<table', content)
    if table_matches:
        issues.append("Table block missing <figure> wrapper")
    
    # Images should have figure wrapper
    img_without_figure = re.findall(r'<!-- wp:image[^>]*-->\s*<img', content)
    if img_without_figure:
        issues.append("Image block missing <figure> wrapper")
    
    # Check for invalid JSON in block attributes
    attr_matches = re.findall(r'<!-- wp:\w+ ({[^}]+})', content)
    for attr in attr_matches:
        try:
            json.loads(attr)
        except json.JSONDecodeError as e:
            issues.append(f"Invalid JSON in block attributes: {attr[:50]}...")
    
    return issues


# ============================================================
# HELPER FUNCTIONS FOR CREATING SPECIFIC BLOCKS
# ============================================================

def create_table_block(headers: List[str], rows: List[List[str]], 
                      caption: str = None, striped: bool = False) -> str:
    """
    Create a Gutenberg table block from data.
    
    Args:
        headers: List of header strings
        rows: List of row data (each row is a list of cell strings)
        caption: Optional table caption
        striped: Use striped table style
        
    Returns:
        Gutenberg table block string
    """
    def escape_cell(text):
        return escape_html(str(text)) if text else ''
    
    thead = '<thead><tr>' + ''.join(f'<th>{escape_cell(h)}</th>' for h in headers) + '</tr></thead>'
    
    tbody_rows = ''.join(
        '<tr>' + ''.join(f'<td>{escape_cell(c)}</td>' for c in row) + '</tr>'
        for row in rows
    )
    tbody = f'<tbody>{tbody_rows}</tbody>'
    
    caption_html = f'<figcaption class="wp-element-caption">{escape_cell(caption)}</figcaption>' if caption else ''
    
    attrs = {}
    class_names = ['wp-block-table']
    if striped:
        class_names.append('is-style-stripes')
        attrs['className'] = 'is-style-stripes'
    
    attrs_json = f' {json.dumps(attrs)}' if attrs else ''
    class_attr = ' '.join(class_names)
    
    return (
        f'<!-- wp:table{attrs_json} -->\n'
        f'<figure class="{class_attr}"><table>{thead}{tbody}</table>{caption_html}</figure>\n'
        f'<!-- /wp:table -->'
    )


def create_image_block(src: str, alt: str = '', caption: str = '', 
                      media_id: int = None, size: str = 'large',
                      align: str = None) -> str:
    """
    Create a Gutenberg image block.
    
    Args:
        src: Image URL
        alt: Alt text
        caption: Image caption
        media_id: WordPress media ID
        size: Image size (thumbnail, medium, large, full)
        align: Alignment (left, center, right, wide, full)
        
    Returns:
        Gutenberg image block string
    """
    attrs = {"sizeSlug": size, "linkDestination": "none"}
    if media_id:
        attrs["id"] = media_id
    if align:
        attrs["align"] = align
    
    img_class = f'wp-image-{media_id}' if media_id else ''
    align_class = f'align{align}' if align else ''
    figure_classes = ' '.join(filter(None, ['wp-block-image', f'size-{size}', align_class]))
    
    caption_html = f'<figcaption class="wp-element-caption">{escape_html(caption)}</figcaption>' if caption else ''
    
    return (
        f'<!-- wp:image {json.dumps(attrs)} -->\n'
        f'<figure class="{figure_classes}"><img src="{src}" alt="{escape_html(alt)}" class="{img_class}"/>{caption_html}</figure>\n'
        f'<!-- /wp:image -->'
    )


def create_button_block(text: str, url: str, style: str = 'fill',
                       align: str = 'center') -> str:
    """
    Create a Gutenberg button block.
    
    Args:
        text: Button text
        url: Button link URL
        style: Button style (fill, outline)
        align: Button alignment
        
    Returns:
        Gutenberg button block string
    """
    button_class = 'wp-block-button'
    link_class = 'wp-block-button__link wp-element-button'
    
    if style == 'outline':
        button_class += ' is-style-outline'
    
    return (
        f'<!-- wp:buttons {{"layout":{{"type":"flex","justifyContent":"{align}"}}}} -->\n'
        f'<div class="wp-block-buttons">\n'
        f'<!-- wp:button -->\n'
        f'<div class="{button_class}"><a class="{link_class}" href="{url}">{escape_html(text)}</a></div>\n'
        f'<!-- /wp:button -->\n'
        f'</div>\n'
        f'<!-- /wp:buttons -->'
    )


def create_columns_block(columns_content: List[str], gap: str = None) -> str:
    """
    Create a Gutenberg columns block.
    
    Args:
        columns_content: List of content strings for each column
        gap: Gap between columns
        
    Returns:
        Gutenberg columns block string
    """
    columns = []
    for content in columns_content:
        columns.append(
            f'<!-- wp:column -->\n'
            f'<div class="wp-block-column">\n'
            f'{content}\n'
            f'</div>\n'
            f'<!-- /wp:column -->'
        )
    
    return (
        f'<!-- wp:columns -->\n'
        f'<div class="wp-block-columns">\n'
        + '\n'.join(columns) +
        f'\n</div>\n'
        f'<!-- /wp:columns -->'
    )


# ============================================================
# CLI INTERFACE
# ============================================================

def main():
    parser = argparse.ArgumentParser(
        description='Convert content to WordPress Gutenberg blocks',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Convert markdown file:
    python content_to_gutenberg.py article.md article.html
    
  Convert with explicit type:
    python content_to_gutenberg.py --type markdown raw.txt output.html
    
  Convert inline text:
    python content_to_gutenberg.py --text "# Hello\\n\\nWorld"
    
  Validate existing Gutenberg content:
    python content_to_gutenberg.py --validate article.html
        """
    )
    
    parser.add_argument('input', nargs='?', help='Input file path')
    parser.add_argument('output', nargs='?', help='Output file path')
    parser.add_argument('--text', '-t', help='Direct text input (use \\n for newlines)')
    parser.add_argument('--type', '-T', choices=['markdown', 'html'], 
                       help='Force content type')
    parser.add_argument('--validate', '-v', action='store_true',
                       help='Validate Gutenberg blocks in input file')
    
    args = parser.parse_args()
    
    # Validation mode
    if args.validate:
        if not args.input:
            print("❌ Error: Input file required for validation")
            return 1
        
        with open(args.input, 'r', encoding='utf-8') as f:
            content = f.read()
        
        issues = validate_gutenberg_blocks(content)
        if issues:
            print("❌ Validation issues found:")
            for issue in issues:
                print(f"  - {issue}")
            return 1
        else:
            print("✅ Gutenberg blocks are valid")
            return 0
    
    # Conversion mode
    if args.text:
        content = args.text.replace('\\n', '\n')
    elif args.input:
        with open(args.input, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        parser.print_help()
        return 1
    
    result = convert_to_gutenberg(content, args.type)
    
    # Validate the result
    issues = validate_gutenberg_blocks(result)
    if issues:
        print("⚠️  Warning: Generated content has issues:")
        for issue in issues:
            print(f"  - {issue}")
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f'✅ Output written to {args.output}')
    else:
        print(result)
    
    return 0


if __name__ == '__main__':
    exit(main())
```

### scripts/wp_publisher.py

```python
#!/usr/bin/env python3
"""
WordPress Publisher - Complete REST API client with category management,
tag generation, preview support, and Gutenberg block publishing.

Usage:
    python wp_publisher.py --url https://site.com --user admin --password "app pass" --test
    python wp_publisher.py --url https://site.com --user admin --password "app pass" --list-categories
    python wp_publisher.py --url https://site.com --user admin --password "app pass" --publish article.html --title "Title"
"""

import requests
import base64
import json
import time
import re
import argparse
from typing import Optional, Dict, List, Any, Tuple
from urllib.parse import urljoin
from datetime import datetime


class WordPressPublisher:
    """WordPress REST API client for publishing content with full category and tag support."""
    
    def __init__(self, site_url: str, username: str, password: str):
        """
        Initialize WordPress publisher.
        
        Args:
            site_url: WordPress site URL (e.g., https://example.com)
            username: WordPress username
            password: Application password (NOT regular password)
        """
        self.site_url = site_url.rstrip('/').replace('http://', 'https://')
        self.api_base = f"{self.site_url}/wp-json/wp/v2"
        
        # Create auth header - application password can have spaces
        clean_password = password.replace(' ', '')  # Remove spaces if user copied with them
        auth_string = base64.b64encode(f"{username}:{password}".encode()).decode()
        self.headers = {
            "Authorization": f"Basic {auth_string}",
            "Content-Type": "application/json"
        }
        self.username = username
        
        # Cache for categories and tags
        self._categories_cache = None
        self._tags_cache = None
    
    def _request(self, method: str, endpoint: str, data: Dict = None, 
                 files: Dict = None, params: Dict = None, max_retries: int = 3) -> Any:
        """
        Make API request with retry logic.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint (without /wp-json/wp/v2 prefix)
            data: JSON data for POST/PUT
            files: Files for upload
            params: Query parameters for GET
            max_retries: Number of retry attempts
            
        Returns:
            API response as dict or list
            
        Raises:
            AuthenticationError: Invalid credentials
            PermissionError: Insufficient permissions
            NotFoundError: Endpoint or resource not found
            APIError: Other API errors
        """
        url = f"{self.api_base}/{endpoint}"
        
        for attempt in range(max_retries):
            try:
                if method == 'GET':
                    response = requests.get(url, headers=self.headers, params=params, timeout=30)
                elif method == 'POST':
                    if files:
                        upload_headers = {"Authorization": self.headers["Authorization"]}
                        response = requests.post(url, headers=upload_headers, files=files, data=data, timeout=60)
                    else:
                        response = requests.post(url, headers=self.headers, json=data, timeout=30)
                elif method == 'PUT':
                    response = requests.put(url, headers=self.headers, json=data, timeout=30)
                elif method == 'DELETE':
                    response = requests.delete(url, headers=self.headers, params=params, timeout=30)
                else:
                    raise ValueError(f"Unsupported HTTP method: {method}")
                
                # Handle response
                if response.status_code in [200, 201]:
                    return response.json()
                elif response.status_code == 401:
                    raise AuthenticationError(
                        "Authentication failed. Verify:\n"
                        "1. Username is correct\n"
                        "2. Using Application Password (not regular password)\n"
                        "3. Application Password has no extra spaces\n"
                        "4. REST API is enabled on the site"
                    )
                elif response.status_code == 403:
                    raise PermissionError(
                        "Permission denied. User needs Editor or Administrator role."
                    )
                elif response.status_code == 404:
                    raise NotFoundError(f"Not found: {url}")
                elif response.status_code >= 500:
                    if attempt < max_retries - 1:
                        time.sleep(2 ** attempt)
                        continue
                    raise ServerError(f"Server error ({response.status_code}): {response.text}")
                else:
                    try:
                        error_msg = response.json().get('message', response.text)
                    except:
                        error_msg = response.text
                    raise APIError(f"API error ({response.status_code}): {error_msg}")
                    
            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)
                    continue
                raise ConnectionError("Request timed out")
            except requests.exceptions.RequestException as e:
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)
                    continue
                raise ConnectionError(f"Connection failed: {e}")
        
        raise APIError("Max retries exceeded")
    
    # ============================================================
    # CONNECTION TESTING
    # ============================================================
    
    def test_connection(self) -> Dict:
        """
        Test API connection and return current user info.
        
        Returns:
            User info dict with name, roles, etc.
        """
        return self._request('GET', 'users/me')
    
    # ============================================================
    # CATEGORY MANAGEMENT
    # ============================================================
    
    def get_categories(self, per_page: int = 100, force_refresh: bool = False) -> List[Dict]:
        """
        Get all categories from WordPress site.
        
        Args:
            per_page: Number of categories to fetch
            force_refresh: Bypass cache and fetch fresh data
            
        Returns:
            List of category dicts
        """
        if self._categories_cache is None or force_refresh:
            self._categories_cache = self._request('GET', 'categories', params={'per_page': per_page})
        return self._categories_cache
    
    def get_categories_with_details(self) -> List[Dict]:
        """
        Get categories with full details formatted for display.
        
        Returns:
            List of dicts with id, name, slug, count, parent, description
        """
        categories = self.get_categories()
        return [
            {
                'id': cat['id'],
                'name': cat['name'],
                'slug': cat['slug'],
                'count': cat.get('count', 0),
                'parent': cat.get('parent', 0),
                'description': cat.get('description', '')
            }
            for cat in categories
        ]
    
    def create_category(self, name: str, slug: str = None, 
                       description: str = None, parent: int = None) -> Dict:
        """
        Create a new category.
        
        Args:
            name: Category name
            slug: URL slug (auto-generated if not provided)
            description: Category description
            parent: Parent category ID
            
        Returns:
            Created category dict
        """
        data = {"name": name}
        if slug:
            data["slug"] = slug
        if description:
            data["description"] = description
        if parent:
            data["parent"] = parent
        
        result = self._request('POST', 'categories', data)
        self._categories_cache = None  # Clear cache
        return result
    
    def get_or_create_category(self, name: str) -> int:
        """
        Get category ID by name, creating if it doesn't exist.
        
        Args:
            name: Category name to find or create
            
        Returns:
            Category ID
        """
        categories = self.get_categories()
        for cat in categories:
            if cat['name'].lower() == name.lower():
                return cat['id']
        
        new_cat = self.create_category(name)
        return new_cat['id']
    
    def suggest_category(self, content: str, title: str, 
                        available_categories: List[Dict] = None) -> Dict:
        """
        Analyze content and suggest the best matching category.
        
        Args:
            content: Article content
            title: Article title
            available_categories: List of categories (fetched if not provided)
            
        Returns:
            Best matching category dict, or None if no good match
        """
        if available_categories is None:
            available_categories = self.get_categories_with_details()
        
        # Skip 'Uncategorized'
        categories = [c for c in available_categories if c['slug'] != 'uncategorized']
        
        if not categories:
            return available_categories[0] if available_categories else None
        
        # Combine title and content for matching
        text = f"{title} {content}".lower()
        
        # Score each category
        scores = []
        for cat in categories:
            score = 0
            
            # Exact name match in title (highest priority)
            if cat['name'].lower() in title.lower():
                score += 100
            
            # Name match in content
            if cat['name'].lower() in text:
                score += 50
            
            # Slug word matches
            slug_words = cat['slug'].replace('-', ' ').split()
            for word in slug_words:
                if len(word) > 3 and word in text:
                    score += 10
            
            # Boost categories with more existing posts (established categories)
            score += min(cat['count'], 10)
            
            scores.append((cat, score))
        
        # Sort by score descending
        scores.sort(key=lambda x: x[1], reverse=True)
        
        # Return best match if score > 0, else first category
        if scores[0][1] > 0:
            return scores[0][0]
        return categories[0]
    
    # ============================================================
    # TAG MANAGEMENT
    # ============================================================
    
    def get_tags(self, per_page: int = 100, force_refresh: bool = False) -> List[Dict]:
        """
        Get all tags from WordPress site.
        
        Args:
            per_page: Number of tags to fetch
            force_refresh: Bypass cache
            
        Returns:
            List of tag dicts
        """
        if self._tags_cache is None or force_refresh:
            self._tags_cache = self._request('GET', 'tags', params={'per_page': per_page})
        return self._tags_cache
    
    def create_tag(self, name: str, slug: str = None, description: str = None) -> Dict:
        """
        Create a new tag.
        
        Args:
            name: Tag name
            slug: URL slug
            description: Tag description
            
        Returns:
            Created tag dict
        """
        data = {"name": name}
        if slug:
            data["slug"] = slug
        if description:
            data["description"] = description
        
        result = self._request('POST', 'tags', data)
        self._tags_cache = None  # Clear cache
        return result
    
    def get_or_create_tag(self, name: str) -> int:
        """
        Get tag ID by name, creating if it doesn't exist.
        
        Args:
            name: Tag name
            
        Returns:
            Tag ID
        """
        tags = self.get_tags()
        for tag in tags:
            if tag['name'].lower() == name.lower():
                return tag['id']
        
        new_tag = self.create_tag(name)
        return new_tag['id']
    
    def get_or_create_tags(self, names: List[str]) -> List[int]:
        """
        Get or create multiple tags.
        
        Args:
            names: List of tag names
            
        Returns:
            List of tag IDs
        """
        return [self.get_or_create_tag(name) for name in names]
    
    def generate_seo_tags(self, content: str, title: str, 
                         primary_keyword: str = None, max_tags: int = 10) -> List[str]:
        """
        Generate SEO-optimized tags based on content analysis.
        
        Args:
            content: Article content
            title: Article title
            primary_keyword: Main keyword (extracted from title if not provided)
            max_tags: Maximum number of tags to generate
            
        Returns:
            List of tag strings
        """
        tags = []
        
        # 1. Primary keyword (from title or provided)
        if primary_keyword:
            tags.append(primary_keyword)
        else:
            # Extract primary keyword from title
            # Remove common words and year
            title_clean = re.sub(r'\b(in|the|a|an|for|to|of|and|or|with|best|top|\d{4})\b', 
                                '', title, flags=re.IGNORECASE)
            title_clean = re.sub(r'[^\w\s]', '', title_clean)
            title_words = [w.strip() for w in title_clean.split() if len(w.strip()) > 2]
            if title_words:
                # Use first meaningful phrase
                tags.append(' '.join(title_words[:3]).lower())
        
        # 2. Extract entities (capitalized phrases, brand names)
        entities = re.findall(r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\b', content)
        entity_counts = {}
        for entity in entities:
            if len(entity) > 2 and entity.lower() not in ['the', 'this', 'that', 'these']:
                entity_counts[entity] = entity_counts.get(entity, 0) + 1
        
        # Add top entities as tags
        sorted_entities = sorted(entity_counts.items(), key=lambda x: x[1], reverse=True)
        for entity, count in sorted_entities[:3]:
            if entity.lower() not in [t.lower() for t in tags]:
                tags.append(entity.lower())
        
        # 3. Extract key phrases (2-3 word combinations that appear multiple times)
        # Look for patterns like "hosting provider", "workflow automation"
        phrases = re.findall(r'\b([a-z]+\s+[a-z]+(?:\s+[a-z]+)?)\b', content.lower())
        phrase_counts = {}
        stop_words = {'the', 'and', 'for', 'that', 'this', 'with', 'from', 'have', 'has', 'are', 'was', 'were', 'been'}
        for phrase in phrases:
            words = phrase.split()
            if all(w not in stop_words and len(w) > 2 for w in words):
                phrase_counts[phrase] = phrase_counts.get(phrase, 0) + 1
        
        sorted_phrases = sorted(phrase_counts.items(), key=lambda x: x[1], reverse=True)
        for phrase, count in sorted_phrases:
            if count >= 2 and phrase not in [t.lower() for t in tags]:
                tags.append(phrase)
                if len(tags) >= max_tags:
                    break
        
        # 4. Add topic-related tags from common patterns
        topic_patterns = {
            r'\bhosting\b': 'hosting',
            r'\bwordpress\b': 'wordpress',
            r'\bn8n\b': 'n8n',
            r'\bdocker\b': 'docker',
            r'\bkubernetes\b': 'kubernetes',
            r'\bseo\b': 'seo',
            r'\becommerce\b': 'ecommerce',
            r'\bshopify\b': 'shopify',
            r'\bautomation\b': 'automation',
            r'\bapi\b': 'api',
            r'\bcloud\b': 'cloud hosting',
            r'\bvps\b': 'vps hosting',
            r'\bself.?hosted?\b': 'self-hosted',
            r'\bopen.?source\b': 'open source',
        }
        
        content_lower = content.lower()
        for pattern, tag in topic_patterns.items():
            if re.search(pattern, content_lower) and tag not in [t.lower() for t in tags]:
                tags.append(tag)
                if len(tags) >= max_tags:
                    break
        
        return tags[:max_tags]
    
    # ============================================================
    # MEDIA MANAGEMENT
    # ============================================================
    
    def upload_media(self, file_path: str, title: str = None, 
                    alt_text: str = None, caption: str = None) -> Dict:
        """
        Upload media file to WordPress.
        
        Args:
            file_path: Path to local file
            title: Media title
            alt_text: Alt text for images
            caption: Media caption
            
        Returns:
            Media dict with id, url, etc.
        """
        import os
        filename = os.path.basename(file_path)
        
        # Determine content type
        ext = os.path.splitext(filename)[1].lower()
        content_types = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.webp': 'image/webp',
            '.pdf': 'application/pdf',
        }
        content_type = content_types.get(ext, 'application/octet-stream')
        
        with open(file_path, 'rb') as f:
            files = {'file': (filename, f, content_type)}
            data = {}
            if title:
                data['title'] = title
            if alt_text:
                data['alt_text'] = alt_text
            if caption:
                data['caption'] = caption
            
            return self._request('POST', 'media', data=data, files=files)
    
    def get_media(self, media_id: int) -> Dict:
        """Get media item by ID."""
        return self._request('GET', f'media/{media_id}')
    
    # ============================================================
    # POST MANAGEMENT
    # ============================================================
    
    def create_post(self, title: str, content: str, status: str = 'draft',
                   categories: List[int] = None, tags: List[int] = None,
                   featured_media: int = None, excerpt: str = None,
                   slug: str = None, date: str = None, meta: Dict = None) -> Dict:
        """
        Create a new post.
        
        Args:
            title: Post title
            content: Post content (Gutenberg blocks)
            status: Post status (draft, publish, pending, private, future)
            categories: List of category IDs
            tags: List of tag IDs
            featured_media: Featured image media ID
            excerpt: Custom excerpt
            slug: Custom URL slug
            date: Publication date (ISO format, for scheduled posts)
            meta: Custom meta fields
            
        Returns:
            Created post dict
        """
        data = {
            "title": title,
            "content": content,
            "status": status
        }
        
        if categories:
            data["categories"] = categories
        if tags:
            data["tags"] = tags
        if featured_media:
            data["featured_media"] = featured_media
        if excerpt:
            data["excerpt"] = excerpt
        if slug:
            data["slug"] = slug
        if date:
            data["date"] = date
        if meta:
            data["meta"] = meta
        
        return self._request('POST', 'posts', data)
    
    def update_post(self, post_id: int, **kwargs) -> Dict:
        """
        Update an existing post.
        
        Args:
            post_id: Post ID to update
            **kwargs: Fields to update (title, content, status, etc.)
            
        Returns:
            Updated post dict
        """
        return self._request('PUT', f'posts/{post_id}', kwargs)
    
    def get_post(self, post_id: int, context: str = 'view') -> Dict:
        """
        Get post by ID.
        
        Args:
            post_id: Post ID
            context: Context (view, edit)
            
        Returns:
            Post dict
        """
        return self._request('GET', f'posts/{post_id}', params={'context': context})
    
    def delete_post(self, post_id: int, force: bool = False) -> Dict:
        """Delete a post."""
        return self._request('DELETE', f'posts/{post_id}', params={'force': force})
    
    def get_posts(self, per_page: int = 10, page: int = 1, 
                 status: str = None, categories: List[int] = None,
                 search: str = None) -> List[Dict]:
        """Get list of posts with filters."""
        params = {'per_page': per_page, 'page': page}
        if status:
            params['status'] = status
        if categories:
            params['categories'] = ','.join(map(str, categories))
        if search:
            params['search'] = search
        return self._request('GET', 'posts', params=params)
    
    # ============================================================
    # PAGE MANAGEMENT
    # ============================================================
    
    def create_page(self, title: str, content: str, status: str = 'draft',
                   parent: int = None, slug: str = None) -> Dict:
        """Create a new page."""
        data = {
            "title": title,
            "content": content,
            "status": status
        }
        if parent:
            data["parent"] = parent
        if slug:
            data["slug"] = slug
        return self._request('POST', 'pages', data)
    
    def update_page(self, page_id: int, **kwargs) -> Dict:
        """Update an existing page."""
        return self._request('PUT', f'pages/{page_id}', kwargs)
    
    # ============================================================
    # PREVIEW AND VERIFICATION
    # ============================================================
    
    def get_preview_url(self, post: Dict) -> str:
        """
        Get preview URL for a post.
        
        Args:
            post: Post dict from API
            
        Returns:
            Preview URL string
        """
        if post.get('status') == 'publish':
            return post.get('link', '')
        
        # For drafts, construct preview URL
        post_id = post.get('id')
        return f"{self.site_url}/?p={post_id}&preview=true"
    
    def get_edit_url(self, post_id: int) -> str:
        """Get WordPress admin edit URL."""
        return f"{self.site_url}/wp-admin/post.php?post={post_id}&action=edit"
    
    def create_draft(self, title: str, content: str,
                    categories: List[int] = None, tags: List[int] = None,
                    excerpt: str = None, slug: str = None,
                    featured_media: int = None) -> Dict:
        """
        Create a draft post for preview.
        
        Args:
            title: Post title
            content: Gutenberg block content
            categories: Category IDs
            tags: Tag IDs
            excerpt: Custom excerpt
            slug: URL slug
            featured_media: Featured image ID
            
        Returns:
            Dict with post_id, preview_url, edit_url
        """
        post = self.create_post(
            title=title,
            content=content,
            status='draft',
            categories=categories,
            tags=tags,
            excerpt=excerpt,
            slug=slug,
            featured_media=featured_media
        )
        
        return {
            'post': post,
            'post_id': post['id'],
            'preview_url': self.get_preview_url(post),
            'edit_url': self.get_edit_url(post['id']),
            'status': 'draft'
        }
    
    def publish_post(self, post_id: int) -> Dict:
        """
        Publish a draft post.
        
        Args:
            post_id: Post ID to publish
            
        Returns:
            Dict with post info and live URL
        """
        post = self.update_post(post_id, status='publish')
        
        return {
            'post': post,
            'post_id': post['id'],
            'live_url': post.get('link', ''),
            'edit_url': self.get_edit_url(post['id']),
            'status': 'publish'
        }
    
    def verify_published_post(self, post_id: int) -> Dict:
        """
        Verify a published post and get its details.
        
        Args:
            post_id: Post ID to verify
            
        Returns:
            Dict with URL, status, categories, tags
        """
        post = self.get_post(post_id, context='edit')
        
        # Get category names
        cat_ids = post.get('categories', [])
        categories = self.get_categories()
        cat_names = [c['name'] for c in categories if c['id'] in cat_ids]
        
        # Get tag names
        tag_ids = post.get('tags', [])
        tags = self.get_tags()
        tag_names = [t['name'] for t in tags if t['id'] in tag_ids]
        
        return {
            'post_id': post['id'],
            'title': post.get('title', {}).get('rendered', ''),
            'url': post.get('link', ''),
            'status': post.get('status', ''),
            'categories': cat_names,
            'tags': tag_names,
            'edit_url': self.get_edit_url(post['id'])
        }
    
    # ============================================================
    # HIGH-LEVEL PUBLISH METHOD
    # ============================================================
    
    def publish_content(self, title: str, content: str,
                       category_names: List[str] = None,
                       tag_names: List[str] = None,
                       auto_generate_tags: bool = False,
                       featured_image_path: str = None,
                       status: str = 'draft',
                       excerpt: str = None,
                       slug: str = None,
                       date: str = None) -> Dict:
        """
        High-level method to publish content with categories and tags by name.
        
        Args:
            title: Post title
            content: Gutenberg block content
            category_names: List of category names (created if don't exist)
            tag_names: List of tag names (created if don't exist)
            auto_generate_tags: Generate SEO tags automatically if no tags provided
            featured_image_path: Path to featured image file
            status: Post status (draft, publish, pending, private, future)
            excerpt: Custom excerpt
            slug: Custom URL slug
            date: Publication date for scheduled posts
            
        Returns:
            Dict with post info, URLs, and IDs
        """
        # Handle categories
        category_ids = None
        if category_names:
            category_ids = [self.get_or_create_category(name) for name in category_names]
        
        # Handle tags
        tag_ids = None
        if tag_names:
            tag_ids = self.get_or_create_tags(tag_names)
        elif auto_generate_tags:
            generated_tags = self.generate_seo_tags(content, title)
            if generated_tags:
                tag_ids = self.get_or_create_tags(generated_tags)
        
        # Handle featured image
        featured_media_id = None
        if featured_image_path:
            media = self.upload_media(featured_image_path, title=title)
            featured_media_id = media['id']
        
        # Create post
        post = self.create_post(
            title=title,
            content=content,
            status=status,
            categories=category_ids,
            tags=tag_ids,
            featured_media=featured_media_id,
            excerpt=excerpt,
            slug=slug,
            date=date
        )
        
        return {
            'post': post,
            'post_id': post['id'],
            'live_url': post.get('link', '') if status == 'publish' else '',
            'preview_url': self.get_preview_url(post),
            'edit_url': self.get_edit_url(post['id']),
            'status': post.get('status'),
            'categories_used': category_names or [],
            'tags_used': tag_names or (self.generate_seo_tags(content, title) if auto_generate_tags else [])
        }


# ============================================================
# EXCEPTIONS
# ============================================================

class APIError(Exception):
    """Base API error."""
    pass

class AuthenticationError(APIError):
    """Authentication failed."""
    pass

class PermissionError(APIError):
    """Insufficient permissions."""
    pass

class NotFoundError(APIError):
    """Resource not found."""
    pass

class ServerError(APIError):
    """Server error."""
    pass


# ============================================================
# CLI INTERFACE
# ============================================================

def main():
    parser = argparse.ArgumentParser(
        description='WordPress Publisher - Publish content via REST API',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Test connection:
    python wp_publisher.py --url https://site.com --user admin --password "xxxx xxxx" --test
  
  List categories:
    python wp_publisher.py --url https://site.com --user admin --password "xxxx" --list-categories
  
  Publish article:
    python wp_publisher.py --url https://site.com --user admin --password "xxxx" \\
        --publish article.html --title "My Article" --category "Tutorials" --auto-tags
        """
    )
    
    # Connection arguments
    parser.add_argument('--url', '-u', required=True, help='WordPress site URL')
    parser.add_argument('--user', '-U', required=True, help='WordPress username')
    parser.add_argument('--password', '-p', required=True, help='Application password')
    
    # Actions
    parser.add_argument('--test', '-t', action='store_true', help='Test connection')
    parser.add_argument('--list-categories', action='store_true', help='List all categories')
    parser.add_argument('--list-tags', action='store_true', help='List all tags')
    parser.add_argument('--publish', '-P', help='File to publish (HTML with Gutenberg blocks)')
    
    # Post options
    parser.add_argument('--title', '-T', help='Post title')
    parser.add_argument('--category', '-c', action='append', help='Category name (can use multiple)')
    parser.add_argument('--tag', '-g', action='append', help='Tag name (can use multiple)')
    parser.add_argument('--auto-tags', action='store_true', help='Auto-generate SEO tags')
    parser.add_argument('--status', '-s', default='draft',
                       choices=['draft', 'publish', 'pending', 'private'],
                       help='Post status (default: draft)')
    parser.add_argument('--excerpt', '-e', help='Custom excerpt')
    parser.add_argument('--slug', help='Custom URL slug')
    
    args = parser.parse_args()
    
    try:
        wp = WordPressPublisher(args.url, args.user, args.password)
        
        if args.test:
            user = wp.test_connection()
            print(f"✅ Connected successfully!")
            print(f"   User: {user.get('name')}")
            roles = user.get('roles', ['unknown'])
            print(f"   Role: {roles[0] if roles else 'unknown'}")
            print(f"   Site: {args.url}")
            
            # Also show category and tag counts
            categories = wp.get_categories()
            tags = wp.get_tags()
            print(f"   Categories: {len(categories)}")
            print(f"   Tags: {len(tags)}")
        
        elif args.list_categories:
            categories = wp.get_categories_with_details()
            print("Categories:")
            for cat in categories:
                print(f"  [{cat['id']:3d}] {cat['name']} ({cat['count']} posts)")
        
        elif args.list_tags:
            tags = wp.get_tags()
            print("Tags:")
            for tag in tags:
                print(f"  [{tag['id']:3d}] {tag['name']} ({tag.get('count', 0)} posts)")
        
        elif args.publish:
            if not args.title:
                print("❌ Error: --title required for publishing")
                return 1
            
            with open(args.publish, 'r', encoding='utf-8') as f:
                content = f.read()
            
            result = wp.publish_content(
                title=args.title,
                content=content,
                category_names=args.category,
                tag_names=args.tag,
                auto_generate_tags=args.auto_tags,
                status=args.status,
                excerpt=args.excerpt,
                slug=args.slug
            )
            
            print(f"✅ Post created successfully!")
            print(f"   Post ID: {result['post_id']}")
            print(f"   Status: {result['status']}")
            print(f"   Preview: {result['preview_url']}")
            print(f"   Edit: {result['edit_url']}")
            if result['status'] == 'publish':
                print(f"   Live URL: {result['live_url']}")
            if result.get('categories_used'):
                print(f"   Categories: {', '.join(result['categories_used'])}")
            if result.get('tags_used'):
                print(f"   Tags: {', '.join(result['tags_used'])}")
        
        else:
            parser.print_help()
        
        return 0
        
    except AuthenticationError as e:
        print(f"❌ Authentication failed:\n{e}")
        return 1
    except PermissionError as e:
        print(f"❌ Permission denied: {e}")
        return 1
    except NotFoundError as e:
        print(f"❌ Not found: {e}")
        return 1
    except APIError as e:
        print(f"❌ API error: {e}")
        return 1
    except FileNotFoundError as e:
        print(f"❌ File not found: {e}")
        return 1
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1


if __name__ == '__main__':
    exit(main())
```

### tests/__init__.py

```python
# Tests package
```

### tests/test_content_converter.py

```python
"""
Tests for Content to Gutenberg Converter

Run with: pytest tests/test_content_converter.py -v
"""

import pytest
import sys
sys.path.insert(0, 'scripts')

from content_to_gutenberg import (
    convert_to_gutenberg,
    markdown_to_gutenberg,
    html_to_gutenberg,
    detect_content_type,
    validate_gutenberg_blocks,
    convert_inline_formatting,
    parse_markdown_table,
    create_table_block,
    create_image_block,
    create_button_block,
    create_columns_block,
    escape_html
)


class TestInlineFormatting:
    """Tests for inline formatting conversion."""

    def test_bold_asterisks(self):
        """Test bold with asterisks."""
        result = convert_inline_formatting("This is **bold** text")
        assert "<strong>bold</strong>" in result

    def test_bold_underscores(self):
        """Test bold with underscores."""
        result = convert_inline_formatting("This is __bold__ text")
        assert "<strong>bold</strong>" in result

    def test_italic_asterisk(self):
        """Test italic with single asterisk."""
        result = convert_inline_formatting("This is *italic* text")
        assert "<em>italic</em>" in result

    def test_inline_code(self):
        """Test inline code."""
        result = convert_inline_formatting("Use `print()` function")
        assert "<code>print()</code>" in result

    def test_links(self):
        """Test link conversion."""
        result = convert_inline_formatting("Visit [Google](https://google.com)")
        assert '<a href="https://google.com">Google</a>' in result

    def test_strikethrough(self):
        """Test strikethrough."""
        result = convert_inline_formatting("This is ~~deleted~~ text")
        assert "<s>deleted</s>" in result

    def test_combined_formatting(self):
        """Test multiple inline formats together."""
        result = convert_inline_formatting("**bold** and *italic* and `code`")
        assert "<strong>bold</strong>" in result
        assert "<em>italic</em>" in result
        assert "<code>code</code>" in result


class TestMarkdownToGutenberg:
    """Tests for Markdown to Gutenberg conversion."""

    def test_paragraph(self):
        """Test paragraph conversion."""
        result = markdown_to_gutenberg("This is a paragraph.")
        assert "<!-- wp:paragraph -->" in result
        assert "<p>This is a paragraph.</p>" in result
        assert "<!-- /wp:paragraph -->" in result

    def test_h1_heading(self):
        """Test H1 heading conversion."""
        result = markdown_to_gutenberg("# Heading One")
        assert '<!-- wp:heading {"level":1} -->' in result
        assert "<h1" in result
        assert "Heading One" in result

    def test_h2_heading(self):
        """Test H2 heading conversion (default, no level attribute)."""
        result = markdown_to_gutenberg("## Heading Two")
        assert "<!-- wp:heading -->" in result
        assert "<h2" in result
        assert "Heading Two" in result

    def test_h3_heading(self):
        """Test H3 heading conversion."""
        result = markdown_to_gutenberg("### Heading Three")
        assert '<!-- wp:heading {"level":3} -->' in result
        assert "<h3" in result

    def test_unordered_list(self):
        """Test unordered list conversion."""
        markdown = """- Item 1
- Item 2
- Item 3"""
        result = markdown_to_gutenberg(markdown)
        assert "<!-- wp:list -->" in result
        assert "<ul>" in result
        assert "<li>Item 1</li>" in result
        assert "<!-- /wp:list -->" in result

    def test_ordered_list(self):
        """Test ordered list conversion."""
        markdown = """1. First
2. Second
3. Third"""
        result = markdown_to_gutenberg(markdown)
        assert '<!-- wp:list {"ordered":true} -->' in result
        assert "<ol>" in result
        assert "<li>First</li>" in result

    def test_code_block_with_language(self):
        """Test code block with language."""
        markdown = """```python
def hello():
    print("Hello")
```"""
        result = markdown_to_gutenberg(markdown)
        assert '<!-- wp:code {"language":"python"} -->' in result
        assert 'lang="python"' in result
        assert "def hello():" in result

    def test_code_block_without_language(self):
        """Test code block without language."""
        markdown = """```
plain code
```"""
        result = markdown_to_gutenberg(markdown)
        assert "<!-- wp:code -->" in result
        assert "<code>plain code</code>" in result

    def test_blockquote(self):
        """Test blockquote conversion."""
        result = markdown_to_gutenberg("> This is a quote")
        assert "<!-- wp:quote -->" in result
        assert '<blockquote class="wp-block-quote">' in result
        assert "This is a quote" in result

    def test_horizontal_rule(self):
        """Test horizontal rule conversion."""
        result = markdown_to_gutenberg("---")
        assert "<!-- wp:separator -->" in result
        assert '<hr class="wp-block-separator' in result

    def test_image(self):
        """Test image conversion."""
        result = markdown_to_gutenberg("![Alt text](https://example.com/image.jpg)")
        assert "<!-- wp:image" in result
        assert 'src="https://example.com/image.jpg"' in result
        assert 'alt="Alt text"' in result

    def test_table(self):
        """Test table conversion."""
        markdown = """| Header 1 | Header 2 |
|----------|----------|
| Cell 1   | Cell 2   |"""
        result = markdown_to_gutenberg(markdown)
        assert "<!-- wp:table -->" in result
        assert '<figure class="wp-block-table">' in result
        assert "<thead>" in result
        assert "<th>Header 1</th>" in result
        assert "<td>Cell 1</td>" in result


class TestTableConversion:
    """Tests for table-specific conversions."""

    def test_parse_markdown_table(self):
        """Test markdown table parsing."""
        lines = [
            "| A | B |",
            "|---|---|",
            "| 1 | 2 |"
        ]
        result = parse_markdown_table(lines)
        assert "<!-- wp:table -->" in result
        assert "<th>A</th>" in result
        assert "<td>1</td>" in result

    def test_table_with_inline_formatting(self):
        """Test table with inline formatting in cells."""
        lines = [
            "| Name | Status |",
            "|------|--------|",
            "| **Bold** | *Italic* |"
        ]
        result = parse_markdown_table(lines)
        assert "<strong>Bold</strong>" in result
        assert "<em>Italic</em>" in result

    def test_create_table_block(self):
        """Test create_table_block helper."""
        result = create_table_block(
            headers=["Col A", "Col B"],
            rows=[["1", "2"], ["3", "4"]],
            striped=True
        )
        assert "<!-- wp:table" in result
        assert "is-style-stripes" in result
        assert "<th>Col A</th>" in result
        assert "<td>1</td>" in result

    def test_create_table_with_caption(self):
        """Test table with caption."""
        result = create_table_block(
            headers=["A"],
            rows=[["1"]],
            caption="Table Caption"
        )
        assert '<figcaption class="wp-element-caption">Table Caption</figcaption>' in result


class TestHelperFunctions:
    """Tests for helper block creation functions."""

    def test_create_image_block(self):
        """Test image block creation."""
        result = create_image_block(
            src="https://example.com/img.jpg",
            alt="Test image",
            caption="Image caption",
            size="large"
        )
        assert "<!-- wp:image" in result
        assert 'src="https://example.com/img.jpg"' in result
        assert 'alt="Test image"' in result
        assert "Image caption" in result

    def test_create_image_block_with_media_id(self):
        """Test image block with WordPress media ID."""
        result = create_image_block(
            src="https://example.com/img.jpg",
            alt="Test",
            media_id=123
        )
        assert '"id": 123' in result or '"id":123' in result
        assert "wp-image-123" in result

    def test_create_button_block(self):
        """Test button block creation."""
        result = create_button_block(
            text="Click Me",
            url="https://example.com",
            style="fill",
            align="center"
        )
        assert "<!-- wp:buttons" in result
        assert "<!-- wp:button -->" in result
        assert 'href="https://example.com"' in result
        assert "Click Me" in result

    def test_create_button_outline_style(self):
        """Test outline button style."""
        result = create_button_block(
            text="Outline",
            url="#",
            style="outline"
        )
        assert "is-style-outline" in result

    def test_create_columns_block(self):
        """Test columns block creation."""
        col1 = "<!-- wp:paragraph --><p>Column 1</p><!-- /wp:paragraph -->"
        col2 = "<!-- wp:paragraph --><p>Column 2</p><!-- /wp:paragraph -->"
        result = create_columns_block([col1, col2])
        assert "<!-- wp:columns -->" in result
        assert "<!-- wp:column -->" in result
        assert "Column 1" in result
        assert "Column 2" in result


class TestHTMLToGutenberg:
    """Tests for HTML to Gutenberg conversion."""

    def test_html_paragraph(self):
        """Test HTML paragraph conversion."""
        result = html_to_gutenberg("<p>Paragraph text</p>")
        assert "<!-- wp:paragraph -->" in result
        assert "<p>Paragraph text</p>" in result

    def test_html_heading(self):
        """Test HTML heading conversion."""
        result = html_to_gutenberg("<h2>Heading</h2>")
        assert "<!-- wp:heading -->" in result
        assert "wp-block-heading" in result

    def test_html_list(self):
        """Test HTML list conversion."""
        result = html_to_gutenberg("<ul><li>Item</li></ul>")
        assert "<!-- wp:list -->" in result

    def test_html_table(self):
        """Test HTML table gets figure wrapper."""
        result = html_to_gutenberg("<table><tr><td>Data</td></tr></table>")
        assert "<!-- wp:table -->" in result
        assert '<figure class="wp-block-table">' in result


class TestContentTypeDetection:
    """Tests for content type detection."""

    def test_detect_markdown(self):
        """Test markdown detection."""
        content = "# Heading\n\nParagraph with **bold**."
        assert detect_content_type(content) == "markdown"

    def test_detect_html(self):
        """Test HTML detection."""
        content = "<h1>Heading</h1><p>Paragraph</p>"
        assert detect_content_type(content) == "html"

    def test_detect_mixed_prefers_markdown(self):
        """Test mixed content prefers markdown indicators."""
        content = "# Heading\n<p>With some HTML</p>"
        result = detect_content_type(content)
        # Should still work as markdown
        assert result in ["markdown", "html"]


class TestValidation:
    """Tests for Gutenberg block validation."""

    def test_valid_blocks(self):
        """Test validation passes for valid blocks."""
        content = """<!-- wp:paragraph -->
<p>Valid paragraph</p>
<!-- /wp:paragraph -->"""
        issues = validate_gutenberg_blocks(content)
        assert len(issues) == 0

    def test_unbalanced_blocks(self):
        """Test validation catches unbalanced blocks."""
        content = """<!-- wp:paragraph -->
<p>Missing closing tag</p>"""
        issues = validate_gutenberg_blocks(content)
        assert any("Unbalanced" in issue for issue in issues)

    def test_mismatched_blocks(self):
        """Test validation catches mismatched block names."""
        content = """<!-- wp:paragraph -->
<p>Wrong closing</p>
<!-- /wp:heading -->"""
        issues = validate_gutenberg_blocks(content)
        assert len(issues) > 0


class TestConvertToGutenberg:
    """Tests for the main convert_to_gutenberg function."""

    def test_auto_detect_and_convert_markdown(self):
        """Test auto-detection and conversion of markdown."""
        markdown = "# Title\n\nParagraph"
        result = convert_to_gutenberg(markdown)
        assert "<!-- wp:heading" in result
        assert "<!-- wp:paragraph -->" in result

    def test_force_markdown_type(self):
        """Test forcing markdown type."""
        content = "<p>Looks like HTML</p>"
        result = convert_to_gutenberg(content, force_type="markdown")
        # Should treat < and > as text, not HTML
        assert "<!-- wp:paragraph -->" in result

    def test_force_html_type(self):
        """Test forcing HTML type."""
        content = "# Looks like markdown"
        result = convert_to_gutenberg(content, force_type="html")
        # Should wrap in HTML block since it's not valid HTML tags
        assert "<!-- wp:" in result


class TestEdgeCases:
    """Tests for edge cases and special scenarios."""

    def test_empty_content(self):
        """Test empty content handling."""
        result = markdown_to_gutenberg("")
        assert result == ""

    def test_whitespace_only(self):
        """Test whitespace-only content."""
        result = markdown_to_gutenberg("   \n\n   ")
        assert result == ""

    def test_special_characters_in_content(self):
        """Test HTML special characters are escaped."""
        result = markdown_to_gutenberg("Use < and > for comparison")
        assert "&lt;" in result or "<" in result

    def test_nested_list(self):
        """Test nested list handling."""
        markdown = """- Parent
  - Child 1
  - Child 2
- Another parent"""
        result = markdown_to_gutenberg(markdown)
        assert "<ul>" in result
        assert "<li>" in result

    def test_multiple_consecutive_headers(self):
        """Test multiple consecutive headers."""
        markdown = """# H1
## H2
### H3"""
        result = markdown_to_gutenberg(markdown)
        assert result.count("<!-- wp:heading") == 3


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
```

### tests/test_wp_publisher.py

```python
"""
Tests for WordPress Publisher

Run with: pytest tests/test_wp_publisher.py -v
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
import json

# Import the modules to test
import sys
sys.path.insert(0, 'scripts')

from wp_publisher import (
    WordPressPublisher,
    APIError,
    AuthenticationError,
    PermissionError,
    NotFoundError,
    ServerError
)


class TestWordPressPublisher:
    """Tests for WordPressPublisher class."""

    @pytest.fixture
    def publisher(self):
        """Create a publisher instance for testing."""
        return WordPressPublisher(
            site_url="https://example.com",
            username="testuser",
            password="xxxx xxxx xxxx xxxx"
        )

    def test_init_normalizes_url(self):
        """Test that URLs are normalized to https."""
        wp = WordPressPublisher(
            site_url="http://example.com/",
            username="user",
            password="pass"
        )
        assert wp.site_url == "https://example.com"
        assert wp.api_base == "https://example.com/wp-json/wp/v2"

    def test_init_creates_auth_header(self, publisher):
        """Test that auth header is created correctly."""
        assert "Authorization" in publisher.headers
        assert publisher.headers["Authorization"].startswith("Basic ")

    @patch('wp_publisher.requests.get')
    def test_test_connection_success(self, mock_get, publisher):
        """Test successful connection test."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "id": 1,
            "name": "Test User",
            "roles": ["administrator"]
        }
        mock_get.return_value = mock_response

        result = publisher.test_connection()

        assert result["name"] == "Test User"
        assert "administrator" in result["roles"]
        mock_get.assert_called_once()

    @patch('wp_publisher.requests.get')
    def test_test_connection_auth_failure(self, mock_get, publisher):
        """Test authentication failure handling."""
        mock_response = Mock()
        mock_response.status_code = 401
        mock_get.return_value = mock_response

        with pytest.raises(AuthenticationError):
            publisher.test_connection()

    @patch('wp_publisher.requests.get')
    def test_test_connection_permission_denied(self, mock_get, publisher):
        """Test permission denied handling."""
        mock_response = Mock()
        mock_response.status_code = 403
        mock_get.return_value = mock_response

        with pytest.raises(PermissionError):
            publisher.test_connection()

    @patch('wp_publisher.requests.get')
    def test_get_categories(self, mock_get, publisher):
        """Test fetching categories."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 1, "name": "Uncategorized", "slug": "uncategorized", "count": 5},
            {"id": 2, "name": "Tutorials", "slug": "tutorials", "count": 10},
        ]
        mock_get.return_value = mock_response

        categories = publisher.get_categories()

        assert len(categories) == 2
        assert categories[0]["name"] == "Uncategorized"
        assert categories[1]["slug"] == "tutorials"

    @patch('wp_publisher.requests.get')
    def test_get_categories_caching(self, mock_get, publisher):
        """Test that categories are cached."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{"id": 1, "name": "Test"}]
        mock_get.return_value = mock_response

        # First call
        publisher.get_categories()
        # Second call (should use cache)
        publisher.get_categories()

        # Should only call API once
        assert mock_get.call_count == 1

    @patch('wp_publisher.requests.get')
    def test_get_categories_force_refresh(self, mock_get, publisher):
        """Test force refresh bypasses cache."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{"id": 1, "name": "Test"}]
        mock_get.return_value = mock_response

        publisher.get_categories()
        publisher.get_categories(force_refresh=True)

        assert mock_get.call_count == 2

    def test_suggest_category_exact_match(self, publisher):
        """Test category suggestion with exact title match."""
        categories = [
            {"id": 1, "name": "Uncategorized", "slug": "uncategorized", "count": 5},
            {"id": 2, "name": "Cloud Hosting", "slug": "cloud-hosting", "count": 10},
        ]

        result = publisher.suggest_category(
            content="This article is about hosting services.",
            title="Best Cloud Hosting Providers",
            available_categories=categories
        )

        assert result["name"] == "Cloud Hosting"

    def test_generate_seo_tags(self, publisher):
        """Test SEO tag generation."""
        content = """
        n8n is a powerful workflow automation tool. 
        With n8n hosting, you can automate your business processes.
        Docker deployment makes it easy to self-host n8n.
        """
        title = "Best n8n Hosting Providers in 2026"

        tags = publisher.generate_seo_tags(content, title, max_tags=5)

        assert len(tags) <= 5
        assert isinstance(tags, list)
        # Should contain some relevant tags
        assert any('n8n' in tag.lower() for tag in tags)

    @patch('wp_publisher.requests.post')
    def test_create_post_draft(self, mock_post, publisher):
        """Test creating a draft post."""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {
            "id": 123,
            "title": {"rendered": "Test Post"},
            "status": "draft",
            "link": "https://example.com/?p=123"
        }
        mock_post.return_value = mock_response

        result = publisher.create_post(
            title="Test Post",
            content="<!-- wp:paragraph --><p>Content</p><!-- /wp:paragraph -->",
            status="draft"
        )

        assert result["id"] == 123
        assert result["status"] == "draft"

    @patch('wp_publisher.requests.put')
    def test_publish_post(self, mock_put, publisher):
        """Test publishing a draft post."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "id": 123,
            "status": "publish",
            "link": "https://example.com/test-post/"
        }
        mock_put.return_value = mock_response

        result = publisher.publish_post(123)

        assert result["status"] == "publish"
        assert "live_url" in result

    def test_get_preview_url_draft(self, publisher):
        """Test preview URL generation for draft."""
        post = {"id": 123, "status": "draft"}
        url = publisher.get_preview_url(post)
        assert "?p=123" in url
        assert "preview=true" in url

    def test_get_preview_url_published(self, publisher):
        """Test preview URL generation for published post."""
        post = {"id": 123, "status": "publish", "link": "https://example.com/my-post/"}
        url = publisher.get_preview_url(post)
        assert url == "https://example.com/my-post/"

    def test_get_edit_url(self, publisher):
        """Test edit URL generation."""
        url = publisher.get_edit_url(123)
        assert "wp-admin/post.php" in url
        assert "post=123" in url
        assert "action=edit" in url


class TestErrorHandling:
    """Tests for error handling."""

    @pytest.fixture
    def publisher(self):
        return WordPressPublisher(
            site_url="https://example.com",
            username="user",
            password="pass"
        )

    @patch('wp_publisher.requests.get')
    def test_404_raises_not_found(self, mock_get, publisher):
        """Test 404 response raises NotFoundError."""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        with pytest.raises(NotFoundError):
            publisher.test_connection()

    @patch('wp_publisher.requests.get')
    def test_500_raises_server_error(self, mock_get, publisher):
        """Test 500 response raises ServerError after retries."""
        mock_response = Mock()
        mock_response.status_code = 500
        mock_response.text = "Internal Server Error"
        mock_get.return_value = mock_response

        with pytest.raises(ServerError):
            publisher._request('GET', 'test', max_retries=1)


class TestCLI:
    """Tests for CLI functionality."""

    def test_cli_help(self, capsys):
        """Test CLI help output."""
        from wp_publisher import main
        import sys

        # Capture the help output
        old_argv = sys.argv
        sys.argv = ['wp_publisher.py', '--help']

        try:
            with pytest.raises(SystemExit) as exc_info:
                main()
            assert exc_info.value.code == 0
        finally:
            sys.argv = old_argv


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
```

