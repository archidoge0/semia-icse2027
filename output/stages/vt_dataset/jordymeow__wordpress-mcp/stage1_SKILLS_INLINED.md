---
name: wordpress-mcp
description: Manage WordPress sites via MCP (Model Context Protocol) through AI Engine. Use for creating/editing posts, SEO analysis, analytics, media management, taxonomy operations, social media scheduling, multilingual content (Polylang), and any WordPress admin task. Requires AI Engine plugin (free) with MCP Server enabled. Also use when asked about WordPress site management, content workflows, or WP-related tasks.
---

# WordPress MCP

Manage WordPress sites through AI Engine's MCP Server. AI Engine is a free WordPress plugin that exposes a comprehensive MCP interface.

## Setup

The user needs:
1. **AI Engine** plugin installed (free: https://wordpress.org/plugins/ai-engine/)
2. MCP Server enabled in AI Engine → Settings → MCP
3. A **Bearer Token** set in MCP settings

Connection details should be stored in the user's `TOOLS.md`:
```
## WordPress MCP
- **URL:** https://example.com/wp-json/mcp/v1/http
- **Bearer Token:** <token from AI Engine MCP settings>
```

## How to Call MCP Tools

All calls use JSON-RPC 2.0 over HTTP POST:

```bash
curl -s -X POST <MCP_URL> \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"<tool_name>","arguments":{...}}}'
```

### Discovery

List available tools (varies by enabled features):
```json
{"jsonrpc":"2.0","id":1,"method":"tools/list"}
```

Always start with `tools/list` to discover what's enabled on this site.

### Connectivity Check
```json
{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"mcp_ping","arguments":{}}}
```

## MCP Features (Modular)

Tools are grouped into features that the site admin enables in AI Engine → Settings → MCP Features. **Only WordPress core is enabled by default.** Always use `tools/list` to discover what's available.

| Feature | Default | Description |
|---------|---------|-------------|
| **WordPress** | ✅ On | Posts, pages, comments, users, media, taxonomies, settings |
| **Plugins** | Off | Install, activate, update, and modify plugins |
| **Themes** | Off | Install, activate, switch, and customize themes |
| **Database** | Off | Execute SQL queries on the WordPress database |
| **Polylang** | Off | Multilingual content (requires Polylang plugin) |
| **WooCommerce** | Off | Products, orders, customers (requires WooCommerce) |
| **SEO Engine** | Off | SEO analysis, analytics (requires SEO Engine plugin) |
| **Social Engine** | Off | Social media scheduling (requires Social Engine plugin) |
| **Dynamic REST** | Off | Raw access to WordPress REST API |

See `references/features.md` for tool details per feature.

## Common Workflows

### Content Audit (WordPress + SEO Engine)
1. `mwseo_get_seo_statistics` — Overall site health
2. `mwseo_get_posts_needing_seo` — Posts with SEO problems
3. Loop: `mwseo_do_seo_scan` per post → fix with `mwseo_set_seo_title`, `mwseo_set_seo_excerpt`

### Publish a Post (WordPress core)
1. `wp_create_post` with `post_title`, `post_content`, `post_status: "draft"`
2. Optionally set SEO metadata if SEO Engine is enabled
3. `wp_update_post` with `post_status: "publish"` when ready

### Translation Workflow (Polylang)
1. `pll_translation_status` — See coverage gaps
2. `pll_get_posts_missing_translation` with target language
3. `pll_create_translation` — Create translated post linked to original

### Multi-Site Management
Store multiple sites in `TOOLS.md` and select by name:
```
### My Blog
- **URL:** https://blog.example.com/wp-json/mcp/v1/http
- **Token:** abc123

### My Shop
- **URL:** https://shop.example.com/wp-json/mcp/v1/http
- **Token:** xyz789
```

## Tips

- Use `wp_get_post_snapshot` instead of multiple calls — gets post + meta + terms in one request
- Use `wp_alter_post` for search-replace edits instead of re-uploading entire content
- `wp_get_posts` returns no full content by default — use `wp_get_post` for content
- Analytics date params use `start_date` / `end_date` (not camelCase)
- Always run `tools/list` first — available tools depend on which features the admin enabled

## [Additional Markdown]

### references/core-tools.md

# Core WordPress Tools Reference

## Posts & Pages

### wp_get_posts
List posts. Returns: ID, title, status, excerpt, link (no full content).
- `post_type` (string): "post", "page", etc. Default: "post"
- `post_status` (string): "publish", "draft", "any"
- `posts_per_page` (int): Number of results. Default: 10
- `orderby` (string): "date", "title", "modified"
- `order` (string): "DESC" or "ASC"
- `category` (string): Category slug filter
- `tag` (string): Tag slug filter
- `search` (string): Search keyword

### wp_get_post
Get a single post by ID. Returns full content.
- `id` (int, required): Post ID

### wp_get_post_snapshot
Get complete post data in ONE call: all fields, all meta, all terms/taxonomies.
- `id` (int, required): Post ID
- Best for getting complete post context efficiently.

### wp_create_post
Create a post or page.
- `post_title` (string, required)
- `post_content` (string): Markdown accepted
- `post_status` (string): "draft" (default), "publish", "private"
- `post_type` (string): "post", "page"
- `post_excerpt` (string)
- `post_author` (int): User ID
- `meta` (object): Custom fields `{"key": "value"}`
- `terms` (object): Taxonomies `{"category": [1,2], "post_tag": [3]}`

### wp_update_post
Update post fields and/or meta.
- `id` (int, required): Post ID
- `fields` (object): Any post fields (`post_title`, `post_content`, `post_status`, etc.)
- `meta` (object): Custom fields to update

### wp_delete_post
Delete or trash a post.
- `id` (int, required)
- `force` (bool): Skip trash, permanent delete

### wp_alter_post
Search-and-replace inside a post field without re-uploading entire content.
- `id` (int, required)
- `field` (string): Field to alter (default: "post_content")
- `search` (string, required): Text to find
- `replace` (string, required): Replacement text

### wp_count_posts
Count posts by status.
- `post_type` (string): Default "post"

## Media

### wp_get_media
List media items.
- `posts_per_page` (int)
- `mime_type` (string): Filter e.g. "image/jpeg"
- `search` (string)

### wp_upload_media
Upload media from URL.
- `url` (string, required): Image/file URL
- `title` (string)
- `alt_text` (string)
- `caption` (string)

### wp_upload_request
Upload a local file via temporary upload endpoint.
- Returns an upload URL and instructions.

### wp_update_media
Update attachment metadata.
- `id` (int, required)
- `fields` (object): `alt_text`, `title`, `caption`, `description`

### wp_delete_media
Delete an attachment.
- `id` (int, required)
- `force` (bool): Permanent delete

### wp_set_featured_image
Set or remove featured image.
- `post_id` (int, required)
- `media_id` (int): Set to 0 to remove

## Post Meta

### wp_get_post_meta
- `id` (int, required): Post ID
- `key` (string): Specific meta key, or omit for all

### wp_update_post_meta
- `id` (int, required)
- `meta` (object): `{"key": "value"}` — update multiple fields at once

### wp_delete_post_meta
- `id` (int, required)
- `key` (string, required)
- `value` (string): Specific value to remove (omit to remove all)

## Taxonomies & Terms

### wp_get_taxonomies
- `post_type` (string): List taxonomies for a post type

### wp_get_terms
- `taxonomy` (string, required): e.g. "category", "post_tag"
- `search` (string)
- `hide_empty` (bool)

### wp_create_term
- `taxonomy` (string, required)
- `name` (string, required)
- `slug` (string)
- `parent` (int)

### wp_get_post_terms
- `id` (int, required): Post ID
- `taxonomy` (string, required)

### wp_add_post_terms
- `id` (int, required)
- `taxonomy` (string, required)
- `terms` (array): Term IDs
- `append` (bool): true = add to existing, false = replace

## Users

### wp_get_users
- `role` (string): Filter by role
- `number` (int): Limit

### wp_create_user
- `user_login` (string, required)
- `user_email` (string, required)
- `user_pass` (string): Random if omitted
- `role` (string)

### wp_update_user
- `id` (int, required)
- `fields` (object): `user_email`, `display_name`, etc.

## Options

### wp_get_option
- `key` (string, required)

### wp_update_option
- `key` (string, required)
- `value` (mixed, required)

## Plugins

### wp_list_plugins
No parameters. Returns: `[{Name, Version}]`

### references/dev-tools.md

# Developer Tools Reference

Theme and plugin file management, and direct database queries.

## Theme Management

### wp_list_themes
List installed themes with status.

### wp_switch_theme
- `stylesheet` (string, required): Theme directory name

### wp_create_theme
Create a new theme from scratch.
- `name` (string, required)
- `template` (string): Parent theme for child themes

### wp_copy_theme
- `source` (string, required): Source theme slug
- `name` (string, required): New theme name

### wp_rename_theme
- `old_name` (string, required)
- `new_name` (string, required)

### wp_delete_theme
- `stylesheet` (string, required)

### wp_theme_mkdir
Create a directory in a theme.
- `theme` (string, required)
- `path` (string, required)

### wp_theme_list_dir
List files in a theme directory.
- `theme` (string, required)
- `path` (string): Subdirectory (default: root)

### wp_theme_get_file
Read a theme file's contents.
- `theme` (string, required)
- `path` (string, required)

### wp_theme_put_file
Write/create a file in a theme.
- `theme` (string, required)
- `path` (string, required)
- `content` (string, required)

### wp_theme_alter_file
Search-replace in a theme file.
- `theme` (string, required)
- `path` (string, required)
- `search` (string, required)
- `replace` (string, required)

### wp_theme_delete_path
Delete a file/directory in a theme.
- `theme` (string, required)
- `path` (string, required)

### wp_theme_set_screenshot
Set theme screenshot image.
- `theme` (string, required)
- `url` (string, required): Image URL

## Plugin Management

### wp_list_plugins_detailed
Detailed plugin list with file paths, versions, active status.

### wp_activate_plugin
- `plugin` (string, required): Plugin file path (e.g. "ai-engine/ai-engine.php")

### wp_deactivate_plugin
- `plugin` (string, required)

### wp_create_plugin
Create a new plugin.
- `name` (string, required)
- `slug` (string)

### wp_copy_plugin
- `source` (string, required)
- `name` (string, required)

### wp_rename_plugin
- `old_name` (string, required)
- `new_name` (string, required)

### wp_delete_plugin
- `plugin` (string, required)

### wp_plugin_mkdir
- `plugin` (string, required): Plugin slug
- `path` (string, required)

### wp_plugin_list_dir
- `plugin` (string, required)
- `path` (string)

### wp_plugin_get_file
- `plugin` (string, required)
- `path` (string, required)

### wp_plugin_put_file
- `plugin` (string, required)
- `path` (string, required)
- `content` (string, required)

### wp_plugin_alter_file
- `plugin` (string, required)
- `path` (string, required)
- `search` (string, required)
- `replace` (string, required)

### wp_plugin_delete_path
- `plugin` (string, required)
- `path` (string, required)

## Database

### wp_db_query
Run a direct SQL query. **Use with extreme caution.**
- `query` (string, required): SQL query
- Returns results for SELECT queries, affected rows for UPDATE/INSERT/DELETE.

⚠️ **Safety**: Only use for read queries unless explicitly asked. Never DROP tables or modify core WP tables without confirmation.

### references/features.md

# WordPress MCP — Feature Tools Reference

## WordPress Core (default: enabled)

64 tools for content management, media, taxonomies, users, and settings.

### Content
- `wp_get_posts(post_type, post_status, per_page, page, search, category, tag)` — List posts (no full content)
- `wp_get_post(post_id)` — Get full post with content
- `wp_get_post_snapshot(post_id)` — Complete post data in one call (post + meta + terms)
- `wp_create_post(post_title, post_content, post_status, post_type, ...)` — Create post (Markdown accepted)
- `wp_update_post(post_id, ...)` — Update any post field
- `wp_alter_post(post_id, search, replace)` — Search-replace in post content
- `wp_delete_post(post_id)`

### Media
- `wp_upload_media(url, title, alt_text)` — Upload from URL
- `wp_get_media(per_page, page, search)` — List media items
- `wp_get_media_item(media_id)` — Get media details
- `wp_update_media_item(media_id, title, alt_text, caption)`
- `wp_delete_media_item(media_id)`

### Taxonomies
- `wp_get_terms(taxonomy, per_page, search)` — List terms
- `wp_get_term(term_id, taxonomy)` — Get term details
- `wp_create_term(taxonomy, name, slug, parent, description)`
- `wp_add_post_terms(post_id, taxonomy, terms)` — Assign terms to post
- `wp_remove_post_terms(post_id, taxonomy, terms)`

### Comments
- `wp_get_comments(post_id, status, per_page)`
- `wp_create_comment(post_id, content, author, ...)`
- `wp_update_comment(comment_id, content, status)`
- `wp_delete_comment(comment_id)`

### Users
- `wp_get_users(role, per_page, search)`
- `wp_get_user(user_id)`
- `wp_get_current_user`

### Settings & Options
- `wp_get_options(keys)` — Read WP options
- `wp_update_option(key, value)`

## Plugins (opt-in)

- `wp_plugin_list` — List installed plugins
- `wp_plugin_activate(plugin)`
- `wp_plugin_deactivate(plugin)`
- `wp_plugin_get_file(plugin, file)` — Read plugin source file
- `wp_plugin_put_file(plugin, file, content)` — Write plugin file
- `wp_plugin_install(slug)` — Install from wordpress.org

## Themes (opt-in)

- `wp_theme_list` — List installed themes
- `wp_theme_activate(theme)`
- `wp_theme_get_file(theme, file)` — Read theme file
- `wp_theme_put_file(theme, file, content)` — Write theme file
- `wp_theme_install(slug)`

## Database (opt-in)

- `wp_db_query(query)` — Execute SQL (SELECT, INSERT, UPDATE, DELETE)

## SEO Engine (opt-in, requires SEO Engine plugin)

32 tools for SEO analysis and analytics.

### Analysis
- `mwseo_get_seo_score(post_id)` — SEO score for a post
- `mwseo_do_seo_scan(post_id)` — Run full SEO scan
- `mwseo_get_issues(post_id)` — Get SEO issues
- `mwseo_get_seo_statistics` — Site-wide SEO overview
- `mwseo_get_posts_needing_seo(per_page)` — Posts with problems
- `mwseo_get_posts_missing_seo(per_page)` — Posts without custom SEO
- `mwseo_set_seo_title(post_id, title)`
- `mwseo_set_seo_excerpt(post_id, excerpt)`

### Analytics
- `mwseo_get_analytics_data(start_date, end_date, metrics)` — Site traffic
- `mwseo_get_post_analytics(post_id, start_date, end_date)` — Per-post traffic
- `mwseo_get_analytics_top_countries(start_date, end_date)`
- `mwseo_get_analytics_top_pages(start_date, end_date)`

### AI Bot Traffic
- `mwseo_query_bot_traffic(start_date, end_date)` — AI crawler stats
- `mwseo_bot_profile(bot_name)` — Details about specific bot

## WooCommerce (opt-in, requires WooCommerce)

25 tools for store management.

- `wc_list_products(per_page, status, category, search)`
- `wc_get_product(product_id)`
- `wc_create_product(name, type, regular_price, description, ...)`
- `wc_update_product(product_id, ...)`
- `wc_list_orders(per_page, status, customer)`
- `wc_get_order(order_id)`
- `wc_update_order_status(order_id, status)`
- `wc_get_sales_report(period)` — Sales summary
- `wc_get_top_sellers(period)`
- `wc_get_low_stock_products(threshold)`

## Polylang (opt-in, requires Polylang)

11 tools for multilingual content.

- `pll_get_languages` — List configured languages
- `pll_translation_status` — Coverage overview
- `pll_get_posts_missing_translation(language, per_page)`
- `pll_create_translation(post_id, language, ...)` — Create linked translation
- `pll_get_post_language(post_id)`
- `pll_set_post_language(post_id, language)`

## Social Engine (opt-in, requires Social Engine)

8 tools for social media.

- `sclegn_list_accounts` — Connected social accounts
- `sclegn_post(account_id, content, media_url, scheduled_at)` — Schedule post
- `sclegn_publish_now(post_id)` — Publish immediately
- `sclegn_get_posts(account_id, status)`

## AI Features (always available with AI Engine)

- `mwai_vision(url, prompt)` — Analyze image via AI
- `mwai_image(prompt)` — Generate image, store in Media Library

## Dynamic REST (opt-in)

Raw access to WordPress REST API endpoints. More technical and limited compared to the optimized tools above.

- `wp_rest_get(endpoint, params)`
- `wp_rest_post(endpoint, body)`
- `wp_rest_put(endpoint, body)`
- `wp_rest_delete(endpoint)`

### references/seo-tools.md

# SEO Engine Tools Reference

Requires **SEO Engine** plugin (free: https://wordpress.org/plugins/seo-engine/).

## SEO Metadata

### mwseo_get_seo_title
- `post_id` (int, required)

### mwseo_set_seo_title
- `post_id` (int, required)
- `title` (string, required): Custom SEO title (overrides post title in search results)

### mwseo_get_seo_excerpt
- `post_id` (int, required)

### mwseo_set_seo_excerpt
- `post_id` (int, required)
- `excerpt` (string, required): Meta description for search results

### mwseo_get_ai_keywords
- `post_id` (int, required): Get AI-extracted keywords

### mwseo_set_ai_keywords
- `post_id` (int, required)
- `keywords` (array, required): Keywords to guide SEO optimization

## SEO Analysis

### mwseo_get_seo_score
Get complete SEO analysis: score (0-100), status, detailed breakdown.
- `post_id` (int, required)

### mwseo_do_seo_scan
Run fresh comprehensive SEO analysis.
- `post_id` (int, required)

### mwseo_get_issues
Get detailed SEO issues for a post.
- `post_id` (int, required)

### mwseo_bulk_seo_scan
Scan multiple posts at once.
- `post_ids` (array, required): Array of post IDs

### mwseo_skip_post
Mark a post to skip SEO analysis.
- `post_id` (int, required)

## Site-Wide SEO

### mwseo_get_seo_statistics
Comprehensive site SEO stats: total posts, average score, score distribution.

### mwseo_get_scored_posts
All posts with SEO scores. Useful for auditing.

### mwseo_get_posts_by_score_range
- `min_score` (int, required)
- `max_score` (int, required)

### mwseo_get_posts_needing_seo
Posts where effective SEO has actual problems (missing titles, thin content, etc.)

### mwseo_get_posts_missing_seo
Posts without custom SEO titles/descriptions (may have auto-generated ones).

### mwseo_check_duplicate_titles
Find posts with identical SEO titles.

### mwseo_search_posts
- `query` (string, required): Search by title or content keywords

### mwseo_get_recent_posts
- `days` (int): Posts from last N days

## Analytics

Requires analytics connection (Google Analytics, Plausible, or Matomo) in SEO Engine settings.

### mwseo_get_analytics_data
- `start_date` (string, required): "YYYY-MM-DD"
- `end_date` (string, required): "YYYY-MM-DD"
- `metrics` (array): "visits", "unique_visitors", "pageviews", "bounce_rate", "avg_session_duration"

### mwseo_get_post_analytics
- `post_id` (int, required)
- `start_date` (string)
- `end_date` (string)

### mwseo_get_analytics_top_countries
- `start_date` (string)
- `end_date` (string)
- `limit` (int)

## Bot Traffic

### mwseo_query_bot_traffic
Flexible query for AI bot traffic with timeline analysis.
- `start_date` (string)
- `end_date` (string)
- `bot` (string): Filter by bot name
- `rollup` (string): "day", "week", "month"

### mwseo_rank_posts_for_bots
Rank posts by bot visit frequency.
- `bot` (string): Specific bot or all
- `limit` (int)

### mwseo_bot_profile
Deep-dive analysis for a specific AI bot.
- `bot` (string, required)

### mwseo_compare_bot_periods
Compare bot traffic between two time periods.
- `period1_start`, `period1_end`, `period2_start`, `period2_end` (strings, required)

### mwseo_bot_mix
Distribution of bot traffic across AI crawlers.

## Other

### mwseo_get_insights
Google PageSpeed Insights for a URL.
- `url` (string, required)

### mwseo_get_robots_txt / mwseo_set_robots_txt
Read/write robots.txt.

### mwseo_generate_sitemap_preview
Preview sitemap URLs without generating the file.

### mwseo_get_post_by_slug
Look up post by URL slug.
- `slug` (string, required)

### references/woocommerce-tools.md

# WooCommerce Tools Reference

Requires **WooCommerce** plugin. Available when AI Engine detects WooCommerce.

## Products

### wc_list_products
List products with filters.
- `status` (string): "publish", "draft", "any"
- `category` (string): Category slug
- `search` (string)
- `per_page` (int)
- `orderby` (string): "date", "title", "price"

### wc_get_product
- `id` (int, required)

### wc_create_product
- `name` (string, required)
- `type` (string): "simple", "variable", "grouped"
- `regular_price` (string)
- `sale_price` (string)
- `description` (string)
- `short_description` (string)
- `status` (string): "draft", "publish"
- `categories` (array): `[{"id": 1}]`
- `images` (array): `[{"src": "url"}]`
- `sku` (string)
- `manage_stock` (bool)
- `stock_quantity` (int)

### wc_update_product
- `id` (int, required)
- Plus any fields from create

### wc_delete_product
- `id` (int, required)
- `force` (bool)

### wc_alter_product
Search-and-replace in product description.
- `id` (int, required)
- `field` (string)
- `search` (string, required)
- `replace` (string, required)

## Orders

### wc_list_orders
- `status` (string): "processing", "completed", "on-hold", etc.
- `per_page` (int)
- `after` / `before` (string): ISO date filters

### wc_get_order
- `id` (int, required)

### wc_update_order_status
- `id` (int, required)
- `status` (string, required): "processing", "completed", "cancelled"

### wc_add_order_note
- `id` (int, required)
- `note` (string, required)
- `customer_note` (bool): Visible to customer?

### wc_create_refund
- `order_id` (int, required)
- `amount` (string)
- `reason` (string)

### wc_get_orders_by_customer
- `customer_id` (int, required)

## Stock

### wc_update_stock
- `product_id` (int, required)
- `stock_quantity` (int, required)

### wc_get_low_stock_products
- `threshold` (int): Stock level threshold

### wc_get_stock_report
Overview of stock status across products.

### wc_bulk_update_stock
- `updates` (array, required): `[{"product_id": 1, "stock_quantity": 10}]`

## Reports

### wc_get_sales_report
- `period` (string): "week", "month", "year"
- `date_min` / `date_max` (string)

### wc_get_top_sellers
- `period` (string)

### wc_get_revenue_stats
Revenue overview and trends.

## Customers

### wc_list_customers
- `per_page` (int)
- `search` (string)
- `role` (string)

### wc_get_customer
- `id` (int, required)

### wc_update_customer
- `id` (int, required)
- `fields` (object)

## Reviews

### wc_list_reviews
- `product_id` (int): Filter by product
- `status` (string): "approved", "hold"

### wc_approve_review
- `id` (int, required)

### wc_delete_review
- `id` (int, required)
- `force` (bool)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jordymeow",
  "slug": "wordpress-mcp",
  "displayName": "WordPress MCP",
  "latest": {
    "version": "3.3.4",
    "publishedAt": 1770771947654,
    "commit": "https://github.com/openclaw/skills/commit/43c5f73ed60c5708892ecb0389a7ee71b8740455"
  },
  "history": [
    {
      "version": "3.3.3",
      "publishedAt": 1770715146064,
      "commit": "https://github.com/openclaw/skills/commit/feacf4b5cc3872e6edcf03ed2486b68da5affe29"
    }
  ]
}
```

