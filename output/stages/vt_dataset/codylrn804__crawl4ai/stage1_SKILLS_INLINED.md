---
name: crawl4ai
description: AI-powered web scraping framework for extracting structured data from websites. Use when Codex needs to crawl, scrape, or extract data from web pages using AI-powered parsing, handle dynamic content, or work with complex HTML structures.
---

# Crawl4ai

## Overview

Crawl4ai is an AI-powered web scraping framework designed to extract structured data from websites efficiently. It combines traditional HTML parsing with AI to handle dynamic content, extract text intelligently, and clean and structure data from complex web pages.

## When to Use This Skill

Use when Codex needs to:
- Extract structured data from web pages (products, articles, forms, tables, etc.)
- Scrape websites with dynamic content or complex JavaScript
- Clean and normalize extracted data from various HTML structures
- Work with APIs or web services that return HTML
- Handle CORS limitations by scraping directly
- Process web content at scale with reliability

**Trigger phrases:**
- "Extract data from this website"
- "Scrape this page for [specific data]"
- "Parse this HTML"
- "Get data from [URL]"
- "Extract structured information from [website]"
- "Scrape [website] for [data type]"
- "Web scrape [URL]"

## Quick Start

### Basic Usage

```python
from crawl4ai import AsyncWebCrawler, BrowserMode

async def scrape_page(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            browser_mode=BrowserMode.LATEST,
            headless=True
        )
        return result.markdown, result.clean_html
```

### Extracting Structured Data

```python
from crawl4ai import AsyncWebCrawler, JsonModeScreener
import json

async def extract_products(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            screenshot=True,
            javascript=True,
            bypass_cache=True
        )
        # Extract product data
        products = []
        for item in result.extracted_content:
            if item['type'] == 'product':
                products.append({
                    'name': item['name'],
                    'price': item['price'],
                    'url': item['url']
                })
        return products
```

## Common Tasks

### Web Scraping Basics

**Scenario:** User wants to scrape a website for all article titles.

```python
from crawl4ai import AsyncWebCrawler

async def scrape_articles(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            javascript=True,
            verbose=True
        )
        # Extract article titles from HTML
        articles = result.extracted_content if result.extracted_content else []
        titles = [item.get('name', item.get('text', '')) for item in articles]
        return titles
```

**Trigger:** "Scrape this site for article titles" or "Get all titles from [URL]"

### Dynamic Content Handling

**Scenario:** Website loads data via JavaScript.

```python
from crawl4ai import AsyncWebCrawler

async def scrape_dynamic_site(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            javascript=True,  # Wait for JS execution
            wait_for="body",   # Wait for specific element
            delay=1.5,         # Wait time after load
            headless=True
        )
        return result.markdown
```

**Trigger:** "Scrape this dynamic website" or "This page needs JavaScript to load data"

### Structured Data Extraction

**Scenario:** Extract specific fields like prices, descriptions, etc.

```python
from crawl4ai import AsyncWebCrawler

async def extract_product_details(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            screenshot=True,
            js_code="""
                const products = document.querySelectorAll('.product');
                return Array.from(products).map(p => ({
                    name: p.querySelector('.name')?.textContent,
                    price: p.querySelector('.price')?.textContent,
                    url: p.querySelector('a')?.href
                }));
            """
        )
        return result.extracted_content
```

**Trigger:** "Extract product details from this page" or "Get price and name from [URL]"

### HTML Cleaning and Parsing

**Scenario:** Clean messy HTML and extract clean text.

```python
from crawl4ai import AsyncWebCrawler

async def clean_and_parse(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            remove_tags=['script', 'style', 'nav', 'footer', 'header'],
            only_main_content=True
        )
        # Clean and return markdown
        clean_text = result.clean_html
        return clean_text
```

**Trigger:** "Clean this HTML" or "Extract main content from this page"

## Advanced Features

### Custom JavaScript Injection

```python
async def custom_scrape(url, custom_js):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            js_code=custom_js,
            js_only=True  # Only execute JS, don't download resources
        )
        return result.extracted_content
```

### Session Management

```python
from crawl4ai import AsyncWebCrawler

async def multi_page_scrape(base_url, urls):
    async with AsyncWebCrawler() as crawler:
        results = []
        for url in urls:
            result = await crawler.arun(
                url=url,
                session_id=f"session_{url}",
                bypass_cache=True
            )
            results.append({
                'url': url,
                'content': result.markdown,
                'status': result.success
            })
        return results
```

## Best Practices

1. **Always check if the site allows scraping** - Respect robots.txt and terms of service
2. **Use appropriate delays** - Add delays between requests to avoid overwhelming servers
3. **Handle errors gracefully** - Implement retry logic and error handling
4. **Be selective with data** - Extract only what you need, don't dump entire pages
5. **Store data reliably** - Save extracted data in structured formats (JSON, CSV)
6. **Clean URLs** - Handle redirects and malformed URLs

## Error Handling

