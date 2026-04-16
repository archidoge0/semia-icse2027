---
name: bear-blog-publisher
description: Publish blog posts to Bear Blog platform. Supports user-provided markdown, AI-generated content, and auto-generated diagrams.
---

# Bear Blog Publisher

Publish blog posts to Bear Blog (https://bearblog.dev/).

## Overview

This skill provides automated publishing capabilities for Bear Blog, including optional AI content generation and diagram generation.

## Authentication Methods (Choose One)

### Method 1: OpenClaw Config (Recommended for Personal Use)

Add to your `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "bear-blog-publisher": {
      "email": "your@email.com",
      "password": "yourpassword"
    }
  }
}
```

**Security**: File permissions should be set to 600 (readable only by owner).

### Method 2: Environment Variables (Recommended for CI/CD)

```bash
export BEAR_BLOG_EMAIL="your@email.com"
export BEAR_BLOG_PASSWORD="yourpassword"
```

**Security**: Credentials exist only in memory, not written to disk.

### Method 3: Runtime Parameters (Recommended for Multi-User)

Provide credentials when calling the skill:

```python
publisher = BearBlogPublisher(email="user@example.com", password="secret")
```

**Security**: Caller (chat bot, web app, etc.) manages credential lifecycle.

## AI Content Generation (Optional)

To use AI content generation, configure one of the following:

### OpenAI

```bash
export OPENAI_API_KEY="sk-..."
```

### Kimi

```bash
export KIMI_API_KEY="your-kimi-api-key"
```

### Usage

```python
publisher = BearBlogPublisher()
content = publisher.generate_content(
    topic="Python best practices",
    provider="openai",  # or "kimi"
    tone="professional",
    length="medium"
)
result = publisher.publish(title="My Post", content=content)
```

## Priority Order

1. Runtime parameters (highest priority)
2. Environment variables
3. OpenClaw config (lowest priority)

## Capabilities

### 1. Publish Blog Post

**Input:**
- `title` (string): Blog post title
- `content` (string): Markdown content
- `email` (string, optional): Bear Blog email
- `password` (string, optional): Bear Blog password

**Output:**
- Published URL or error message

### 2. AI Content Generation (Optional)

Generate blog content using OpenAI or Kimi API.

### 3. Generate Diagram (Optional)

For technical topics, generates architecture diagrams using HTML/CSS + Playwright.

## Security Best Practices

1. **Never commit credentials to git**
2. **Use environment variables in production**
3. **Set file permissions to 600 for config files**
4. **Use runtime parameters for multi-user scenarios**

## Security Considerations

This skill makes several operational choices that users should be aware of:

### 1. Playwright Browser Download
- **Why**: Required for generating architecture diagrams as PNG images
- **Size**: ~100MB Chromium browser
- **Alternative**: Skip diagram generation if not needed

### 2. Temporary Files
- **Location**: `/tmp/diagram.html` and `/tmp/diagram.png`
- **Purpose**: Intermediate files for diagram generation
- **Cleanup**: Files are overwritten on each run, not explicitly deleted

### 3. `--no-sandbox` Flag
- **Why**: Required for running Chromium in containerized/Docker environments
- **Risk**: Slightly reduced browser isolation
- **Mitigation**: Only used for local HTML-to-image conversion, no external URLs loaded

### 4. Plaintext Password Storage (Optional)
- **Config file**: Only if user chooses Method 1
- **Recommendation**: Use environment variables (Method 2) or runtime parameters (Method 3) instead
- **If using config**: Always set file permissions to 600

## Example Usage

### With Config File

```bash
# ~/.openclaw/openclaw.json configured
You: "Publish a blog about Python tips"
AI: [Uses config credentials, publishes]
```

### With Environment Variables

```bash
export BEAR_BLOG_EMAIL="user@example.com"
export BEAR_BLOG_PASSWORD="secret"

You: "Publish a blog about Python tips"
AI: [Uses env vars, publishes]
```

### With AI Content Generation

```bash
export BEAR_BLOG_EMAIL="user@example.com"
export BEAR_BLOG_PASSWORD="secret"
export OPENAI_API_KEY="sk-..."

You: "Write and publish a blog about Python asyncio"
AI: [Generates content with OpenAI, publishes]
```

### With Runtime Parameters

```python
# In your chat bot code
email = get_user_email()  # Ask user
password = get_user_password()  # Ask user

publisher = BearBlogPublisher(email=email, password=password)
result = publisher.publish(title="My Post", content="# Content")
```

## Implementation

- Uses Bear Blog web API
- CSRF token authentication
- Session-based (no persistent storage)
- Playwright for diagram generation
- OpenAI/Kimi API for content generation

## License

MIT

## [Additional Markdown]

### README.md

# Bear Blog Publisher

Publish blog posts to Bear Blog - supports user-provided markdown, AI-generated content, and auto-generated diagrams.

## Features

- **Triple Auth Methods**: Config file, environment variables, or runtime parameters
- **AI Content Generation**: Optional auto-generation using OpenAI or Kimi
- **Auto Diagrams**: Generates architecture diagrams for technical posts

## Installation

```bash
clawhub install bear-blog-publisher
```

## Authentication (Choose One)

### Method 1: OpenClaw Config File

Edit `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "bear-blog-publisher": {
      "email": "your@email.com",
      "password": "yourpassword"
    }
  }
}
```

Set secure permissions:
```bash
chmod 600 ~/.openclaw/openclaw.json
```

### Method 2: Environment Variables

```bash
export BEAR_BLOG_EMAIL="your@email.com"
export BEAR_BLOG_PASSWORD="yourpassword"
```

### Method 3: Runtime Parameters

```python
from bear_blog_publisher import BearBlogPublisher

publisher = BearBlogPublisher(
    email="your@email.com",
    password="yourpassword"
)
```

## AI Content Generation (Optional)

To use AI content generation, configure one of the following API keys:

### OpenAI
```bash
export OPENAI_API_KEY="sk-..."
```

### Kimi
```bash
export KIMI_API_KEY="your-kimi-api-key"
```

### Usage
```python
publisher = BearBlogPublisher()
content = publisher.generate_content(
    topic="Python best practices",
    provider="openai",  # or "kimi"
    tone="professional",
    length="medium"
)
result = publisher.publish(title="My Post", content=content)
```

## Usage Examples

### AI-Generated Content
```
You: "Write and publish a blog about remote work tips"
AI: [Generates content with OpenAI/Kimi, publishes]
     ✅ Published: https://bearblog.dev/yourname/remote-work-tips/
```

### User-Provided Content
```
You: "Publish this as a blog: [paste your markdown]"
AI: [Publishes your exact content]
     ✅ Published: https://bearblog.dev/yourname/your-post/
```

## Security Notes

- **No persistent credential storage** - credentials only exist in memory during execution
- **Session-only authentication** - no tokens stored between runs
- **Config file permission check** - warns if readable by others
- **Priority**: Runtime > Environment > Config

### Operational Considerations

1. **Playwright Browser** (~100MB download) - Required for diagram generation
2. **Temporary Files** - Created in `/tmp/` for diagram processing
3. **`--no-sandbox`** - Used for container compatibility
4. **Plaintext Config** - Optional; use env vars for better security

## Requirements

- Bear Blog account
- Python 3.8+
- Playwright (auto-installed, ~100MB browser download)
- OpenAI or Kimi API key (optional, for AI content generation)

## License

MIT

### examples/blog-draft.md

# How to Auto-Publish to Bear Blog with OpenClaw

*A complete guide to using the Bear Blog Publisher skill*

---

## Introduction

[Bear Blog](https://bearblog.dev/) is a privacy-focused, no-tracking blogging platform that lets you write without distractions. But what if you want to automate your publishing workflow? 

Enter **Bear Blog Publisher** — an OpenClaw skill that enables automatic blog publishing with optional AI content generation and diagram creation. In this guide, I'll walk you through how to set it up and share my real-world experience integrating it with Feishu (Lark) assistant.

**Skill URL:** https://clawhub.ai/CatTalk2/bear-blog-publisher

---

## What You'll Need

Before we begin, make sure you have:

1. A Bear Blog account (free at https://bearblog.dev/)
2. OpenClaw installed and configured
3. (Optional) OpenAI or Kimi API key for AI content generation

---

## Installation

Installing the skill is straightforward:

```bash
clawhub install bear-blog-publisher
```

This will:
- Install the Python dependencies (`requests`, `playwright`)
- Download Playwright browsers (~100MB) for diagram generation

---

## Configuration: Three Ways to Authenticate

The skill supports three authentication methods, listed in priority order:

### Method 1: Environment Variables (Recommended for CI/CD)

```bash
export BEAR_BLOG_EMAIL="your@email.com"
export BEAR_BLOG_PASSWORD="yourpassword"
export OPENAI_API_KEY="sk-..."  # Optional, for AI generation
export KIMI_API_KEY="..."       # Optional, alternative to OpenAI
```

### Method 2: OpenClaw Config File

Edit `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "bear-blog-publisher": {
      "email": "your@email.com",
      "password": "yourpassword"
    }
  }
}
```

**Security tip:** Set file permissions to 600:
```bash
chmod 600 ~/.openclaw/openclaw.json
```

### Method 3: Runtime Parameters

For multi-user scenarios or chatbot integrations:

```python
from bear_blog_publisher import BearBlogPublisher

publisher = BearBlogPublisher(
    email="your@email.com",
    password="yourpassword"
)
```

---

## Usage Examples

### Example 1: Publish Your Own Content

```python
publisher = BearBlogPublisher()
result = publisher.publish(
    title="My First Auto-Published Post",
    content="# Hello World\n\nThis is my blog content in Markdown."
)
print(result['url'])  # https://bearblog.dev/username/my-first-auto-published-post/
```

### Example 2: AI-Generated Content

```python
publisher = BearBlogPublisher()

# Generate content with OpenAI
content = publisher.generate_content(
    topic="Python best practices for beginners",
    provider="openai",  # or "kimi"
    tone="professional",
    length="medium"  # short, medium, or long
)

# Publish the generated content
result = publisher.publish(
    title="Python Best Practices Guide",
    content=content
)
```

### Example 3: With Auto-Generated Diagram

```python
publisher = BearBlogPublisher()

# Generate an architecture diagram
diagram_path = BearBlogPublisher.generate_diagram(
    title="System Architecture",
    components=["Frontend", "API Gateway", "Backend", "Database"]
)

# Publish with the diagram
result = publisher.publish(
    title="Our System Architecture",
    content="Here's how our system works:",
    image_path=diagram_path
)
```

---

## Real-World Integration: Feishu (Lark) Assistant

I integrated Bear Blog Publisher with Feishu (Lark) to create a seamless blogging workflow. Here's the complete process:

### Step 1: Request a Blog Post

Simply send a message to your Feishu assistant:

![Requesting a blog post via Feishu](https://bear-images.sfo2.cdn.digitaloceanspaces.com/cattalk/feishu-request.webp)

*Screenshot: Asking the Feishu assistant to write a blog about the Bear Blog Publisher skill*

### Step 2: Provide Credentials

The assistant will ask for your Bear Blog credentials to proceed:

![Providing credentials](https://bear-images.sfo2.cdn.digitaloceanspaces.com/cattalk/feishu-credentials.webp)

*Screenshot: The assistant requests Bear Blog email and password*

### Step 3: Publish Success

Once published, you'll receive confirmation:

![Publish success](https://bear-images.sfo2.cdn.digitaloceanspaces.com/cattalk/feishu-success.webp)

*Screenshot: Confirmation message showing successful publication*

### Step 4: View Your Published Blog

The blog is now live on Bear Blog:

![Published blog](https://bear-images.sfo2.cdn.digitaloceanspaces.com/cattalk/blog-published.webp)

*Screenshot: The final published blog post on Bear Blog*

### The Complete Workflow

1. **User sends a request** via Feishu: "Write a blog about..."
2. **Feishu bot** receives the message and forwards it to OpenClaw
3. **OpenClaw** uses the Bear Blog Publisher skill to:
   - Generate content using AI (OpenAI/Kimi)
   - Create diagrams if needed
   - Publish to Bear Blog
4. **User receives** the published URL back in Feishu

### Key Benefits

- **No context switching**: Write and publish without leaving Feishu
- **AI-powered**: Automatic content generation with professional quality
- **Visual diagrams**: Auto-generated architecture diagrams for technical posts
- **Secure**: Credentials managed via environment variables or runtime parameters

---

## How to Upload Images

To include images in your blog posts:

```python
publisher = BearBlogPublisher()

# Upload a local image
result = publisher.publish(
    title="Post with Image",
    content="Check out this diagram:",
    image_path="/path/to/your/image.png"
)

# The image will be automatically uploaded to Bear Blog's CDN
# and embedded in your post
```

**Supported formats:** PNG, JPG, GIF
**Max size:** Check Bear Blog's current limits

---

## Security Considerations

The skill includes several operational choices you should be aware of:

1. **Playwright browser download** (~100MB) — Required for diagram generation
2. **Temporary files** — Created in `/tmp/` for diagram processing
3. **`--no-sandbox` flag** — Used for container compatibility
4. **Plaintext config option** — Optional; prefer environment variables

All of these are documented and can be mitigated based on your security requirements.

---

## Conclusion

The Bear Blog Publisher skill bridges the gap between Bear Blog's simplicity and automated publishing workflows. Whether you're a solo blogger or integrating with team communication tools like Feishu, it provides a flexible, secure way to publish content.

**Get started today:**
```bash
clawhub install bear-blog-publisher
```

**Questions or feedback?** Visit the [skill page](https://clawhub.ai/CatTalk2/bear-blog-publisher) or open an issue on GitHub.

---

*Happy blogging!* 📝

### examples/sample.md

# Sample Blog Post

This is a sample blog post created with Bear Blog Publisher.

## Introduction

Your introduction here...

## Main Content

Your main content here...

## Conclusion

Your conclusion here...


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cattalk2",
  "slug": "bear-blog-publisher",
  "displayName": "Bear Blog Publisher",
  "latest": {
    "version": "1.0.13",
    "publishedAt": 1771357957617,
    "commit": "https://github.com/openclaw/skills/commit/d19f0eb8e4c6e61c630b37417fece4bd6084141f"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771353223946,
      "commit": "https://github.com/openclaw/skills/commit/df95d8eaa9f8e3ce915d9d9c8515ef18af516e95"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1771352400953,
      "commit": "https://github.com/openclaw/skills/commit/08a6b45c4e04983c375eee8ffbeb4b1c9aff1b0c"
    }
  ]
}
```

### package.json

```json
{
  "name": "bear-blog-publisher",
  "version": "1.0.2",
  "description": "Publish blog posts to Bear Blog - supports user-provided markdown, AI-generated content, and auto-generated diagrams.",
  "author": "OpenClaw Community",
  "license": "MIT",
  "homepage": "https://github.com/CatTalk2/bear-blog-publisher",
  "bugs": {
    "url": "https://github.com/CatTalk2/bear-blog-publisher/issues"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/CatTalk2/bear-blog-publisher.git"
  },
  "keywords": [
    "bearblog",
    "blog",
    "publish",
    "automation",
    "content"
  ],
  "openclaw": {
    "requires": {
      "bins": ["python3"],
      "python": ["requests", "playwright"]
    },
    "install": [
      {
        "id": "playwright",
        "kind": "python",
        "package": "playwright",
        "label": "Install Playwright Python package"
      },
      {
        "id": "playwright-browsers",
        "kind": "script",
        "command": "playwright install chromium",
        "label": "Download Playwright browsers (~100MB)"
      }
    ],
    "env": {
      "BEAR_BLOG_EMAIL": {
        "description": "Bear Blog email (optional, can also use config file or runtime params)"
      },
      "BEAR_BLOG_PASSWORD": {
        "description": "Bear Blog password (optional, can also use config file or runtime params)"
      },
      "OPENAI_API_KEY": {
        "description": "OpenAI API key for AI content generation (optional)"
      },
      "KIMI_API_KEY": {
        "description": "Kimi API key for AI content generation (optional)"
      }
    },
    "config": {
      "schema": {
        "skills": {
          "type": "object",
          "properties": {
            "bear-blog-publisher": {
              "type": "object",
              "properties": {
                "email": {
                  "type": "string",
                  "description": "Bear Blog email (optional if using env vars or runtime params)"
                },
                "password": {
                  "type": "string",
                  "description": "Bear Blog password (optional if using env vars or runtime params)"
                }
              }
            }
          }
        }
      }
    },
    "entry": {
      "when": "user wants to publish a blog post to Bear Blog",
      "examples": [
        "Publish a blog about Python best practices",
        "Write a blog post about my travel experience",
        "Create a blog about system design"
      ]
    }
  }
}
```

### scripts/publish.py

```python
#!/usr/bin/env python3
"""
Bear Blog Publisher - Core Module
Supports 3 authentication methods and optional AI content generation
"""

import requests
import re
import json
import os
import stat
from typing import Optional, Dict, Any, Literal
from pathlib import Path
from playwright.sync_api import sync_playwright


class BearBlogPublisher:
    """Bear Blog publishing functionality with secure credential handling"""
    
    def __init__(self, email: Optional[str] = None, password: Optional[str] = None):
        """
        Initialize publisher with credentials.
        
        Priority:
        1. Runtime parameters (highest)
        2. Environment variables
        3. OpenClaw config file (lowest)
        
        Args:
            email: Bear Blog email (optional, will check other sources)
            password: Bear Blog password (optional, will check other sources)
        """
        self.email, self.password = self._resolve_credentials(email, password)
        
        if not self.email or not self.password:
            raise ValueError(
                "Bear Blog credentials not found. "
                "Provide as arguments, set environment variables (BEAR_BLOG_EMAIL, BEAR_BLOG_PASSWORD), "
                "or configure in ~/.openclaw/openclaw.json"
            )
    
    def _resolve_credentials(self, email: Optional[str], password: Optional[str]) -> tuple:
        """Resolve credentials from multiple sources with priority"""
        # Priority 1: Runtime parameters
        if email and password:
            return email, password
        
        # Priority 2: Environment variables
        env_email = os.environ.get('BEAR_BLOG_EMAIL')
        env_password = os.environ.get('BEAR_BLOG_PASSWORD')
        if env_email and env_password:
            return env_email, env_password
        
        # Priority 3: OpenClaw config file
        config_path = Path.home() / '.openclaw' / 'openclaw.json'
        if config_path.exists():
            try:
                with open(config_path, 'r') as f:
                    config = json.load(f)
                skill_config = config.get('skills', {}).get('bear-blog-publisher', {})
                config_email = skill_config.get('email')
                config_password = skill_config.get('password')
                if config_email and config_password:
                    # Check file permissions (should be 600)
                    file_stat = config_path.stat()
                    if file_stat.st_mode & stat.S_IRWXG or file_stat.st_mode & stat.S_IRWXO:
                        print("Warning: Config file is readable by others. Run: chmod 600 ~/.openclaw/openclaw.json")
                    return config_email, config_password
            except (json.JSONDecodeError, KeyError):
                pass
        
        return None, None
    
    def generate_content(self, topic: str, provider: Literal['openai', 'kimi'] = 'openai', 
                        tone: str = 'professional', length: str = 'medium') -> str:
        """
        Generate blog content using AI.
        
        Args:
            topic: What to write about
            provider: LLM provider ('openai' or 'kimi')
            tone: Writing style (professional, casual, technical)
            length: short, medium, or long
            
        Returns:
            Generated markdown content
        """
        length_words = {'short': '300-500', 'medium': '800-1200', 'long': '1500-2500'}
        word_count = length_words.get(length, '800-1200')
        
        prompt = f"""Write a blog post about: {topic}

Requirements:
- Tone: {tone}
- Length: {word_count} words
- Format: Markdown
- Include: Introduction, main content with examples, conclusion
- Use proper markdown formatting (headers, lists, code blocks if relevant)

Write the content now:"""

        if provider == 'openai':
            return self._generate_openai(prompt)
        elif provider == 'kimi':
            return self._generate_kimi(prompt)
        else:
            raise ValueError(f"Unsupported provider: {provider}")
    
    def _generate_openai(self, prompt: str) -> str:
        """Generate content using OpenAI API"""
        api_key = os.environ.get('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable not set")
        
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-4",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 2000
            }
        )
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    
    def _generate_kimi(self, prompt: str) -> str:
        """Generate content using Kimi API"""
        api_key = os.environ.get('KIMI_API_KEY')
        if not api_key:
            raise ValueError("KIMI_API_KEY environment variable not set")
        
        response = requests.post(
            "https://api.moonshot.cn/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "kimi-k2.5",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 2000
            }
        )
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    
    def upload_image(self, image_path: str) -> Dict[str, Any]:
        """
        Upload an image to Bear Blog and return the URL.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Dict with 'success' (bool) and 'url' (str) or 'error' (str)
        """
        try:
            if not os.path.exists(image_path):
                return {'success': False, 'error': f'File not found: {image_path}'}
            
            session = requests.Session()
            
            # Login
            login_page = session.get("https://bearblog.dev/accounts/login/")
            csrf_match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', login_page.text)
            if not csrf_match:
                return {'success': False, 'error': 'Could not get CSRF token'}
            
            csrf_token = csrf_match.group(1)
            
            login_data = {
                'csrfmiddlewaretoken': csrf_token,
                'login': self.email,
                'password': self.password,
                'remember': 'on'
            }
            headers = {
                'Referer': 'https://bearblog.dev/accounts/login/',
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
            }
            
            session.post("https://bearblog.dev/accounts/login/", 
                      data=login_data, headers=headers, allow_redirects=True)
            
            # Upload image
            upload_url = "https://bearblog.dev/cattalk/dashboard/upload-image/"
            with open(image_path, 'rb') as f:
                files = {'file': (os.path.basename(image_path), f, 'image/png')}
                upload_response = session.post(upload_url, files=files,
                                             headers={'Referer': 'https://bearblog.dev/cattalk/dashboard/posts/'})
            
            if upload_response.status_code == 200:
                try:
                    image_urls = json.loads(upload_response.text)
                    if image_urls and len(image_urls) > 0:
                        return {'success': True, 'url': image_urls[0]}
                    else:
                        return {'success': False, 'error': 'No URL returned from upload'}
                except json.JSONDecodeError as e:
                    return {'success': False, 'error': f'Invalid JSON response: {e}'}
            else:
                return {'success': False, 'error': f'HTTP {upload_response.status_code}: {upload_response.text}'}
                
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def publish(self, title: str, content: str, image_path: Optional[str] = None) -> Dict[str, Any]:
        """
        Publish a blog post.
        
        Args:
            title: Blog post title
            content: Markdown content
            image_path: Optional path to image file
            
        Returns:
            Dict with 'success' (bool) and 'url' (str) or 'error' (str)
        """
        try:
            session = requests.Session()
            
            # Login
            login_page = session.get("https://bearblog.dev/accounts/login/")
            csrf_match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', login_page.text)
            if not csrf_match:
                return {'success': False, 'error': 'Could not get CSRF token'}
            
            csrf_token = csrf_match.group(1)
            
            login_data = {
                'csrfmiddlewaretoken': csrf_token,
                'login': self.email,
                'password': self.password,
                'remember': 'on'
            }
            headers = {
                'Referer': 'https://bearblog.dev/accounts/login/',
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
            }
            
            session.post("https://bearblog.dev/accounts/login/", 
                      data=login_data, headers=headers, allow_redirects=True)
            
            # Upload image if provided
            image_url = None
            if image_path and os.path.exists(image_path):
                try:
                    upload_url = "https://bearblog.dev/cattalk/dashboard/upload-image/"
                    with open(image_path, 'rb') as f:
                        files = {'file': (os.path.basename(image_path), f, 'image/png')}
                        upload_response = session.post(upload_url, files=files,
                                                     headers={'Referer': 'https://bearblog.dev/cattalk/dashboard/posts/'})
                    if upload_response.status_code == 200:
                        try:
                            image_urls = json.loads(upload_response.text)
                            if image_urls and len(image_urls) > 0:
                                image_url = image_urls[0]
                                print(f"Image uploaded: {image_url}")
                        except json.JSONDecodeError:
                            print(f"Image upload response: {upload_response.text}")
                    else:
                        print(f"Image upload failed: HTTP {upload_response.status_code}")
                except Exception as e:
                    print(f"Image upload error: {e}")
            
            # Create post
            new_url = "https://bearblog.dev/cattalk/dashboard/posts/new/"
            new_page = session.get(new_url)
            csrf_match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', new_page.text)
            if not csrf_match:
                return {'success': False, 'error': 'Could not get CSRF token for new post'}
            csrf_token = csrf_match.group(1)
            
            # Remove title from content if it exists (Bear Blog auto-displays title)
            body_content = content
            # Remove common title patterns from content
            title_patterns = [
                rf'^#\s*{re.escape(title)}\s*\n?',
                rf'^#\s*.*\n\n',
            ]
            for pattern in title_patterns:
                body_content = re.sub(pattern, '', body_content, flags=re.IGNORECASE)
            
            # Add image at the beginning if uploaded
            if image_url:
                body_content = f"![Image]({image_url})\n\n{body_content}"
            
            header_content = f"title: {title}"
            
            form_data = {
                'csrfmiddlewaretoken': csrf_token,
                'header_content': header_content,
                'body_content': body_content,
                'publish': 'true'
            }
            
            headers['Referer'] = new_url
            response = session.post(new_url, data=form_data, headers=headers, allow_redirects=True)
            
            if response.status_code == 200:
                return {'success': True, 'url': response.url}
            else:
                return {'success': False, 'error': f'HTTP {response.status_code}'}
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def generate_diagram(title: str, components: list) -> str:
        """Generate architecture diagram"""
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
body {{
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: #f8f9fa;
    padding: 40px;
}}
.container {{
    width: 1000px;
    margin: 0 auto;
}}
.title {{
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    margin-bottom: 30px;
    color: #1a1a1a;
}}
.diagram {{
    display: flex;
    justify-content: space-between;
    gap: 20px;
}}
.box {{
    flex: 1;
    background: white;
    border-radius: 8px;
    padding: 20px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    border-left: 4px solid #4A90D9;
}}
.box-title {{
    font-weight: bold;
    margin-bottom: 10px;
    color: #4A90D9;
}}
.item {{
    padding: 8px;
    background: #f8f9fa;
    margin-bottom: 8px;
    border-radius: 4px;
    font-size: 14px;
}}
</style>
</head>
<body>
<div class="container">
    <div class="title">{title}</div>
    <div class="diagram">
        {''.join(f'<div class="box"><div class="box-title">{comp}</div></div>' for comp in components)}
    </div>
</div>
</body>
</html>
"""
        
        html_path = '/tmp/diagram.html'
        with open(html_path, 'w') as f:
            f.write(html_content)
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
            page = browser.new_page(viewport={'width': 1100, 'height': 400})
            page.goto(f'file://{html_path}')
            page.wait_for_timeout(500)
            screenshot_path = '/tmp/diagram.png'
            page.screenshot(path=screenshot_path, full_page=True)
            browser.close()
        
        return screenshot_path


# CLI interface
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python publish.py <title> <content_file> [email] [password]")
        print("")
        print("Authentication methods (in priority order):")
        print("  1. Command line arguments: email password")
        print("  2. Environment variables: BEAR_BLOG_EMAIL, BEAR_BLOG_PASSWORD")
        print("  3. Config file: ~/.openclaw/openclaw.json")
        print("")
        print("For AI content generation, set OPENAI_API_KEY or KIMI_API_KEY")
        sys.exit(1)
    
    title = sys.argv[1]
    with open(sys.argv[2], 'r') as f:
        content = f.read()
    
    email = sys.argv[3] if len(sys.argv) > 3 else None
    password = sys.argv[4] if len(sys.argv) > 4 else None
    
    try:
        publisher = BearBlogPublisher(email, password)
        result = publisher.publish(title, content)
        
        if result['success']:
            print(f"Published: {result['url']}")
        else:
            print(f"Error: {result['error']}")
            sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
```

### templates/diagram.html

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: #f8f9fa;
    padding: 40px;
}
.container {
    width: 1000px;
    margin: 0 auto;
}
.title {
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    margin-bottom: 30px;
    color: #1a1a1a;
}
.diagram {
    display: flex;
    justify-content: space-between;
    gap: 20px;
}
.box {
    flex: 1;
    background: white;
    border-radius: 8px;
    padding: 20px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    border-left: 4px solid #4A90D9;
}
.box-title {
    font-weight: bold;
    margin-bottom: 10px;
    color: #4A90D9;
}
.item {
    padding: 8px;
    background: #f8f9fa;
    margin-bottom: 8px;
    border-radius: 4px;
    font-size: 14px;
}
</style>
</head>
<body>
<div class="container">
    <div class="title">System Architecture</div>
    <div class="diagram">
        <div class="box">
            <div class="box-title">Layer 1</div>
            <div class="item">Component A</div>
            <div class="item">Component B</div>
        </div>
        <div class="box">
            <div class="box-title">Layer 2</div>
            <div class="item">Component C</div>
            <div class="item">Component D</div>
        </div>
    </div>
</div>
</body>
</html>
```