```python
async def robust_scrape(url):
    try:
        async with AsyncWebCrawler() as crawler:
            result = await crawler.arun(
                url=url,
                timeout=30000  # 30 seconds timeout
            )
            if result.success:
                return result.markdown, result.extracted_content
            else:
                print(f"Scraping failed: {result.error_message}")
                return None, None
    except Exception as e:
        print(f"Scraping error: {str(e)}")
        return None, None
```

## Output Formats

Crawl4ai supports multiple output formats:

- **Markdown**: Clean, readable text (`result.markdown`)
- **Clean HTML**: Structured, cleaned HTML (`result.clean_html`)
- **Extracted Content**: Structured JSON data (`result.extracted_content`)
- **Screenshot**: Visual representation (`result.screenshot`)
- **Links**: All links found on page (`result.links`)

## Resources

### scripts/
Python scripts for common crawling operations:
- `scrape_single_page.py` - Basic scraping utility
- `scrape_multiple_pages.py` - Batch scraping with pagination
- `extract_from_html.py` - HTML parsing helper
- `clean_html.py` - HTML cleaning utility

### references/
Documentation and examples:
- `api_reference.md` - Complete API documentation
- `examples.md` - Common use cases and patterns
- `error_handling.md` - Troubleshooting guide

## [Additional Markdown]

### references/api_reference.md

# Crawl4ai API Reference

## Core Classes

### AsyncWebCrawler

The main crawler class for web scraping operations.

```python
from crawl4ai import AsyncWebCrawler, BrowserMode

async with AsyncWebCrawler() as crawler:
    result = await crawler.arun(
        url=url,
        **kwargs
    )
```

#### Parameters

- **url (str)**: Target URL to scrape
- **browser_mode (BrowserMode)**: Browser mode setting
  - `BrowserMode.LATEST`: Use latest browser
  - `BrowserMode.SLAVERY`: Use scraping ant technology
  - `BrowserMode.BEST`: Auto-select best mode
  - `BrowserMode.FIREFOX`: Use Firefox browser
  - `BrowserMode.CHROME`: Use Chrome browser
- **headless (bool)**: Run in headless mode (default: True)
- **javascript (bool)**: Execute JavaScript (default: False)
- **verbose (bool)**: Print verbose output (default: False)
- **screenshot (bool)**: Capture screenshot (default: False)
- **delay (float)**: Delay after page load in seconds
- **wait_for (str)**: Wait for specific element/selector
- **timeout (int)**: Request timeout in milliseconds
- **bypass_cache (bool)**: Bypass browser cache (default: False)
- **js_code (str)**: Custom JavaScript code to execute
- **js_only (bool)**: Only execute JS, don't download resources (default: False)

#### Result Object

```python
result = {
    'success': bool,           # Whether scraping succeeded
    'status_code': int,        # HTTP status code
    'url': str,                # Final URL after redirects
    'markdown': str,           # Clean markdown text
    'clean_html': str,         # Structured HTML
    'extracted_content': list, # Structured data items
    'links': list,             # All links found
    'error_message': str,      # Error message if failed
    'screenshot': bytes        # Screenshot data if enabled
}
```

## Extracted Content Structure

The `extracted_content` field contains structured data extracted from the page.

### Item Types

```python
extracted_content = [
    {
        'type': 'product',  # Type of content
        'name': 'Product Name',
        'price': '$29.99',
        'url': '/products/item',
        # Additional type-specific fields
        'description': 'Product description...',
        'image': 'image_url',
        # ...
    },
    {
        'type': 'article',
        'title': 'Article Title',
        'author': 'Author Name',
        'publish_date': '2024-01-01',
        # ...
    },
    {
        'type': 'table',
        'headers': ['Name', 'Price', 'Stock'],
        'rows': [
            ['Item 1', '$10', '100'],
            ['Item 2', '$20', '50']
        ]
    }
]
```

## Common Browser Settings

### Headless Browser

```python
async with AsyncWebCrawler() as crawler:
    result = await crawler.arun(
        url=url,
        browser_mode=BrowserMode.LATEST,
        headless=True
    )
```

### JavaScript Execution

```python
async with AsyncWebCrawler() as crawler:
    result = await crawler.arun(
        url=url,
        javascript=True,
        wait_for="body",      # Wait for body element
        delay=1.5             # 1.5 second delay after load
    )
```

### Custom JavaScript

```python
async with AsyncWebCrawler() as crawler:
    result = await crawler.arun(
        url=url,
        js_code="""
            const products = document.querySelectorAll('.product');
            return Array.from(products).map(p => ({
                name: p.querySelector('.name')?.textContent,
                price: p.querySelector('.price')?.textContent,
                url: p.querySelector('a')?.href
            }));
        """,
        js_only=True
    )
    # result.extracted_content will contain the products
```

### Error Handling

```python
async with AsyncWebCrawler() as crawler:
    result = await crawler.arun(url=url, timeout=30000)

    if result.success:
        print(f"Scraped: {result.markdown}")
    else:
        print(f"Error: {result.error_message}")
```

## Advanced Features

### Session Management

```python
from crawl4ai import AsyncWebCrawler

async def multi_page_scrape(base_url):
    async with AsyncWebCrawler() as crawler:
        results = []
        for page in range(1, 11):
            url = f"{base_url}?page={page}"
            result = await crawler.arun(
                url=url,
                session_id=f"session_{page}",
                bypass_cache=True
            )
            results.append(result)
        return results
```

### Custom User Agent

```python
async with AsyncWebCrawler() as crawler:
    result = await crawler.arun(
        url=url,
        user_agent="Mozilla/5.0 (Custom User Agent)"
    )
```

### Blocking Specific Elements

```python
async with AsyncWebCrawler() as crawler:
    result = await crawler.arun(
        url=url,
        remove_tags=['script', 'style', 'nav', 'footer'],
        only_main_content=True
    )
```

## Integration with Other Libraries

### BeautifulSoup for Parsing

```python
from bs4 import BeautifulSoup

html = result.clean_html
soup = BeautifulSoup(html, 'html.parser')

# Find all links
links = [a.get('href') for a in soup.find_all('a', href=True)]

# Extract data by CSS selector
products = soup.select('.product')
for product in products:
    name = product.select_one('.name').text
    price = product.select_one('.price').text
```

### Pandas for Data Analysis

```python
import pandas as pd

# Convert extracted content to DataFrame
df = pd.DataFrame(result.extracted_content)
df.to_csv('scraped_data.csv', index=False)
```

## Performance Tips

1. **Use headless mode** by default to save resources
2. **Set appropriate delays** between requests to avoid overwhelming servers
3. **Use caching** when appropriate to avoid repeated requests
4. **Filter extracted content** to only what you need
5. **Implement retry logic** for failed requests
6. **Use session management** for maintaining state across requests
7. **Set timeouts** to prevent hanging on slow servers

## Error Codes

- `200-299`: Successful requests
- `300-399`: Redirects
- `400-499`: Client errors (invalid URL, blocked by site)
- `500-599`: Server errors (unavailable, down)

### references/error_handling.md

# Crawl4ai Error Handling and Troubleshooting

## Common Errors and Solutions

### 1. "To get started with GitHub CLI, please run: gh auth login"

**Cause:** Not authenticated with GitHub CLI

**Solution:**
```bash
gh auth login
```

---

### 2. "Connection refused" or "DNS lookup failed"

**Cause:** Network connectivity issue or firewall blocking

**Solutions:**
- Check internet connectivity
- Try a VPN if accessing geo-restricted content
- Check if firewall is blocking the connection
- Try a different network

---

### 3. "Page not found" (404)

**Cause:** Invalid URL or page has been moved/deleted

**Solutions:**
- Verify the URL is correct
- Check if the page exists at a different URL
- Try the homepage first
- Look for redirects in the browser

---

### 4. "Access denied" or "403 Forbidden"

**Cause:** Site blocked scraping or requires authentication

**Solutions:**
- Check if the site has robots.txt: `https://site.com/robots.txt`
- Try with a different user-agent
- The site may require login or cookies
- Consider if scraping violates the site's terms of service

---

### 5. "JavaScript not executing" or "Dynamic content not loading"

**Cause:** JavaScript not enabled or not waiting long enough

**Solutions:**
```python
# Enable JavaScript
result = await crawler.arun(
    url=url,
    javascript=True,
    wait_for="body",  # Wait for body to load
    delay=2.0  # Add delay after load
)
```

---

### 6. "Timeout expired"

**Cause:** Request taking too long or site too slow

**Solutions:**
```python
# Increase timeout
result = await crawler.arun(
    url=url,
    timeout=60000  # 60 seconds
)

# Or implement retry logic
async def with_retry(func, max_retries=3):
    for i in range(max_retries):
        try:
            return await func()
        except TimeoutError:
            if i == max_retries - 1:
                raise
            await asyncio.sleep(2 ** i)  # Exponential backoff
```

---

### 7. "Empty result" or "No data extracted"

**Cause:** Selectors incorrect or data not in expected format

**Solutions:**
1. Inspect the page with browser DevTools to find correct selectors
2. Check if JavaScript is needed to load the data
3. Verify the selectors in your code match the HTML structure
4. Use verbose mode to see what's being processed

```python
# Enable verbose mode to see what's happening
result = await crawler.arun(
    url=url,
    verbose=True
)
```

---

### 8. "Memory error" or "Out of memory"

**Cause:** Processing large pages or too many requests

**Solutions:**
- Reduce the amount of content to process
- Process pages in batches with delays
- Use streaming if available
- Close the crawler when done
- Increase system memory

---

### 9. "Rate limit exceeded" (HTTP 429)

**Cause:** Too many requests to the same server

**Solutions:**
```python
# Add delays between requests
for url in urls:
    result = await crawler.arun(url=url)
    await asyncio.sleep(2)  # Wait 2 seconds before next request

# Or use a rate limiter
from asyncio import Semaphore

async def rate_limited_scrape(url, semaphore):
    async with semaphore:
        return await scrape_url(url)

semaphore = asyncio.Semaphore(5)  # Max 5 concurrent requests

# ... then use rate_limited_scrape for each URL
```

---

## Debugging Tips

### Enable Verbose Mode

```python
result = await crawler.arun(
    url=url,
    verbose=True  # Shows detailed progress
)
```

### Check Result Status

```python
async with AsyncWebCrawler() as crawler:
    result = await crawler.arun(url=url)

    if not result.success:
        print(f"Error: {result.error_message}")
        print(f"Status code: {result.status_code}")
        return None
```

### Inspect Page Source

```python
result = await crawler.arun(url=url)

# Save HTML to file for inspection
with open('debug.html', 'w') as f:
    f.write(result.clean_html)

# Use browser DevTools to inspect the saved file
```

### Test Selectors in Browser

```python
# Use browser DevTools (F12) to test CSS selectors
# Check if selectors match the HTML structure
```

### Log Request Details

```python
result = await crawler.arun(
    url=url,
    verbose=True
)

# Check if the final URL is correct
print(f"Final URL: {result.url}")
print(f"Status code: {result.status_code}")
```

---

## Common Issues by Category

### Network Issues

| Issue | Solution |
|-------|----------|
| Connection refused | Check network, try VPN |
| DNS lookup failed | Check DNS settings |
| Slow loading | Increase timeout, add delays |
| SSL errors | Verify URL is https |

### Site-Specific Issues

| Issue | Solution |
|-------|----------|
| Cloudflare protection | Use different browser, add delays |
| Cloudflare bot detection | Use residential proxy, vary user-agent |
| Cloudflare 521/520 | Site is down or under attack |
| CAPTCHA | Site requires human interaction |

### Data Extraction Issues

| Issue | Solution |
|-------|----------|
| No data extracted | Check selectors, enable JavaScript |
| Wrong data | Verify selectors, inspect HTML |
| Incomplete data | Check if lazy loading, wait longer |
| Duplicate data | Check for pagination, avoid re-scraping |

---

## Retry Strategies

### Simple Retry

```python
async def scrape_with_retry(url, max_retries=3):
    for i in range(max_retries):
        result = await crawler.arun(url=url)

        if result.success:
            return result

        print(f"Attempt {i+1} failed: {result.error_message}")
        await asyncio.sleep(2 ** i)  # Exponential backoff

    return None
```

### Exponential Backoff

```python
async def scrape_with_backoff(url):
    import time
    backoff = 1  # Start with 1 second

    while True:
        try:
            result = await crawler.arun(url=url)
            return result
        except Exception as e:
            print(f"Error: {e}. Retrying in {backoff}s...")
            await asyncio.sleep(backoff)
            backoff *= 2  # Double the delay each time
            if backoff > 60:  # Max 60 second delay
                backoff = 60
```

---

## Rate Limiting

### Request Throttling

```python
import asyncio
from collections import deque
from datetime import datetime

class RateLimiter:
    def __init__(self, max_requests, time_window):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = deque()

    async def wait_if_needed(self):
        now = datetime.now()
        # Remove requests outside the time window
        while self.requests and (now - self.requests[0]).total_seconds() > self.time_window:
            self.requests.popleft()

        # If at limit, wait until oldest request expires
        while len(self.requests) >= self.max_requests:
            await asyncio.sleep(1)
            await self.wait_if_needed()

        self.requests.append(now)

# Usage
limiter = RateLimiter(max_requests=10, time_window=60)  # 10 requests per minute

async def rate_limited_scrape(url):
    await limiter.wait_if_needed()
    return await crawler.arun(url=url)
```

---

## Performance Optimization

### Reduce Memory Usage

```python
# Process in smaller batches
async def batch_process(urls, batch_size=10):
    for i in range(0, len(urls), batch_size):
        batch = urls[i:i + batch_size]
        results = await asyncio.gather(*[scrape_url(url) for url in batch])
        yield results
```

### Cache Results

```python
import hashlib
import json
from pathlib import Path

def get_cache_key(url):
    return hashlib.md5(url.encode()).hexdigest()

def is_cached(url):
    cache_file = Path('cache') / f"{get_cache_key(url)}.json"
    return cache_file.exists()

def get_cached_result(url):
    cache_file = Path('cache') / f"{get_cache_key(url)}.json"
    with open(cache_file) as f:
        return json.load(f)

def save_result(url, result):
    cache_file = Path('cache') / f"{get_cache_key(url)}.json"
    Path(cache_file).parent.mkdir(exist_ok=True)
    with open(cache_file, 'w') as f:
        json.dump(result, f)
```

---

## Emergency Troubleshooting

If all else fails:

1. **Save the page source**: Save HTML to file for inspection
2. **Test with browser**: Try accessing the URL in a browser first
3. **Check site status**: Look for site-wide issues or outages
4. **Review logs**: Check verbose output for details
5. **Consider alternatives**: Try different scraping tools or services

### references/examples.md

# Crawl4ai Examples

## Common Scraping Scenarios

### 1. E-commerce Product Scraping

**Scenario:** Extract product information from an online store.

```python
from crawl4ai import AsyncWebCrawler

async def scrape_products(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            javascript=True,  # Product data often loaded via JS
            screenshot=True,
            js_code="""
                const products = document.querySelectorAll('.product-card');
                return Array.from(products).map(p => ({
                    name: p.querySelector('.product-name')?.textContent,
                    price: p.querySelector('.price')?.textContent,
                    url: p.querySelector('a')?.href,
                    image: p.querySelector('img')?.src,
                    rating: p.querySelector('.rating')?.textContent,
                    stock: p.querySelector('.stock')?.textContent
                })).filter(p => p.name);  // Remove items without names
            """
        )

        if result.success:
            products = result.extracted_content
            for product in products:
                print(f"{product['name']}: {product['price']}")
            return products
        return None
```

**User prompt examples:**
- "Extract product details from this e-commerce site"
- "Scrape this page for products with prices"
- "Get all products from this shop"

---

### 2. Article Content Extraction

**Scenario:** Extract article titles, authors, and content from blogs or news sites.

```python
from crawl4ai import AsyncWebCrawler

async def scrape_article(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            javascript=True,
            remove_tags=['script', 'style', 'nav', 'footer', 'comment'],
            only_main_content=True
        )

        if result.success:
            article = {
                'title': None,
                'author': None,
                'publish_date': None,
                'content': result.markdown
            }

            # Try to extract from specific selectors
            if result.extracted_content:
                for item in result.extracted_content:
                    if item.get('type') == 'article':
                        article['title'] = item.get('name', item.get('title'))
                        article['author'] = item.get('author')
                        article['publish_date'] = item.get('date')
                        article['content'] = item.get('text', result.markdown)

            return article
        return None
```

**User prompt examples:**
- "Extract article content from this page"
- "Get title, author, and content from this blog post"
- "Scrape this article for me"

---

### 3. Table Data Extraction

**Scenario:** Extract data from HTML tables.

```python
from crawl4ai import AsyncWebCrawler
import pandas as pd

async def scrape_table(url, table_selector='.data-table'):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            javascript=True
        )

        if result.success and result.extracted_content:
            for item in result.extracted_content:
                if item.get('type') == 'table' and item.get('selector') == table_selector:
                    # Create DataFrame from table data
                    df = pd.DataFrame({
                        col: item['rows'][i][idx]
                        for idx, col in enumerate(item['headers'])
                        for i in range(len(item['rows']))
                    })
                    return df
        return None
```

**User prompt examples:**
- "Extract this table into a CSV file"
- "Get the data from this table"
- "Parse this HTML table"

---

### 4. Pagination Scraping

**Scenario:** Scrape multiple pages of results.

```python
from crawl4ai import AsyncWebCrawler, BrowserMode

async def scrape_paginated(base_url, max_pages=10, delay=2):
    all_results = []
    seen_urls = set()

    async with AsyncWebCrawler() as crawler:
        for page in range(1, max_pages + 1):
            url = f"{base_url}?page={page}"

            # Skip if already scraped
            if url in seen_urls:
                continue
            seen_urls.add(url)

            print(f"Scraping page {page}: {url}")

            result = await crawler.arun(
                url=url,
                browser_mode=BrowserMode.LATEST,
                headless=True,
                javascript=True,
                delay=delay
            )

            if result.success:
                all_results.extend(result.extracted_content or [])
                print(f"  Found {len(result.extracted_content or [])} items")
            else:
                print(f"  Failed to scrape page {page}")
                break

            # Check if next page button is disabled (end of results)
            if not result.extracted_content:
                break

    return all_results
```

**User prompt examples:**
- "Scrape all pages from this search result"
- "Get all results from this pagination site"
- "Scrape this website for all items"

---

### 5. Dynamic Content Handling

**Scenario:** Websites that load data via AJAX or infinite scroll.

```python
from crawl4ai import AsyncWebCrawler

async def scrape_dynamic_site(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            javascript=True,
            wait_for=".content-container",  # Wait for main content
            delay=3,  # Give time for JS to execute
            js_code="""
                // Scroll to bottom to trigger lazy loading
                window.scrollTo(0, document.body.scrollHeight);
                return new Promise(resolve => {
                    setTimeout(() => resolve('scrolled'), 2000);
                });
            """
        )

        if result.success:
            return result.markdown
        return None
```

**User prompt examples:**
- "Scrape this site with dynamic content"
- "This page loads data with JavaScript"
- "Extract content from this infinite scroll page"

---

### 6. API Mock Scraping

**Scenario:** Extract structured data from JSON-LD marked content.

```python
from crawl4ai import AsyncWebCrawler

async def scrape_json_ld(url):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=url, verbose=False)

        if result.success and result.extracted_content:
            # Filter for JSON-LD structured data
            json_ld_data = [
                item for item in result.extracted_content
                if item.get('type') == 'json-ld'
            ]

            if json_ld_data:
                return json_ld_data

            # Or extract manually from page
            import re
            json_ld_pattern = r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>'
            matches = re.findall(json_ld_pattern, result.clean_html, re.DOTALL)

            results = []
            for match in matches:
                try:
                    import json
                    data = json.loads(match)
                    results.extend(data if isinstance(data, list) else [data])
                except:
                    continue

            return results

        return None
```

**User prompt examples:**
- "Extract structured data from this page"
- "Get JSON-LD data from this website"
- "Parse this structured data"

---

### 7. Custom HTML Parsing

**Scenario:** Use CSS selectors to extract specific elements.

```python
from crawl4ai import AsyncWebCrawler

async def custom_extraction(url, selectors):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=url, verbose=False)

        if not result.success:
            return None

        extracted = {}

        for name, selector in selectors.items():
            import bs4
            from bs4 import BeautifulSoup

            soup = BeautifulSoup(result.clean_html, 'html.parser')
            elements = soup.select(selector)

            if elements:
                extracted[name] = [
                    {
                        'text': elem.get_text(strip=True),
                        'html': str(elem)[:500] + '...' if len(str(elem)) > 500 else str(elem)
                    }
                    for elem in elements
                ]
            else:
                extracted[name] = []

        return extracted
```

**Usage:**
```python
selectors = {
    'titles': 'h1, h2, h3',
    'paragraphs': 'p',
    'links': 'a[href]',
    'images': 'img[src]'
}

result = await custom_extraction(url, selectors)
```

**User prompt examples:**
- "Extract headings and paragraphs from this page"
- "Get all links from this site"
- "Parse this HTML for specific elements"

---

### 8. Error Handling and Retry Logic

**Scenario:** Robust scraping with retries and error handling.

```python
from crawl4ai import AsyncWebCrawler
import asyncio

async def robust_scrape(url, max_retries=3, delay=2):
    for attempt in range(max_retries):
        try:
            async with AsyncWebCrawler() as crawler:
                result = await crawler.arun(
                    url=url,
                    timeout=30000,  # 30 seconds
                    headless=True
                )

                if result.success:
                    return result

                print(f"Attempt {attempt + 1} failed: {result.error_message}")

        except Exception as e:
            print(f"Attempt {attempt + 1} error: {str(e)}")

        if attempt < max_retries - 1:
            await asyncio.sleep(delay * (attempt + 1))  # Exponential backoff

    return None
```

---

## Output Formats

### Markdown Output
```python
result.markdown  # Clean, readable text
```

### HTML Output
```python
result.clean_html  # Structured HTML with tags removed
```

### Structured Data
```python
result.extracted_content  # List of structured data items
```

### Links
```python
result.links  # All links found on page
```

### Screenshot
```python
result.screenshot  # Binary image data
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codylrn804",
  "slug": "crawl4ai",
  "displayName": "Crawl4ai",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770545699013,
    "commit": "https://github.com/openclaw/skills/commit/2fb85bd66260b3c944785b7b0f0a04b9762c73f5"
  },
  "history": []
}
```

### scripts/extract_from_html.py

```python
#!/usr/bin/env python3
"""
HTML data extractor using crawl4ai

Extract structured data from HTML using CSS selectors or JSON-LD.

Usage:
    python extract_from_html.py <input_file> <output_file> [--selector <css_selector>]
                              [--json-ld] [--links] [--images]
"""

import asyncio
import argparse
import json
import re
from pathlib import Path

async def extract_from_html(input_file, output_file, css_selector=None, extract_json_ld=True,
                            extract_links=True, extract_images=True):
    """Extract structured data from HTML file."""

    # Read HTML file
    with open(input_file, 'r', encoding='utf-8') as f:
        html_content = f.read()

    from crawl4ai import AsyncWebCrawler

    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=f"file://{input_file}",
            browser_mode=BrowserMode.LATEST,
            headless=True,
            verbose=False
        )

        if not result.success:
            print(f"Error processing HTML: {result.error_message}")
            return None

        extracted_data = {
            'metadata': {
                'input_file': str(input_file),
                'url': f"file://{input_file}",
                'extraction_timestamp': None  # Will set in main
            },
            'extracted_content': result.extracted_content or []
        }

        # Extract by CSS selector if provided
        if css_selector:
            try:
                import bs4
                soup = bs4.BeautifulSoup(html_content, 'html.parser')
                elements = soup.select(css_selector)

                # Extract text from elements
                text_data = []
                for elem in elements:
                    text_data.append(elem.get_text(strip=True))

                extracted_data['css_selector_extraction'] = {
                    'selector': css_selector,
                    'count': len(elements),
                    'results': text_data
                }
            except ImportError:
                print("Warning: beautifulsoup4 not installed. CSS selector extraction requires bs4.")
            except Exception as e:
                print(f"Warning: CSS selector extraction failed: {str(e)}")

        # Extract JSON-LD structured data
        if extract_json_ld:
            json_ld_pattern = r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>'
            json_ld_matches = re.findall(json_ld_pattern, html_content, re.DOTALL)

            if json_ld_matches:
                json_ld_data = []
                for match in json_ld_matches:
                    try:
                        data = json.loads(match)
                        if isinstance(data, list):
                            json_ld_data.extend(data)
                        else:
                            json_ld_data.append(data)
                    except json.JSONDecodeError:
                        continue

                extracted_data['json_ld'] = json_ld_data

        # Extract all links
        if extract_links:
            links = result.links if hasattr(result, 'links') and result.links else []
            extracted_data['links'] = links

        # Extract images
        if extract_images:
            import bs4
            soup = bs4.BeautifulSoup(html_content, 'html.parser')
            images = [img.get('src') for img in soup.find_all('img') if img.get('src')]
            extracted_data['images'] = images

        # Set metadata
        extracted_data['metadata']['extraction_timestamp'] = None  # In real use, this would be a datetime

        # Save results
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(extracted_data, f, indent=2, ensure_ascii=False)

        print(f"✓ Extraction complete!")
        print(f"  - Input file: {input_file}")
        print(f"  - Output file: {output_file}")
        print(f"  - Extracted content items: {len(extracted_data['extracted_content'])}")
        print(f"  - CSS selector matches: {extracted_data.get('css_selector_extraction', {}).get('count', 0)}")

        return extracted_data

def main():
    parser = argparse.ArgumentParser(
        description='Extract structured data from HTML using crawl4ai',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Extract all structured data
  python extract_from_html.py input.html output.json

  # Extract specific elements by CSS selector
  python extract_from_html.py input.html output.json --selector '.product'

  # Extract JSON-LD only
  python extract_from_html.py input.html output.json --json-ld

  # Extract links and images
  python extract_from_html.py input.html output.json --links --images
        """
    )
    parser.add_argument('input_file', help='Input HTML file')
    parser.add_argument('output_file', help='Output JSON file')
    parser.add_argument('--selector', help='CSS selector to extract elements')
    parser.add_argument('--no-json-ld', action='store_true', help='Skip JSON-LD extraction')
    parser.add_argument('--no-links', action='store_true', help='Skip link extraction')
    parser.add_argument('--no-images', action='store_true', help='Skip image extraction')

    args = parser.parse_args()

    # Run extraction
    result = asyncio.run(extract_from_html(
        args.input_file,
        args.output_file,
        args.selector,
        not args.no_json_ld,
        not args.no_links,
        not args.no_images
    ))

    if result is None:
        return 1

    return 0

if __name__ == "__main__":
    exit(main())
```

### scripts/scrape_multiple_pages.py

```python
#!/usr/bin/env python3
"""
Multi-page scraper using crawl4ai with pagination support

Usage:
    python scrape_multiple_pages.py <base_url> <output_dir> [--pages <num_pages>] [--delay <seconds>]
"""

import asyncio
import argparse
import json
import os
from urllib.parse import urljoin, urlparse
from crawl4ai import AsyncWebCrawler, BrowserMode

def get_page_number(url):
    """Extract page number from URL if present."""
    parsed = urlparse(url)
    path_parts = parsed.path.split('/')
    for part in path_parts:
        if part.isdigit():
            return int(part)
    return None

def generate_page_urls(base_url, start_page=1, end_page=1, format='{page}'):
    """Generate URLs for multiple pages."""
    urls = []
    for page in range(start_page, end_page + 1):
        page_url = base_url.replace('{page}', str(page)).replace('[page]', str(page))
        urls.append(page_url)
    return urls

async def scrape_pages(urls, output_dir, delay=2):
    """Scrape multiple pages with delay between requests."""
    os.makedirs(output_dir, exist_ok=True)

    results = []
    success_count = 0
    fail_count = 0

    print(f"Starting to scrape {len(urls)} pages...")
    print(f"Output directory: {output_dir}")
    print(f"Delay between requests: {delay}s\n")

    async with AsyncWebCrawler() as crawler:
        for i, url in enumerate(urls, 1):
            try:
                print(f"[{i}/{len(urls)}] Scraping: {url}")

                result = await crawler.arun(
                    url=url,
                    browser_mode=BrowserMode.LATEST,
                    headless=True,
                    javascript=True,
                    bypass_cache=True
                )

                if result.success:
                    success_count += 1
                    print(f"  ✓ Success: {len(result.markdown)} chars extracted")

                    # Save individual result
                    page_num = get_page_number(url) or i
                    page_data = {
                        'url': url,
                        'page_number': page_num,
                        'success': True,
                        'markdown': result.markdown,
                        'extracted_content': result.extracted_content or [],
                        'status_code': result.status_code
                    }

                    # Save to JSON file
                    output_file = os.path.join(output_dir, f'page_{page_num}.json')
                    with open(output_file, 'w', encoding='utf-8') as f:
                        json.dump(page_data, f, indent=2, ensure_ascii=False)

                    # Also save markdown
                    md_file = os.path.join(output_dir, f'page_{page_num}.md')
                    with open(md_file, 'w', encoding='utf-8') as f:
                        f.write(result.markdown)

                    print(f"  ✓ Saved to: {output_file}")

                else:
                    fail_count += 1
                    print(f"  ✗ Failed: {result.error_message}")

                    page_num = get_page_number(url) or i
                    page_data = {
                        'url': url,
                        'page_number': page_num,
                        'success': False,
                        'error': result.error_message
                    }

                    output_file = os.path.join(output_dir, f'page_{page_num}.json')
                    with open(output_file, 'w', encoding='utf-8') as f:
                        json.dump(page_data, f, indent=2, ensure_ascii=False)

                # Delay between requests
                if i < len(urls):
                    await asyncio.sleep(delay)

            except Exception as e:
                fail_count += 1
                print(f"  ✗ Error: {str(e)}")

                page_num = get_page_number(url) or i
                page_data = {
                    'url': url,
                    'page_number': page_num,
                    'success': False,
                    'error': str(e)
                }

                output_file = os.path.join(output_dir, f'page_{page_num}.json')
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(page_data, f, indent=2, ensure_ascii=False)

                if i < len(urls):
                    await asyncio.sleep(delay)

    # Save summary
    summary = {
        'total_pages': len(urls),
        'success_count': success_count,
        'fail_count': fail_count,
        'results_dir': output_dir
    }

    summary_file = os.path.join(output_dir, 'summary.json')
    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)

    print(f"\n{'='*60}")
    print(f"Scraping complete!")
    print(f"  Total pages: {len(urls)}")
    print(f"  Success: {success_count}")
    print(f"  Failed: {fail_count}")
    print(f"  Summary: {summary_file}")
    print(f"{'='*60}")

    return results

async def main():
    parser = argparse.ArgumentParser(
        description='Scrape multiple pages using crawl4ai',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Scrape pages with pagination
  python scrape_multiple_pages.py https://example.com/page-{page}.json output/

  # Scrape pages with brackets
  python scrape_multiple_pages.py https://example.com/page[page].html output/

  # Scrape first 5 pages
  python scrape_multiple_pages.py https://example.com/page-{page}.json output/ --pages 5

  # Custom delay
  python scrape_multiple_pages.py https://example.com/page-{page}.json output/ --delay 5
        """
    )
    parser.add_argument('base_url', help='Base URL with {page} or [page] placeholder')
    parser.add_argument('output_dir', help='Output directory for scraped data')
    parser.add_argument('--pages', type=int, default=1, help='Number of pages to scrape (default: 1)')
    parser.add_argument('--delay', type=float, default=2, help='Delay between requests in seconds (default: 2)')

    args = parser.parse_args()

    # Generate URLs
    urls = generate_page_urls(args.base_url, 1, args.pages)

    # Scrape pages
    results = await scrape_pages(urls, args.output_dir, args.delay)

if __name__ == "__main__":
    asyncio.run(main())
```

### scripts/scrape_single_page.py

```python
#!/usr/bin/env python3
"""
Single page scraper using crawl4ai

Usage:
    python scrape_single_page.py <url> [--output <output_file>] [--format <format>]

Formats:
    - markdown: Extract clean markdown text
    - html: Extract cleaned HTML
    - json: Extract structured JSON data
    - all: Extract all formats
"""

import asyncio
import argparse
import json
import sys
from crawl4ai import AsyncWebCrawler, BrowserMode

async def scrape_page(url, output_format="all", output_file=None):
    """Scrape a single web page and return results."""
    print(f"Scraping: {url}")

    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=url,
            browser_mode=BrowserMode.LATEST,
            headless=True,
            javascript=True,
            verbose=True
        )

        if not result.success:
            print(f"Error scraping {url}: {result.error_message}")
            return None

        print(f"✓ Successfully scraped: {url}")
        print(f"  - Markdown length: {len(result.markdown)} chars")
        print(f"  - Extracted content items: {len(result.extracted_content) if result.extracted_content else 0}")

        # Prepare results
        results = {
            'url': url,
            'success': True,
            'markdown': result.markdown,
            'clean_html': result.clean_html,
            'extracted_content': result.extracted_content or [],
            'status_code': result.status_code,
            'error': result.error_message
        }

        # Output based on format
        if output_format == "all":
            if output_file:
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(results, f, indent=2, ensure_ascii=False)
                print(f"✓ Results saved to: {output_file}")
        elif output_format == "markdown":
            if output_file:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(result.markdown)
                print(f"✓ Markdown saved to: {output_file}")
            else:
                print(result.markdown)
        elif output_format == "html":
            if output_file:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(result.clean_html)
                print(f"✓ HTML saved to: {output_file}")
            else:
                print(result.clean_html)
        elif output_format == "json":
            if output_file:
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(results, f, indent=2, ensure_ascii=False)
                print(f"✓ JSON results saved to: {output_file}")
            else:
                print(json.dumps(results, indent=2, ensure_ascii=False))

        return results

async def main():
    parser = argparse.ArgumentParser(description='Scrape a single page using crawl4ai')
    parser.add_argument('url', help='URL to scrape')
    parser.add_argument('--output', '-o', help='Output file (default: print to stdout)')
    parser.add_argument('--format', '-f', choices=['markdown', 'html', 'json', 'all'], default='all',
                        help='Output format (default: all)')

    args = parser.parse_args()

    result = await scrape_page(args.url, args.format, args.output)

    if result and not result['success']:
        sys.exit(1)

    sys.exit(0)

if __name__ == "__main__":
    asyncio.run(main())
```

