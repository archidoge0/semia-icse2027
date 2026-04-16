---
name: clawpify
description: Query and manage Shopify stores via GraphQL Admin API. Use for products, orders, customers, inventory, discounts, and all Shopify data operations.
dependencies:
  - Tool: shopify_graphql (from MCP server or custom function)
---

# Shopify GraphQL Admin API

A comprehensive skill for interacting with Shopify's GraphQL Admin API. This skill enables Claude to query and manage all aspects of Shopify store data.

## When to Use This Skill

Use this skill when the user asks about:
- Products (list, search, create, update, delete)
- Orders (view, cancel, fulfill)
- Customers (list, create, update)
- Inventory (check levels, adjust quantities)
- Discounts (create codes, manage promotions)
- Any other Shopify store operations

## Critical Operations Requiring Permission

IMPORTANT: Before executing any of the following operations, you MUST ask for explicit user permission:

- Refunds: Create refunds (permanent financial transactions)
- Order Cancellations: Cancel orders (may trigger refunds)
- Gift Card Deactivation: Permanently disable gift cards
- Inventory Adjustments: Modify stock levels
- Product Deletions: Permanently remove products
- Discount Activations: Change pricing for customers

Always show what will be changed and wait for user confirmation.

## How to Use

1. Use the `shopify_graphql` tool to execute queries
2. Check for `errors` (GraphQL issues) and `userErrors` (validation issues)
3. Use pagination with `first`/`after` for large result sets
4. Format all IDs as: `gid://shopify/Resource/123`

## Available References

For detailed patterns and examples, refer to the reference documents:
- products.md - Products and variants management
- orders.md - Order operations
- customers.md - Customer management
- inventory.md - Inventory and locations
- discounts.md - Discount codes and promotions
- collections.md - Product collections
- fulfillments.md - Order fulfillment and shipping
- refunds.md - Process refunds
- draft-orders.md - Draft order creation
- gift-cards.md - Gift card management
- webhooks.md - Event subscriptions
- locations.md - Store locations
- marketing.md - Marketing activities
- markets.md - Multi-market setup
- menus.md - Navigation menus
- metafields.md - Custom data fields
- pages.md - Store pages
- blogs.md - Blog management
- files.md - File uploads
- shipping.md - Shipping configuration
- shop.md - Store information
- subscriptions.md - Subscription management
- translations.md - Content translations
- segments.md - Customer segments
- bulk-operations.md - Bulk data operations

## Quick Examples

### List Recent Orders
```graphql
query {
  orders(first: 10, sortKey: CREATED_AT, reverse: true) {
    nodes {
      id
      name
      totalPriceSet {
        shopMoney { amount currencyCode }
      }
      customer { displayName }
    }
  }
}
```

### Search Products
```graphql
query {
  products(first: 10, query: "title:*shirt* AND status:ACTIVE") {
    nodes {
      id
      title
      status
    }
  }
}
```

### Check Inventory
```graphql
query GetInventory($id: ID!) {
  inventoryItem(id: $id) {
    id
    inventoryLevels(first: 5) {
      nodes {
        quantities(names: ["available"]) {
          name
          quantity
        }
        location { name }
      }
    }
  }
}
```

## Error Handling

Always check responses:
- `errors` array = GraphQL syntax issues
- `userErrors` in mutations = validation problems

## Best Practices

1. Request only needed fields to optimize response size
2. Use pagination for lists that may grow
3. Check userErrors in all mutation responses
4. Ask permission before dangerous operations
5. Format results clearly for the user
6. Use bulk operations for large data exports/imports
7. Handle rate limits with exponential backoff

## [Additional Markdown]

### references/blogs.md

# Shopify Blogs & Articles

Manage blogs and blog articles via the GraphQL Admin API.

## Overview

Blogs are containers for articles (blog posts). Each shop can have multiple blogs, and each blog contains multiple articles.

## List Blogs

```graphql
query ListBlogs($first: Int!) {
  blogs(first: $first) {
    nodes {
      id
      title
      handle
      articlesCount {
        count
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Blog

```graphql
query GetBlog($id: ID!) {
  blog(id: $id) {
    id
    title
    handle
    articlesCount {
      count
    }
    articles(first: 10) {
      nodes {
        id
        title
        publishedAt
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Blog/123" }`

## Create Blog

```graphql
mutation CreateBlog($blog: BlogCreateInput!) {
  blogCreate(blog: $blog) {
    blog {
      id
      title
      handle
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "blog": {
    "title": "Company News",
    "handle": "news"
  }
}
```

## Update Blog

```graphql
mutation UpdateBlog($id: ID!, $blog: BlogUpdateInput!) {
  blogUpdate(id: $id, blog: $blog) {
    blog {
      id
      title
      handle
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Blog/123",
  "blog": {
    "title": "Latest News"
  }
}
```

## Delete Blog

```graphql
mutation DeleteBlog($id: ID!) {
  blogDelete(id: $id) {
    deletedBlogId
    userErrors {
      field
      message
    }
  }
}
```

## List Articles

```graphql
query ListArticles($first: Int!, $after: String, $query: String) {
  articles(first: $first, after: $after, query: $query, sortKey: PUBLISHED_AT, reverse: true) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      title
      handle
      publishedAt
      author {
        name
      }
      blog {
        title
      }
      tags
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Article

```graphql
query GetArticle($id: ID!) {
  article(id: $id) {
    id
    title
    handle
    body
    summary
    publishedAt
    author {
      name
      email
    }
    blog {
      id
      title
    }
    image {
      url
      altText
    }
    tags
    templateSuffix
  }
}
```
Variables: `{ "id": "gid://shopify/Article/123" }`

## Create Article

```graphql
mutation CreateArticle($article: ArticleCreateInput!, $blog: ArticleBlogInput) {
  articleCreate(article: $article, blog: $blog) {
    article {
      id
      title
      handle
      publishedAt
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "article": {
    "title": "Summer Collection Launch",
    "handle": "summer-collection-launch",
    "body": "<p>We're excited to announce our new summer collection...</p>",
    "summary": "Introducing our latest summer styles",
    "author": {
      "name": "Marketing Team"
    },
    "tags": ["summer", "new-arrivals", "collection"],
    "isPublished": true,
    "publishedAt": "2025-06-01T09:00:00Z"
  },
  "blog": {
    "id": "gid://shopify/Blog/123"
  }
}
```

## Create Article with Image

```graphql
mutation CreateArticleWithImage($article: ArticleCreateInput!, $blog: ArticleBlogInput) {
  articleCreate(article: $article, blog: $blog) {
    article {
      id
      title
      image {
        url
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "article": {
    "title": "Product Spotlight",
    "body": "<p>Check out our featured product...</p>",
    "isPublished": true,
    "image": {
      "url": "https://example.com/images/featured.jpg",
      "altText": "Featured product image"
    }
  },
  "blog": {
    "id": "gid://shopify/Blog/123"
  }
}
```

## Update Article

```graphql
mutation UpdateArticle($id: ID!, $article: ArticleUpdateInput!) {
  articleUpdate(id: $id, article: $article) {
    article {
      id
      title
      body
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Article/123",
  "article": {
    "body": "<p>Updated article content...</p>",
    "tags": ["summer", "sale", "featured"]
  }
}
```

## Move Article to Different Blog

```graphql
mutation MoveArticle($id: ID!, $article: ArticleUpdateInput!, $blog: ArticleBlogInput) {
  articleUpdate(id: $id, article: $article, blog: $blog) {
    article {
      id
      blog {
        id
        title
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Article/123",
  "article": {},
  "blog": {
    "id": "gid://shopify/Blog/456"
  }
}
```

## Delete Article

```graphql
mutation DeleteArticle($id: ID!) {
  articleDelete(id: $id) {
    deletedArticleId
    userErrors {
      field
      message
    }
  }
}
```

## Get Article Tags

```graphql
query GetArticleTags($limit: Int!) {
  articleTags(limit: $limit, sort: POPULAR) {
    ... on String {
      __typename
    }
  }
}
```

## Get Article Authors

```graphql
query GetArticleAuthors($first: Int!) {
  articleAuthors(first: $first) {
    nodes {
      name
    }
  }
}
```

## Search Articles by Tag

```graphql
query SearchArticlesByTag($tag: String!) {
  articles(first: 10, query: $tag) {
    nodes {
      id
      title
      tags
    }
  }
}
```
Variables: `{ "tag": "tag:summer" }`

## Article Search Filters

| Filter | Example | Description |
|--------|---------|-------------|
| `title` | `title:summer` | Filter by title |
| `author` | `author:John` | Filter by author |
| `tag` | `tag:featured` | Filter by tag |
| `blog_title` | `blog_title:News` | Filter by blog |
| `created_at` | `created_at:>2024-01-01` | Filter by creation date |
| `published_at` | `published_at:>2024-01-01` | Filter by publish date |

## API Scopes Required

- `read_content` - Read blogs and articles
- `write_content` - Create, update, delete blogs and articles

## Notes

- Articles require a blog to belong to
- Tags are strings and case-insensitive
- Use `publishedAt` to schedule future publication
- Set `isPublished: false` to save as draft
- HTML in body is sanitized by Shopify
- Images should be uploaded first or provided via URL

### references/bulk-operations.md

# Shopify Bulk Operations

Run large queries and mutations asynchronously via the GraphQL Admin API.

## Overview

Bulk operations handle large data sets efficiently by processing requests asynchronously and returning results in JSONL files.

## Run Bulk Query

```graphql
mutation RunBulkQuery($query: String!) {
  bulkOperationRunQuery(query: $query) {
    bulkOperation {
      id
      status
      url
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "query": "{ products { edges { node { id title variants { edges { node { id title sku } } } } } } }"
}
```

## Example Bulk Queries

### Export All Products

```graphql
mutation ExportProducts {
  bulkOperationRunQuery(query: """
    {
      products {
        edges {
          node {
            id
            title
            handle
            status
            vendor
            productType
            tags
            variants {
              edges {
                node {
                  id
                  title
                  sku
                  price
                  inventoryQuantity
                }
              }
            }
          }
        }
      }
    }
  """) {
    bulkOperation {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

### Export All Orders

```graphql
mutation ExportOrders {
  bulkOperationRunQuery(query: """
    {
      orders {
        edges {
          node {
            id
            name
            createdAt
            totalPriceSet {
              shopMoney {
                amount
                currencyCode
              }
            }
            customer {
              id
              displayName
            }
            lineItems {
              edges {
                node {
                  title
                  quantity
                  variant {
                    sku
                  }
                }
              }
            }
          }
        }
      }
    }
  """) {
    bulkOperation {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

### Export Customers

```graphql
mutation ExportCustomers {
  bulkOperationRunQuery(query: """
    {
      customers {
        edges {
          node {
            id
            displayName
            defaultEmailAddress {
              emailAddress
            }
            numberOfOrders
            amountSpent {
              amount
              currencyCode
            }
          }
        }
      }
    }
  """) {
    bulkOperation {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Check Bulk Operation Status

```graphql
query GetBulkOperation($id: ID!) {
  node(id: $id) {
    ... on BulkOperation {
      id
      status
      errorCode
      objectCount
      fileSize
      url
      partialDataUrl
      createdAt
      completedAt
    }
  }
}
```
Variables: `{ "id": "gid://shopify/BulkOperation/123" }`

## Get Current Bulk Operation

```graphql
query GetCurrentBulkOperation {
  currentBulkOperation {
    id
    status
    errorCode
    createdAt
    completedAt
    objectCount
    fileSize
    url
    query
  }
}
```

## List Bulk Operations

```graphql
query ListBulkOperations($first: Int!) {
  bulkOperations(first: $first, sortKey: CREATED_AT, reverse: true) {
    nodes {
      id
      status
      type
      createdAt
      completedAt
      objectCount
      fileSize
    }
  }
}
```
Variables: `{ "first": 10 }`

## Cancel Bulk Operation

```graphql
mutation CancelBulkOperation($id: ID!) {
  bulkOperationCancel(id: $id) {
    bulkOperation {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Run Bulk Mutation

First, upload JSONL data using staged uploads, then run the mutation.

### Step 1: Create Staged Upload

```graphql
mutation CreateStagedUpload {
  stagedUploadsCreate(input: {
    resource: BULK_MUTATION_VARIABLES
    filename: "bulk_input.jsonl"
    mimeType: "text/jsonl"
    httpMethod: POST
  }) {
    stagedTargets {
      url
      resourceUrl
      parameters {
        name
        value
      }
    }
    userErrors {
      field
      message
    }
  }
}
```

### Step 2: Run Bulk Mutation

```graphql
mutation RunBulkMutation($mutation: String!, $stagedUploadPath: String!) {
  bulkOperationRunMutation(mutation: $mutation, stagedUploadPath: $stagedUploadPath) {
    bulkOperation {
      id
      status
      url
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "mutation": "mutation UpdateProduct($input: ProductInput!) { productUpdate(input: $input) { product { id } userErrors { field message } } }",
  "stagedUploadPath": "tmp/bulk_input.jsonl"
}
```

### Example JSONL Input for Bulk Mutation

Each line is a separate mutation input:

```jsonl
{"input": {"id": "gid://shopify/Product/1", "title": "Updated Title 1"}}
{"input": {"id": "gid://shopify/Product/2", "title": "Updated Title 2"}}
{"input": {"id": "gid://shopify/Product/3", "title": "Updated Title 3"}}
```

## Bulk Operation Status

| Status | Description |
|--------|-------------|
| `CREATED` | Operation created, not started |
| `RUNNING` | Currently processing |
| `COMPLETED` | Finished successfully |
| `CANCELING` | Being cancelled |
| `CANCELED` | Cancelled |
| `FAILED` | Failed with error |
| `EXPIRED` | Results expired (7 days) |

## Error Codes

| Code | Description |
|------|-------------|
| `ACCESS_DENIED` | Insufficient permissions |
| `INTERNAL_SERVER_ERROR` | Server error |
| `TIMEOUT` | Operation timed out |

## JSONL Output Format

Results are in JSONL (JSON Lines) format:

```jsonl
{"id":"gid://shopify/Product/1","title":"Product 1","__parentId":null}
{"id":"gid://shopify/ProductVariant/1","title":"Default","__parentId":"gid://shopify/Product/1"}
{"id":"gid://shopify/Product/2","title":"Product 2","__parentId":null}
```

The `__parentId` field links nested objects to their parent.

## Polling Strategy

```javascript
// Pseudo-code for polling
async function pollBulkOperation(operationId) {
  let status = 'RUNNING';
  let delay = 1000; // Start with 1 second
  
  while (status === 'RUNNING' || status === 'CREATED') {
    await sleep(delay);
    const result = await queryBulkOperation(operationId);
    status = result.status;
    
    if (status === 'COMPLETED') {
      return result.url; // Download URL for results
    }
    
    // Exponential backoff, max 30 seconds
    delay = Math.min(delay * 2, 30000);
  }
  
  throw new Error(`Bulk operation failed: ${status}`);
}
```

## Limits

| Limit | Value |
|-------|-------|
| Concurrent query operations | 1 per shop |
| Concurrent mutation operations | 1 per shop |
| Result availability | 7 days |
| Max connections per query | 5 |
| Max nesting depth | 2 levels |

## API Scopes Required

- Depends on the resources being queried/mutated
- `read_products` for product queries
- `write_products` for product mutations
- etc.

## Notes

- One bulk query and one bulk mutation can run simultaneously
- Results are available for 7 days after completion
- Use `__parentId` to reconstruct nested relationships
- Bulk operations bypass rate limits but have their own constraints
- Download and process results before they expire
- Mutations require staged upload with JSONL input

### references/collections.md

# Shopify Collections & Discounts

## Collections

### List Collections

```graphql
query ListCollections($first: Int!) {
  collections(first: $first) {
    nodes {
      id
      title
      handle
      productsCount {
        count
        precision
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

Note: `productsCount.precision` indicates if count is `EXACT` or `AT_LEAST` (estimated).

### Get Collection Products

```graphql
query GetCollectionProducts($id: ID!, $first: Int!) {
  collection(id: $id) {
    id
    title
    products(first: $first) {
      nodes {
        id
        title
        status
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Collection/123", "first": 20 }`

---

## Discounts

### List Discount Codes

```graphql
query ListDiscounts($first: Int!) {
  codeDiscountNodes(first: $first) {
    nodes {
      id
      codeDiscount {
        ... on DiscountCodeBasic {
          title
          status
          codes(first: 5) {
            nodes {
              code
            }
          }
        }
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

### references/customers.md

# Shopify Customers

## List Customers

```graphql
query ListCustomers($first: Int!, $after: String, $query: String) {
  customers(first: $first, after: $after, query: $query) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      displayName
      defaultEmailAddress {
        emailAddress
      }
      defaultPhoneNumber {
        phoneNumber
      }
      createdAt
      numberOfOrders
      amountSpent {
        amount
        currencyCode
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

Customer query syntax:
- `email:*@gmail.com` - by email pattern
- `number_of_orders:>5` - by order count
- `amount_spent:>100` - by total spent

## Get Customer by ID

```graphql
query GetCustomer($id: ID!) {
  customer(id: $id) {
    id
    displayName
    firstName
    lastName
    defaultEmailAddress {
      emailAddress
    }
    defaultPhoneNumber {
      phoneNumber
    }
    createdAt
    numberOfOrders
    amountSpent {
      amount
      currencyCode
    }
    tags
    addresses {
      address1
      address2
      city
      province
      country
      zip
    }
    orders(first: 10) {
      nodes {
        id
        name
        totalPriceSet {
          shopMoney {
            amount
            currencyCode
          }
        }
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Customer/123" }`

## Create Customer

```graphql
mutation CreateCustomer($input: CustomerInput!) {
  customerCreate(input: $input) {
    customer {
      id
      displayName
      defaultEmailAddress {
        emailAddress
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "firstName": "John",
    "lastName": "Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "tags": ["vip"]
  }
}
```

## Update Customer

```graphql
mutation UpdateCustomer($input: CustomerInput!) {
  customerUpdate(input: $input) {
    customer {
      id
      tags
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "id": "gid://shopify/Customer/123",
    "tags": ["vip", "wholesale"]
  }
}
```

### references/discounts.md

# Shopify Discounts

Manage discount codes, automatic discounts, Buy X Get Y promotions, and free shipping offers via the GraphQL Admin API.

## Discount Types

| Type | Description | Code Required |
|------|-------------|---------------|
| **Basic** | Percentage or fixed amount off | Optional (code or automatic) |
| **BXGY** | Buy X Get Y promotions | Optional (code or automatic) |
| **Free Shipping** | Waive shipping costs | Optional (code or automatic) |
| **App** | Custom logic via Shopify Functions | Optional (code or automatic) |

## List Discounts

```graphql
query ListDiscounts($first: Int!, $after: String, $query: String) {
  discountNodes(first: $first, after: $after, query: $query) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      discount {
        ... on DiscountCodeBasic {
          title
          status
          startsAt
          endsAt
        }
        ... on DiscountAutomaticBasic {
          title
          status
          startsAt
          endsAt
        }
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Discount by ID

```graphql
query GetDiscount($id: ID!) {
  discountNode(id: $id) {
    id
    discount {
      ... on DiscountCodeBasic {
        title
        status
        startsAt
        endsAt
        usageLimit
        appliesOncePerCustomer
        combinesWith {
          orderDiscounts
          productDiscounts
          shippingDiscounts
        }
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/DiscountCodeNode/123" }`

## Create Code Discount (Percentage Off)

```graphql
mutation CreateBasicCodeDiscount($basicCodeDiscount: DiscountCodeBasicInput!) {
  discountCodeBasicCreate(basicCodeDiscount: $basicCodeDiscount) {
    codeDiscountNode {
      id
      codeDiscount {
        ... on DiscountCodeBasic {
          title
          codes(first: 1) {
            nodes {
              code
            }
          }
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "basicCodeDiscount": {
    "title": "20% Off Summer Sale",
    "code": "SUMMER20",
    "startsAt": "2025-06-01T00:00:00Z",
    "endsAt": "2025-08-31T23:59:59Z",
    "usageLimit": 1000,
    "appliesOncePerCustomer": true,
    "customerGets": {
      "value": {
        "percentage": 0.20
      },
      "items": {
        "all": true
      }
    },
    "context": {
      "allBuyers": true
    },
    "combinesWith": {
      "shippingDiscounts": true
    }
  }
}
```

## Create Automatic Discount (Fixed Amount)

```graphql
mutation CreateAutomaticDiscount($automaticBasicDiscount: DiscountAutomaticBasicInput!) {
  discountAutomaticBasicCreate(automaticBasicDiscount: $automaticBasicDiscount) {
    automaticDiscountNode {
      id
      automaticDiscount {
        ... on DiscountAutomaticBasic {
          title
          status
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "automaticBasicDiscount": {
    "title": "$10 Off Orders Over $50",
    "startsAt": "2025-01-01T00:00:00Z",
    "minimumRequirement": {
      "subtotal": {
        "greaterThanOrEqualToSubtotal": "50.00"
      }
    },
    "customerGets": {
      "value": {
        "discountAmount": {
          "amount": "10.00",
          "appliesOnEachItem": false
        }
      },
      "items": {
        "all": true
      }
    },
    "context": {
      "allBuyers": true
    }
  }
}
```

## Create Buy X Get Y Discount

```graphql
mutation CreateBxgyDiscount($automaticBxgyDiscount: DiscountAutomaticBxgyInput!) {
  discountAutomaticBxgyCreate(automaticBxgyDiscount: $automaticBxgyDiscount) {
    automaticDiscountNode {
      id
      automaticDiscount {
        ... on DiscountAutomaticBxgy {
          title
          startsAt
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "automaticBxgyDiscount": {
    "title": "Buy 2 Get 1 Free",
    "startsAt": "2025-01-01T00:00:00Z",
    "customerBuys": {
      "items": {
        "collections": {
          "add": ["gid://shopify/Collection/123"]
        }
      },
      "value": {
        "quantity": "2"
      }
    },
    "customerGets": {
      "items": {
        "collections": {
          "add": ["gid://shopify/Collection/123"]
        }
      },
      "value": {
        "discountOnQuantity": {
          "quantity": "1",
          "effect": {
            "percentage": 1.0
          }
        }
      }
    },
    "usesPerOrderLimit": "1",
    "context": {
      "allBuyers": true
    }
  }
}
```

## Create Free Shipping Discount

```graphql
mutation CreateFreeShippingDiscount($freeShippingCodeDiscount: DiscountCodeFreeShippingInput!) {
  discountCodeFreeShippingCreate(freeShippingCodeDiscount: $freeShippingCodeDiscount) {
    codeDiscountNode {
      id
      codeDiscount {
        ... on DiscountCodeFreeShipping {
          title
          codes(first: 1) {
            nodes {
              code
            }
          }
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "freeShippingCodeDiscount": {
    "title": "Free Shipping Over $75",
    "code": "FREESHIP75",
    "startsAt": "2025-01-01T00:00:00Z",
    "minimumRequirement": {
      "subtotal": {
        "greaterThanOrEqualToSubtotal": "75.00"
      }
    },
    "context": {
      "allBuyers": true
    }
  }
}
```

## Update Discount

```graphql
mutation UpdateCodeDiscount($id: ID!, $basicCodeDiscount: DiscountCodeBasicInput!) {
  discountCodeBasicUpdate(id: $id, basicCodeDiscount: $basicCodeDiscount) {
    codeDiscountNode {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/DiscountCodeNode/123",
  "basicCodeDiscount": {
    "endsAt": "2025-12-31T23:59:59Z"
  }
}
```

## Activate/Deactivate Discount

> REQUIRES PERMISSION: Activating or deactivating a discount changes its status immediately and affects pricing for all customers. Always ask the user for explicit confirmation before executing this operation.

```graphql
mutation ActivateCodeDiscount($id: ID!) {
  discountCodeActivate(id: $id) {
    codeDiscountNode {
      id
      codeDiscount {
        ... on DiscountCodeBasic {
          status
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```

```graphql
mutation DeactivateCodeDiscount($id: ID!) {
  discountCodeDeactivate(id: $id) {
    codeDiscountNode {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```

## Delete Discount

> REQUIRES PERMISSION: Deleting a discount is permanent and cannot be undone. Customers will no longer be able to use this discount code. Always ask the user for explicit confirmation before executing this operation.

```graphql
mutation DeleteCodeDiscount($id: ID!) {
  discountCodeDelete(id: $id) {
    deletedCodeDiscountId
    userErrors {
      field
      message
    }
  }
}
```

## Bulk Delete Discounts

> REQUIRES PERMISSION: Bulk deletion permanently removes multiple discounts at once and cannot be undone. Always ask the user for explicit confirmation and show the list of discounts to be deleted before executing this operation.

```graphql
mutation BulkDeleteDiscounts($ids: [ID!]) {
  discountCodeBulkDelete(ids: $ids) {
    job {
      id
      done
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables: `{ "ids": ["gid://shopify/DiscountCodeNode/123", "gid://shopify/DiscountCodeNode/456"] }`

## Target Customer Segments

To target specific customer segments with discounts, use the `context` field:

```json
{
  "context": {
    "customerSegments": {
      "add": ["gid://shopify/Segment/123"]
    }
  }
}
```

## API Scopes Required

- `read_discounts` - Read discount information
- `write_discounts` - Create, update, delete discounts

## Status Values

| Status | Description |
|--------|-------------|
| `ACTIVE` | Discount is currently active |
| `EXPIRED` | Discount has passed its end date |
| `SCHEDULED` | Discount has a future start date |

## Discount Combinations

Control which discount types can combine using `combinesWith`:

```json
{
  "combinesWith": {
    "orderDiscounts": true,
    "productDiscounts": false,
    "shippingDiscounts": true
  }
}
```

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `discountCodeActivate` | Makes discount active and available to customers immediately | Yes (can deactivate) |
| `discountCodeDeactivate` | Makes discount inactive and unavailable to customers immediately | Yes (can reactivate) |
| `discountAutomaticActivate` | Makes automatic discount active immediately | Yes (can deactivate) |
| `discountAutomaticDeactivate` | Makes automatic discount inactive immediately | Yes (can reactivate) |
| `discountCodeDelete` | Permanently deletes discount code | No |
| `discountCodeBulkDelete` | Permanently deletes multiple discount codes at once | No |
| `discountAutomaticDelete` | Permanently deletes automatic discount | No |

Permission Protocol: Before executing any of these operations, describe what will be changed (discount ID, title, current status) and wait for explicit user confirmation.

### references/draft-orders.md

# Shopify Draft Orders

Create and manage draft orders for phone, in-person, or B2B sales via the GraphQL Admin API.

## Overview

Draft orders are orders created by merchants on behalf of customers. They can be sent as invoices or completed directly. Once paid, they convert to regular orders.

## List Draft Orders

```graphql
query ListDraftOrders($first: Int!, $after: String, $query: String) {
  draftOrders(first: $first, after: $after, query: $query, sortKey: UPDATED_AT, reverse: true) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      name
      status
      totalPrice
      currencyCode
      createdAt
      customer {
        displayName
        defaultEmailAddress {
          emailAddress
        }
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Draft Order

```graphql
query GetDraftOrder($id: ID!) {
  draftOrder(id: $id) {
    id
    name
    status
    createdAt
    invoiceUrl
    totalPrice
    subtotalPrice
    totalTax
    currencyCode
    customer {
      id
      displayName
      defaultEmailAddress {
        emailAddress
      }
    }
    shippingAddress {
      address1
      city
      provinceCode
      countryCode
      zip
    }
    billingAddress {
      address1
      city
      provinceCode
      countryCode
      zip
    }
    lineItems(first: 20) {
      nodes {
        id
        title
        quantity
        originalUnitPrice
        product {
          id
        }
        variant {
          id
        }
      }
    }
    appliedDiscount {
      title
      value
      valueType
    }
    shippingLine {
      title
      price
    }
  }
}
```
Variables: `{ "id": "gid://shopify/DraftOrder/123" }`

## Create Draft Order

```graphql
mutation CreateDraftOrder($input: DraftOrderInput!) {
  draftOrderCreate(input: $input) {
    draftOrder {
      id
      name
      invoiceUrl
      status
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "customerId": "gid://shopify/Customer/123",
    "lineItems": [
      {
        "variantId": "gid://shopify/ProductVariant/456",
        "quantity": 2
      },
      {
        "variantId": "gid://shopify/ProductVariant/789",
        "quantity": 1
      }
    ],
    "shippingAddress": {
      "firstName": "John",
      "lastName": "Doe",
      "address1": "123 Main St",
      "city": "New York",
      "provinceCode": "NY",
      "countryCode": "US",
      "zip": "10001"
    },
    "note": "Customer requested gift wrapping"
  }
}
```

## Create Draft Order with Custom Item

```graphql
mutation CreateDraftOrderCustomItem($input: DraftOrderInput!) {
  draftOrderCreate(input: $input) {
    draftOrder {
      id
      lineItems(first: 5) {
        nodes {
          title
          originalUnitPrice
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "lineItems": [
      {
        "title": "Custom Engraving Service",
        "quantity": 1,
        "originalUnitPriceSet": {
          "shopMoney": {
            "amount": "25.00",
            "currencyCode": "USD"
          }
        },
        "taxable": true
      }
    ]
  }
}
```

## Create Draft Order with Discount

```graphql
mutation CreateDraftOrderWithDiscount($input: DraftOrderInput!) {
  draftOrderCreate(input: $input) {
    draftOrder {
      id
      appliedDiscount {
        title
        value
      }
      totalPrice
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "lineItems": [
      {
        "variantId": "gid://shopify/ProductVariant/456",
        "quantity": 1
      }
    ],
    "appliedDiscount": {
      "title": "VIP Discount",
      "value": 15,
      "valueType": "PERCENTAGE"
    }
  }
}
```

## Update Draft Order

```graphql
mutation UpdateDraftOrder($id: ID!, $input: DraftOrderInput!) {
  draftOrderUpdate(id: $id, input: $input) {
    draftOrder {
      id
      lineItems(first: 10) {
        nodes {
          title
          quantity
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/DraftOrder/123",
  "input": {
    "lineItems": [
      {
        "variantId": "gid://shopify/ProductVariant/456",
        "quantity": 3
      }
    ]
  }
}
```

## Calculate Draft Order

Preview pricing without creating:

```graphql
mutation CalculateDraftOrder($input: DraftOrderInput!) {
  draftOrderCalculate(input: $input) {
    calculatedDraftOrder {
      subtotalPrice
      totalPrice
      totalTax
      lineItems {
        title
        quantity
        discountedTotal
      }
    }
    userErrors {
      field
      message
    }
  }
}
```

## Send Invoice

```graphql
mutation SendDraftOrderInvoice($id: ID!, $email: EmailInput) {
  draftOrderInvoiceSend(id: $id, email: $email) {
    draftOrder {
      id
      invoiceSentAt
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/DraftOrder/123",
  "email": {
    "to": "customer@example.com",
    "subject": "Your Order Invoice",
    "customMessage": "Thank you for your order! Please complete your payment."
  }
}
```

## Complete Draft Order

> REQUIRES PERMISSION: Completing a draft order converts it to a real order, commits the transaction, and may deduct inventory. This action cannot be reversed. Always ask the user for explicit confirmation, show the draft order details and total, and wait for approval before executing this operation.

Convert to a real order:

```graphql
mutation CompleteDraftOrder($id: ID!) {
  draftOrderComplete(id: $id) {
    draftOrder {
      id
      status
      order {
        id
        name
      }
    }
    userErrors {
      field
      message
    }
  }
}
```

## Complete with Payment Pending

```graphql
mutation CompleteDraftOrderPending($id: ID!) {
  draftOrderComplete(id: $id, paymentPending: true) {
    draftOrder {
      order {
        id
        displayFinancialStatus
      }
    }
    userErrors {
      field
      message
    }
  }
}
```

## Delete Draft Order

> REQUIRES PERMISSION: Deleting a draft order is PERMANENT and cannot be undone. All draft order data will be lost. Always ask the user for explicit confirmation, show the draft order details, and wait for approval before executing this operation.

```graphql
mutation DeleteDraftOrder($input: DraftOrderDeleteInput!) {
  draftOrderDelete(input: $input) {
    deletedId
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "id": "gid://shopify/DraftOrder/123"
  }
}
```

## Duplicate Draft Order

```graphql
mutation DuplicateDraftOrder($id: ID!) {
  draftOrderDuplicate(id: $id) {
    draftOrder {
      id
      name
    }
    userErrors {
      field
      message
    }
  }
}
```

## Bulk Delete Draft Orders

> REQUIRES PERMISSION: Bulk deleting draft orders is PERMANENT and removes multiple draft orders at once. This cannot be undone. Always ask the user for explicit confirmation, list the draft orders to be deleted, and wait for approval before executing this operation.

```graphql
mutation BulkDeleteDraftOrders($ids: [ID!]) {
  draftOrderBulkDelete(ids: $ids) {
    job {
      id
      done
    }
    userErrors {
      field
      message
    }
  }
}
```

## Add Tags to Draft Orders

```graphql
mutation AddTagsToDraftOrders($ids: [ID!], $tags: [String!]!) {
  draftOrderBulkAddTags(ids: $ids, tags: $tags) {
    job {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "ids": ["gid://shopify/DraftOrder/123", "gid://shopify/DraftOrder/456"],
  "tags": ["wholesale", "priority"]
}
```

## Draft Order Status

| Status | Description |
|--------|-------------|
| `OPEN` | Not yet completed |
| `INVOICE_SENT` | Invoice emailed to customer |
| `COMPLETED` | Converted to order |

## Discount Value Types

| Type | Description |
|------|-------------|
| `FIXED_AMOUNT` | Fixed dollar/currency amount |
| `PERCENTAGE` | Percentage off |

## Reserve Inventory

```json
{
  "input": {
    "lineItems": [...],
    "reserveInventoryUntil": "2025-01-20T00:00:00Z"
  }
}
```

## API Scopes Required

- `read_draft_orders` - Read draft orders
- `write_draft_orders` - Create, update, delete draft orders

## Notes

- Draft orders don't deduct inventory until completed
- Use `reserveInventoryUntil` to hold inventory temporarily
- Invoice URLs are secure checkout links
- Custom line items don't require product variants
- Completing a draft order creates a real order

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `draftOrderComplete` | Converts draft to real order, commits transaction, may deduct inventory | No - Creates permanent order |
| `draftOrderDelete` | Permanently deletes draft order | No - IRREVERSIBLE |
| `draftOrderBulkDelete` | Permanently deletes multiple draft orders at once | No - IRREVERSIBLE |

Permission Protocol: 
- For completion: Show draft order ID, customer, line items, and total amount
- For deletions: Show draft order details, emphasize permanence, wait for explicit "yes", "confirm", or "proceed"

### references/files.md

# Shopify Files

Manage file uploads, images, videos, and media library via the GraphQL Admin API.

## Overview

Files represent digital assets including images, videos, 3D models, and documents uploaded to the store.

## List Files

```graphql
query ListFiles($first: Int!, $after: String, $query: String) {
  files(first: $first, after: $after, query: $query, sortKey: CREATED_AT, reverse: true) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      alt
      createdAt
      fileStatus
      ... on MediaImage {
        image {
          url
          width
          height
        }
        mimeType
      }
      ... on Video {
        sources {
          url
          mimeType
        }
      }
      ... on GenericFile {
        url
        mimeType
      }
    }
  }
}
```
Variables: `{ "first": 20 }`

## Upload Files (Two-Step Process)

### Step 1: Create Staged Upload

```graphql
mutation CreateStagedUpload($input: [StagedUploadInput!]!) {
  stagedUploadsCreate(input: $input) {
    stagedTargets {
      url
      resourceUrl
      parameters {
        name
        value
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": [
    {
      "filename": "product-image.jpg",
      "mimeType": "image/jpeg",
      "httpMethod": "POST",
      "resource": "FILE"
    }
  ]
}
```

### Step 2: Create File from Staged Upload

```graphql
mutation CreateFile($files: [FileCreateInput!]!) {
  fileCreate(files: $files) {
    files {
      id
      alt
      fileStatus
      ... on MediaImage {
        image {
          url
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "files": [
    {
      "alt": "Summer collection product",
      "contentType": "IMAGE",
      "originalSource": "https://storage.shopify.com/staged/abc123..."
    }
  ]
}
```

## Create File from URL

```graphql
mutation CreateFileFromUrl($files: [FileCreateInput!]!) {
  fileCreate(files: $files) {
    files {
      id
      alt
      fileStatus
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "files": [
    {
      "alt": "Product image",
      "contentType": "IMAGE",
      "originalSource": "https://example.com/images/product.jpg"
    }
  ]
}
```

## Create Video

```graphql
mutation CreateVideo($files: [FileCreateInput!]!) {
  fileCreate(files: $files) {
    files {
      id
      fileStatus
      ... on Video {
        sources {
          url
          mimeType
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "files": [
    {
      "alt": "Product demo video",
      "contentType": "VIDEO",
      "originalSource": "https://storage.shopify.com/staged/video123..."
    }
  ]
}
```

## Create External Video (YouTube/Vimeo)

```graphql
mutation CreateExternalVideo($files: [FileCreateInput!]!) {
  fileCreate(files: $files) {
    files {
      id
      ... on ExternalVideo {
        embedUrl
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "files": [
    {
      "alt": "Product tutorial",
      "contentType": "EXTERNAL_VIDEO",
      "originalSource": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    }
  ]
}
```

## Update File

```graphql
mutation UpdateFile($files: [FileUpdateInput!]!) {
  fileUpdate(files: $files) {
    files {
      id
      alt
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "files": [
    {
      "id": "gid://shopify/MediaImage/123",
      "alt": "Updated alt text for accessibility"
    }
  ]
}
```

## Delete Files

```graphql
mutation DeleteFiles($fileIds: [ID!]!) {
  fileDelete(fileIds: $fileIds) {
    deletedFileIds
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "fileIds": ["gid://shopify/MediaImage/123", "gid://shopify/MediaImage/456"]
}
```

## File Content Types

| Type | Description |
|------|-------------|
| `IMAGE` | JPEG, PNG, GIF, WebP images |
| `VIDEO` | MP4, WebM videos |
| `EXTERNAL_VIDEO` | YouTube, Vimeo embeds |
| `MODEL_3D` | 3D model files (GLB, USDZ) |
| `FILE` | Generic files (PDF, documents) |

## File Status

| Status | Description |
|--------|-------------|
| `UPLOADED` | File uploaded, processing |
| `PROCESSING` | Being processed |
| `READY` | Ready for use |
| `FAILED` | Upload/processing failed |

## Query Files by Type

```graphql
query ListImages($first: Int!) {
  files(first: $first, query: "media_type:IMAGE") {
    nodes {
      id
      ... on MediaImage {
        image {
          url
          width
          height
        }
      }
    }
  }
}
```

## Search Files

```graphql
query SearchFiles($query: String!) {
  files(first: 10, query: $query) {
    nodes {
      id
      alt
      fileStatus
    }
  }
}
```
Variables: `{ "query": "alt:product OR filename:banner" }`

## File Search Filters

| Filter | Example | Description |
|--------|---------|-------------|
| `media_type` | `media_type:IMAGE` | Filter by type |
| `status` | `status:READY` | Filter by status |
| `filename` | `filename:hero` | Search filename |
| `alt` | `alt:product` | Search alt text |
| `created_at` | `created_at:>2024-01-01` | Filter by date |

## Staged Upload Resources

| Resource | Description |
|----------|-------------|
| `FILE` | General file upload |
| `IMAGE` | Image file |
| `VIDEO` | Video file |
| `MODEL_3D` | 3D model file |
| `BULK_MUTATION_VARIABLES` | Bulk operation data |
| `PRODUCT_MEDIA` | Product media attachment |

## Staged Upload HTTP Methods

| Method | Use Case |
|--------|----------|
| `POST` | Multipart form upload |
| `PUT` | Direct binary upload |

## API Scopes Required

- `read_files` - Read files
- `write_files` - Upload, update, delete files

## Notes

- Files are processed asynchronously; poll `fileStatus` until `READY`
- Maximum of 250 files per `fileCreate` call
- Alt text improves SEO and accessibility
- Use staged uploads for large files
- External videos don't count against file storage
- 3D models require GLB or USDZ format

### references/fulfillments.md

# Shopify Fulfillments

Manage order fulfillment, tracking, and fulfillment orders via the GraphQL Admin API.

## Overview

Fulfillment orders represent line items to be fulfilled from specific locations. Fulfillments are the actual shipments created to fulfill those orders.

## List Fulfillment Orders

```graphql
query ListFulfillmentOrders($first: Int!, $query: String) {
  fulfillmentOrders(first: $first, query: $query) {
    nodes {
      id
      status
      requestStatus
      assignedLocation {
        name
        address1
        city
      }
      order {
        id
        name
      }
      lineItems(first: 10) {
        nodes {
          id
          totalQuantity
          remainingQuantity
          lineItem {
            title
            sku
          }
        }
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Fulfillment Order

```graphql
query GetFulfillmentOrder($id: ID!) {
  fulfillmentOrder(id: $id) {
    id
    status
    requestStatus
    createdAt
    updatedAt
    assignedLocation {
      name
      address1
      city
      countryCode
    }
    destination {
      firstName
      lastName
      address1
      city
      provinceCode
      countryCode
    }
    order {
      id
      name
      customer {
        displayName
      }
    }
    lineItems(first: 20) {
      nodes {
        id
        totalQuantity
        remainingQuantity
        lineItem {
          title
          sku
          variant {
            id
          }
        }
      }
    }
    fulfillments(first: 5) {
      nodes {
        id
        status
        trackingInfo {
          number
          url
          company
        }
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/FulfillmentOrder/123" }`

## Create Fulfillment

> REQUIRES PERMISSION: Creating a fulfillment marks items as shipped and sends shipping notification emails to customers. This affects the customer experience and order status. Always ask the user for explicit confirmation, show the items being fulfilled and tracking info, and wait for approval before executing this operation.

```graphql
mutation CreateFulfillment($fulfillment: FulfillmentInput!) {
  fulfillmentCreate(fulfillment: $fulfillment) {
    fulfillment {
      id
      status
      trackingInfo {
        number
        url
        company
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "fulfillment": {
    "lineItemsByFulfillmentOrder": [
      {
        "fulfillmentOrderId": "gid://shopify/FulfillmentOrder/123",
        "fulfillmentOrderLineItems": [
          {
            "id": "gid://shopify/FulfillmentOrderLineItem/456",
            "quantity": 2
          }
        ]
      }
    ],
    "trackingInfo": {
      "number": "1Z999AA10123456784",
      "url": "https://www.ups.com/track?tracknum=1Z999AA10123456784",
      "company": "UPS"
    },
    "notifyCustomer": true
  }
}
```

## Create Fulfillment (Full Order)

```graphql
mutation CreateFullFulfillment($fulfillment: FulfillmentInput!) {
  fulfillmentCreate(fulfillment: $fulfillment) {
    fulfillment {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "fulfillment": {
    "lineItemsByFulfillmentOrder": [
      {
        "fulfillmentOrderId": "gid://shopify/FulfillmentOrder/123"
      }
    ],
    "trackingInfo": {
      "number": "9400111899223033335301",
      "company": "USPS"
    },
    "notifyCustomer": true
  }
}
```

## Cancel Fulfillment

> REQUIRES PERMISSION: Cancelling a fulfillment reverses the shipment status and may confuse customers who already received shipping notifications. Always ask the user for explicit confirmation before executing this operation.

```graphql
mutation CancelFulfillment($id: ID!) {
  fulfillmentCancel(id: $id) {
    fulfillment {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Add Tracking Information

```graphql
mutation CreateFulfillmentEvent($fulfillmentEvent: FulfillmentEventInput!) {
  fulfillmentEventCreate(fulfillmentEvent: $fulfillmentEvent) {
    fulfillmentEvent {
      id
      status
      happenedAt
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "fulfillmentEvent": {
    "fulfillmentId": "gid://shopify/Fulfillment/123",
    "status": "IN_TRANSIT",
    "happenedAt": "2025-01-15T14:30:00Z"
  }
}
```

## Hold Fulfillment Order

> REQUIRES PERMISSION: Holding a fulfillment order pauses order processing and may delay shipments to customers. Always ask the user for explicit confirmation, show the reason for the hold, and wait for approval before executing this operation.

```graphql
mutation HoldFulfillmentOrder($id: ID!, $fulfillmentHold: FulfillmentOrderHoldInput!) {
  fulfillmentOrderHold(id: $id, fulfillmentHold: $fulfillmentHold) {
    fulfillmentOrder {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/FulfillmentOrder/123",
  "fulfillmentHold": {
    "reason": "INVENTORY_OUT_OF_STOCK",
    "reasonNotes": "Waiting for restock shipment"
  }
}
```

## Release Hold

```graphql
mutation ReleaseFulfillmentOrderHold($id: ID!) {
  fulfillmentOrderReleaseHold(id: $id) {
    fulfillmentOrder {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Move Fulfillment Order to Different Location

```graphql
mutation MoveFulfillmentOrder($id: ID!, $newLocationId: ID!) {
  fulfillmentOrderMove(id: $id, newLocationId: $newLocationId) {
    movedFulfillmentOrder {
      id
      assignedLocation {
        name
      }
    }
    userErrors {
      field
      message
    }
  }
}
```

## Cancel Fulfillment Order

> REQUIRES PERMISSION: Cancelling a fulfillment order stops the order from being fulfilled and affects the entire fulfillment workflow. Always ask the user for explicit confirmation before executing this operation.

```graphql
mutation CancelFulfillmentOrder($id: ID!) {
  fulfillmentOrderCancel(id: $id) {
    fulfillmentOrder {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Split Fulfillment Order

```graphql
mutation SplitFulfillmentOrder($fulfillmentOrderSplits: [FulfillmentOrderSplitInput!]!) {
  fulfillmentOrderSplit(fulfillmentOrderSplits: $fulfillmentOrderSplits) {
    fulfillmentOrderSplits {
      fulfillmentOrder {
        id
      }
      remainingFulfillmentOrder {
        id
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "fulfillmentOrderSplits": [
    {
      "fulfillmentOrderId": "gid://shopify/FulfillmentOrder/123",
      "fulfillmentOrderLineItems": [
        {
          "id": "gid://shopify/FulfillmentOrderLineItem/456",
          "quantity": 1
        }
      ]
    }
  ]
}
```

## Fulfillment Order Status

| Status | Description |
|--------|-------------|
| `OPEN` | Ready to fulfill |
| `IN_PROGRESS` | Being fulfilled |
| `CANCELLED` | Cancelled |
| `INCOMPLETE` | Partially fulfilled, remaining cancelled |
| `CLOSED` | Fully fulfilled |
| `SCHEDULED` | Scheduled for future date |
| `ON_HOLD` | On hold |

## Fulfillment Event Status

| Status | Description |
|--------|-------------|
| `CONFIRMED` | Shipment confirmed |
| `IN_TRANSIT` | Package in transit |
| `OUT_FOR_DELIVERY` | Out for delivery |
| `DELIVERED` | Delivered |
| `FAILURE` | Delivery failed |
| `ATTEMPTED_DELIVERY` | Delivery attempted |

## Hold Reasons

| Reason | Description |
|--------|-------------|
| `AWAITING_PAYMENT` | Waiting for payment |
| `HIGH_RISK_OF_FRAUD` | Fraud risk detected |
| `INCORRECT_ADDRESS` | Address needs verification |
| `INVENTORY_OUT_OF_STOCK` | Item out of stock |
| `OTHER` | Custom reason |

## Assigned Fulfillment Orders

For fulfillment service apps:

```graphql
query AssignedFulfillmentOrders($first: Int!) {
  assignedFulfillmentOrders(first: $first, assignmentStatus: FULFILLMENT_REQUESTED) {
    nodes {
      id
      status
      requestStatus
      order {
        name
      }
    }
  }
}
```

## API Scopes Required

- `read_orders` - Read fulfillment orders
- `write_orders` - Create fulfillments
- `read_assigned_fulfillment_orders` - For fulfillment service apps
- `write_assigned_fulfillment_orders` - For fulfillment service apps

## Notes

- Fulfillment orders are created automatically when orders are placed
- Multiple fulfillments can be created for one fulfillment order
- Use `notifyCustomer: true` to send shipping confirmation emails
- Tracking companies: UPS, USPS, FedEx, DHL, etc.
- Fulfillment orders can be moved between locations

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `fulfillmentCreate` | Marks items as shipped, sends customer notifications | Partial (can cancel) |
| `fulfillmentCancel` | Reverses shipment status, may confuse customers | Partial (can create new) |
| `fulfillmentOrderHold` | Pauses order processing, delays shipments | Yes (can release) |
| `fulfillmentOrderReleaseHold` | Resumes order processing | N/A |
| `fulfillmentOrderCancel` | Stops fulfillment workflow completely | No - Status change is permanent |

Permission Protocol: 
- For fulfillment creation: Show order ID, items, quantities, tracking info, and whether customer will be notified
- For cancellations/holds: Show fulfillment/order ID, current status, and impact on customer experience
- Wait for explicit "yes", "confirm", or "proceed"

### references/gift-cards.md

# Shopify Gift Cards

Create and manage gift cards via the GraphQL Admin API.

## Overview

Gift cards are prepaid store credit that customers can use for purchases. They can be created by merchants or purchased by customers.

## List Gift Cards

```graphql
query ListGiftCards($first: Int!, $after: String, $query: String) {
  giftCards(first: $first, after: $after, query: $query, sortKey: CREATED_AT, reverse: true) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      lastCharacters
      initialValue {
        amount
        currencyCode
      }
      balance {
        amount
        currencyCode
      }
      enabled
      expiresOn
      createdAt
      customer {
        displayName
      }
    }
  }
}
```
Variables: `{ "first": 20 }`

## Get Gift Card

```graphql
query GetGiftCard($id: ID!) {
  giftCard(id: $id) {
    id
    lastCharacters
    maskedCode
    initialValue {
      amount
      currencyCode
    }
    balance {
      amount
      currencyCode
    }
    enabled
    expiresOn
    createdAt
    disabledAt
    note
    customer {
      id
      displayName
      defaultEmailAddress {
        emailAddress
      }
    }
    order {
      id
      name
    }
    transactions(first: 20) {
      nodes {
        id
        amount {
          amount
          currencyCode
        }
        processedAt
        note
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/GiftCard/123" }`

## Get Gift Cards Count

```graphql
query GetGiftCardsCount($query: String) {
  giftCardsCount(query: $query) {
    count
  }
}
```
Variables: `{ "query": "enabled:true" }`

## Create Gift Card

```graphql
mutation CreateGiftCard($input: GiftCardCreateInput!) {
  giftCardCreate(input: $input) {
    giftCard {
      id
      lastCharacters
      initialValue {
        amount
      }
      balance {
        amount
      }
    }
    giftCardCode
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "initialValue": "50.00",
    "customerId": "gid://shopify/Customer/123",
    "note": "Birthday gift card"
  }
}
```

## Create Gift Card with Custom Code

```graphql
mutation CreateGiftCardWithCode($input: GiftCardCreateInput!) {
  giftCardCreate(input: $input) {
    giftCard {
      id
      lastCharacters
    }
    giftCardCode
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "initialValue": "100.00",
    "code": "HAPPY2025GIFT",
    "note": "Promotional gift card"
  }
}
```

## Create Gift Card with Expiration

```graphql
mutation CreateExpiringGiftCard($input: GiftCardCreateInput!) {
  giftCardCreate(input: $input) {
    giftCard {
      id
      expiresOn
    }
    giftCardCode
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "initialValue": "25.00",
    "expiresOn": "2025-12-31",
    "note": "Holiday promotional card"
  }
}
```

## Create Gift Card with Recipient

```graphql
mutation CreateGiftCardForRecipient($input: GiftCardCreateInput!) {
  giftCardCreate(input: $input) {
    giftCard {
      id
    }
    giftCardCode
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "initialValue": "75.00",
    "recipientAttributes": {
      "email": "recipient@example.com",
      "message": "Happy Birthday! Enjoy shopping!",
      "sendNotificationAt": "2025-03-15T09:00:00Z"
    }
  }
}
```

## Update Gift Card

```graphql
mutation UpdateGiftCard($id: ID!, $input: GiftCardUpdateInput!) {
  giftCardUpdate(id: $id, input: $input) {
    giftCard {
      id
      note
      expiresOn
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/GiftCard/123",
  "input": {
    "note": "Updated note for tracking",
    "expiresOn": "2026-06-30"
  }
}
```

## Credit Gift Card (Add Balance)

> REQUIRES PERMISSION: Adding balance to a gift card affects customer funds and creates a transaction record. Always ask the user for explicit confirmation before executing this operation.

```graphql
mutation CreditGiftCard($id: ID!, $creditInput: GiftCardCreditInput!) {
  giftCardCredit(id: $id, creditInput: $creditInput) {
    giftCard {
      id
      balance {
        amount
      }
    }
    giftCardCreditTransaction {
      id
      amount {
        amount
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/GiftCard/123",
  "creditInput": {
    "creditAmount": {
      "amount": "25.00",
      "currencyCode": "USD"
    },
    "note": "Bonus credit for loyalty"
  }
}
```

## Debit Gift Card (Remove Balance)

> REQUIRES PERMISSION: Removing balance from a gift card affects customer funds and cannot be easily reversed. Always ask the user for explicit confirmation before executing this operation.

```graphql
mutation DebitGiftCard($id: ID!, $debitInput: GiftCardDebitInput!) {
  giftCardDebit(id: $id, debitInput: $debitInput) {
    giftCard {
      id
      balance {
        amount
      }
    }
    giftCardDebitTransaction {
      id
      amount {
        amount
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/GiftCard/123",
  "debitInput": {
    "debitAmount": {
      "amount": "10.00",
      "currencyCode": "USD"
    },
    "note": "Balance adjustment"
  }
}
```

## Deactivate Gift Card

> REQUIRES PERMISSION: Deactivating a gift card is PERMANENT and IRREVERSIBLE. The gift card cannot be reactivated and any remaining balance will be lost. Always ask the user for explicit confirmation and show the current balance before executing this operation.

Permanently disable a gift card:

```graphql
mutation DeactivateGiftCard($id: ID!) {
  giftCardDeactivate(id: $id) {
    giftCard {
      id
      enabled
      disabledAt
    }
    userErrors {
      field
      message
    }
  }
}
```

Note: Deactivation is permanent and cannot be reversed.

## Send Customer Notification

```graphql
mutation SendGiftCardNotification($id: ID!) {
  giftCardSendNotificationToCustomer(id: $id) {
    giftCard {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```

## Send Recipient Notification

```graphql
mutation SendRecipientNotification($id: ID!) {
  giftCardSendNotificationToRecipient(id: $id) {
    giftCard {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```

## Search Gift Cards

```graphql
query SearchGiftCards($query: String!) {
  giftCards(first: 10, query: $query) {
    nodes {
      id
      lastCharacters
      balance {
        amount
      }
      enabled
    }
  }
}
```
Variables: `{ "query": "last_characters:ABC1 AND enabled:true" }`

## Search Query Filters

| Filter | Example | Description |
|--------|---------|-------------|
| `last_characters` | `last_characters:ABC1` | Last 4 characters of code |
| `enabled` | `enabled:true` | Active/inactive status |
| `balance` | `balance:>0` | Balance amount |
| `initial_value` | `initial_value:>=50` | Initial value |
| `created_at` | `created_at:>2024-01-01` | Creation date |

## Gift Card Configuration

```graphql
query GetGiftCardConfiguration {
  giftCardConfiguration {
    expiresAfter {
      months
      years
    }
    isEnabled
  }
}
```

## API Scopes Required

- `read_gift_cards` - Read gift cards
- `write_gift_cards` - Create, update, deactivate gift cards

## Notes

- Gift card codes are only shown once at creation
- `lastCharacters` shows last 4 digits for identification
- Deactivation is permanent
- Gift cards can be assigned to customers or remain unassigned
- Recipient notifications can be scheduled for future delivery
- Balance adjustments create transaction history

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `giftCardDeactivate` | Permanently disables gift card, making balance unrecoverable | No - IRREVERSIBLE |
| `giftCardCredit` | Adds balance to gift card (affects customer funds) | Partial (requires debit) |
| `giftCardDebit` | Removes balance from gift card (affects customer funds) | Partial (requires credit) |

Permission Protocol: Before executing any of these operations:
1. Show the gift card ID, masked code, and current balance
2. Describe the impact (especially for deactivation - warn about permanent loss)
3. Wait for explicit user confirmation with "yes", "confirm", or "proceed"

### references/inventory.md

# Shopify Inventory & Locations

## Get Inventory Levels

```graphql
query GetInventoryLevels($inventoryItemId: ID!) {
  inventoryItem(id: $inventoryItemId) {
    id
    sku
    inventoryLevels(first: 10) {
      nodes {
        id
        quantities(names: ["available", "incoming", "committed", "on_hand"]) {
          name
          quantity
        }
        location {
          id
          name
        }
      }
    }
  }
}
```
Variables: `{ "inventoryItemId": "gid://shopify/InventoryItem/123" }`

Quantity names:
- `available` - quantity available for sale
- `incoming` - quantity being transferred in
- `committed` - quantity committed to orders
- `on_hand` - total physical quantity

## List Locations

```graphql
query ListLocations {
  locations(first: 10) {
    nodes {
      id
      name
      address {
        address1
        city
        province
        country
      }
      isActive
    }
  }
}
```

## Adjust Inventory

> REQUIRES PERMISSION: Adjusting inventory levels directly affects product availability and stock counts. This can result in overselling or incorrect stock levels. Always ask the user for explicit confirmation, show the current quantity, the delta, and the final quantity before executing this operation.

```graphql
mutation AdjustInventory($input: InventoryAdjustQuantitiesInput!) {
  inventoryAdjustQuantities(input: $input) {
    inventoryAdjustmentGroup {
      reason
      changes {
        name
        delta
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "reason": "correction",
    "name": "available",
    "changes": [
      {
        "inventoryItemId": "gid://shopify/InventoryItem/123",
        "locationId": "gid://shopify/Location/456",
        "delta": 10
      }
    ]
  }
}
```

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `inventoryAdjustQuantities` | Directly modifies stock levels, affecting product availability | Partial - Can adjust again, but changes are immediate |

Permission Protocol: Before executing `inventoryAdjustQuantities`:
1. Show the inventory item ID and SKU
2. Display the current quantity at the location
3. Show the delta (change amount: positive or negative)
4. Calculate and show the resulting quantity
5. Indicate the reason for the adjustment
6. Wait for explicit user confirmation with "yes", "confirm", or "proceed"
7. Warn that changes are immediate and affect customer-facing availability

### references/locations.md

# Shopify Locations

Manage inventory locations for fulfillment via the GraphQL Admin API.

## Overview

Locations are physical places where you stock inventory and fulfill orders from. Each location can have different inventory levels and fulfillment settings.

## List Locations

```graphql
query ListLocations($first: Int!, $includeInactive: Boolean) {
  locations(first: $first, includeInactive: $includeInactive) {
    nodes {
      id
      name
      isActive
      fulfillsOnlineOrders
      address {
        address1
        address2
        city
        province
        country
        zip
        phone
      }
    }
  }
}
```
Variables: `{ "first": 20, "includeInactive": false }`

## Get Location

```graphql
query GetLocation($id: ID!) {
  location(id: $id) {
    id
    name
    isActive
    isPrimary
    fulfillsOnlineOrders
    hasActiveInventory
    shipsInventory
    address {
      address1
      address2
      city
      province
      provinceCode
      country
      countryCode
      zip
      phone
    }
    localPickupSettingsV2 {
      instructions
      pickupTime
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Location/123" }`

## Get Locations Count

```graphql
query GetLocationsCount {
  locationsCount {
    count
  }
}
```

## Add Location

```graphql
mutation AddLocation($input: LocationAddInput!) {
  locationAdd(input: $input) {
    location {
      id
      name
      address {
        address1
        city
        country
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "name": "New York Warehouse",
    "address": {
      "address1": "123 Warehouse Ave",
      "city": "New York",
      "provinceCode": "NY",
      "countryCode": "US",
      "zip": "10001",
      "phone": "+1-212-555-0100"
    },
    "fulfillsOnlineOrders": true
  }
}
```

## Edit Location

```graphql
mutation EditLocation($id: ID!, $input: LocationEditInput!) {
  locationEdit(id: $id, input: $input) {
    location {
      id
      name
      address {
        address1
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Location/123",
  "input": {
    "name": "NY Warehouse - Main",
    "address": {
      "phone": "+1-212-555-0200"
    }
  }
}
```

## Activate Location

```graphql
mutation ActivateLocation($locationId: ID!) {
  locationActivate(locationId: $locationId) {
    location {
      id
      isActive
    }
    userErrors {
      field
      message
    }
  }
}
```

## Deactivate Location

```graphql
mutation DeactivateLocation($locationId: ID!, $destinationLocationId: ID) {
  locationDeactivate(locationId: $locationId, destinationLocationId: $destinationLocationId) {
    location {
      id
      isActive
    }
    userErrors {
      field
      message
    }
  }
}
```

Note: When deactivating, inventory moves to the destination location.

## Delete Location

```graphql
mutation DeleteLocation($locationId: ID!) {
  locationDelete(locationId: $locationId) {
    deletedLocationId
    userErrors {
      field
      message
    }
  }
}
```

## Enable Local Pickup

```graphql
mutation EnableLocalPickup($localPickupSettings: DeliveryLocationLocalPickupEnableInput!) {
  locationLocalPickupEnable(localPickupSettings: $localPickupSettings) {
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "localPickupSettings": {
    "locationId": "gid://shopify/Location/123",
    "instructions": "Located at the back of the store. Ring the bell for assistance.",
    "pickupTime": "TWENTY_FOUR_HOURS"
  }
}
```

## Disable Local Pickup

```graphql
mutation DisableLocalPickup($locationId: ID!) {
  locationLocalPickupDisable(locationId: $locationId) {
    userErrors {
      field
      message
    }
  }
}
```

## Location by Identifier

```graphql
query GetLocationByIdentifier($identifier: LocationIdentifierInput!) {
  locationByIdentifier(identifier: $identifier) {
    id
    name
    isActive
  }
}
```
Variables:
```json
{
  "identifier": {
    "gid": "gid://shopify/Location/123"
  }
}
```

## Locations for Delivery Profiles

```graphql
query GetDeliveryLocations($first: Int!) {
  locationsAvailableForDeliveryProfilesConnection(first: $first) {
    nodes {
      id
      name
      fulfillsOnlineOrders
    }
  }
}
```

## Location Fields

| Field | Description |
|-------|-------------|
| `name` | Display name |
| `isActive` | Whether location is active |
| `isPrimary` | Default location for inventory |
| `fulfillsOnlineOrders` | Can fulfill online orders |
| `hasActiveInventory` | Has inventory tracked here |
| `shipsInventory` | Can ship from this location |
| `activatable` | Can be activated |
| `deactivatable` | Can be deactivated |
| `deletable` | Can be deleted |

## Local Pickup Times

| Value | Description |
|-------|-------------|
| `ONE_HOUR` | Ready in 1 hour |
| `TWO_HOURS` | Ready in 2 hours |
| `FOUR_HOURS` | Ready in 4 hours |
| `TWENTY_FOUR_HOURS` | Ready in 24 hours |
| `TWO_TO_FOUR_DAYS` | Ready in 2-4 days |
| `FIVE_OR_MORE_DAYS` | Ready in 5+ days |

## B2B Company Locations

For B2B businesses:

```graphql
query ListCompanyLocations($first: Int!) {
  companyLocations(first: $first) {
    nodes {
      id
      name
      company {
        id
        name
      }
      billingAddress {
        address1
        city
      }
      shippingAddress {
        address1
        city
      }
    }
  }
}
```

### Create Company Location

```graphql
mutation CreateCompanyLocation($companyId: ID!, $input: CompanyLocationInput!) {
  companyLocationCreate(companyId: $companyId, input: $input) {
    companyLocation {
      id
      name
    }
    userErrors {
      field
      message
    }
  }
}
```

## API Scopes Required

- `read_locations` - Read locations
- `write_locations` - Create, update, delete locations
- `read_inventory` - Read inventory at locations
- `write_inventory` - Manage inventory at locations

## Notes

- At least one location must remain active
- Deactivating transfers inventory to another location
- Primary location is the default for new inventory
- Location changes affect fulfillment order assignments
- Local pickup requires location address to be complete

### references/marketing.md

# Shopify Marketing

Manage marketing activities, events, and customer marketing consent via the GraphQL Admin API.

## Marketing Activities

Marketing activities track promotional campaigns like email marketing, social media ads, and other marketing efforts.

### List Marketing Activities

```graphql
query ListMarketingActivities($first: Int!, $after: String) {
  marketingActivities(first: $first, after: $after, sortKey: CREATED_AT, reverse: true) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      title
      activityListUrl
      status
      createdAt
      budget {
        budgetType
        total {
          amount
          currencyCode
        }
      }
      utmParameters {
        campaign
        source
        medium
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

### Get Marketing Activity

```graphql
query GetMarketingActivity($id: ID!) {
  marketingActivity(id: $id) {
    id
    title
    status
    activityListUrl
    createdAt
    budget {
      budgetType
      total {
        amount
        currencyCode
      }
    }
    utmParameters {
      campaign
      source
      medium
    }
  }
}
```
Variables: `{ "id": "gid://shopify/MarketingActivity/123" }`

### Create External Marketing Activity

```graphql
mutation CreateExternalMarketingActivity($input: MarketingActivityCreateExternalInput!) {
  marketingActivityCreateExternal(input: $input) {
    marketingActivity {
      id
      title
      status
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "title": "Summer Email Campaign",
    "remoteId": "campaign-123",
    "utm": {
      "campaign": "summer_sale",
      "source": "email",
      "medium": "newsletter"
    },
    "budget": {
      "budgetType": "DAILY",
      "total": {
        "amount": "100.00",
        "currencyCode": "USD"
      }
    },
    "scheduledToEndAt": "2025-08-31T23:59:59Z",
    "adSpend": {
      "amount": "0.00",
      "currencyCode": "USD"
    },
    "channelHandle": "email-marketing"
  }
}
```

### Update External Marketing Activity

```graphql
mutation UpdateExternalMarketingActivity($marketingActivityId: ID!, $input: MarketingActivityUpdateExternalInput!) {
  marketingActivityUpdateExternal(marketingActivityId: $marketingActivityId, input: $input) {
    marketingActivity {
      id
      title
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

### Delete External Marketing Activity

```graphql
mutation DeleteExternalMarketingActivity($marketingActivityId: ID!) {
  marketingActivityDeleteExternal(marketingActivityId: $marketingActivityId) {
    deletedMarketingActivityId
    userErrors {
      field
      message
    }
  }
}
```

## Marketing Events

Marketing events represent trackable marketing-related actions.

### List Marketing Events

```graphql
query ListMarketingEvents($first: Int!) {
  marketingEvents(first: $first, sortKey: STARTED_AT, reverse: true) {
    nodes {
      id
      type
      startedAt
      channel
      utmParameters {
        campaign
        source
        medium
      }
    }
  }
}
```

### Get Marketing Event

```graphql
query GetMarketingEvent($id: ID!) {
  marketingEvent(id: $id) {
    id
    type
    startedAt
    endedAt
    channel
    utmParameters {
      campaign
      source
      medium
    }
  }
}
```

## Marketing Engagement

Track engagement metrics for marketing activities.

### Create Marketing Engagement

```graphql
mutation CreateMarketingEngagement($marketingActivityId: ID!, $marketingEngagement: MarketingEngagementInput!) {
  marketingEngagementCreate(marketingActivityId: $marketingActivityId, marketingEngagement: $marketingEngagement) {
    marketingEngagement {
      occurredOn
      impressionsCount
      clicksCount
      sessionsCount
      salesAmount {
        amount
        currencyCode
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "marketingActivityId": "gid://shopify/MarketingActivity/123",
  "marketingEngagement": {
    "occurredOn": "2025-01-15",
    "impressionsCount": 5000,
    "clicksCount": 150,
    "sessionsCount": 120,
    "ordersCount": 10,
    "salesAmount": {
      "amount": "1500.00",
      "currencyCode": "USD"
    }
  }
}
```

### Delete Marketing Engagements

```graphql
mutation DeleteMarketingEngagements($channelHandle: String!) {
  marketingEngagementsDelete(channelHandle: $channelHandle) {
    deletedMarketingEngagementsCount
    userErrors {
      field
      message
    }
  }
}
```

## Customer Marketing Consent

### Update Email Marketing Consent

```graphql
mutation UpdateEmailMarketingConsent($input: CustomerEmailMarketingConsentUpdateInput!) {
  customerEmailMarketingConsentUpdate(input: $input) {
    customer {
      id
      defaultEmailAddress {
        emailAddress
        marketingState
        marketingOptInLevel
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "customerId": "gid://shopify/Customer/123",
    "emailMarketingConsent": {
      "marketingState": "SUBSCRIBED",
      "marketingOptInLevel": "SINGLE_OPT_IN",
      "consentUpdatedAt": "2025-01-15T10:00:00Z"
    }
  }
}
```

### Update SMS Marketing Consent

```graphql
mutation UpdateSmsMarketingConsent($input: CustomerSmsMarketingConsentUpdateInput!) {
  customerSmsMarketingConsentUpdate(input: $input) {
    customer {
      id
      smsMarketingConsent {
        marketingState
        marketingOptInLevel
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "customerId": "gid://shopify/Customer/123",
    "smsMarketingConsent": {
      "marketingState": "SUBSCRIBED",
      "marketingOptInLevel": "SINGLE_OPT_IN",
      "consentUpdatedAt": "2025-01-15T10:00:00Z"
    }
  }
}
```

## Marketing Consent States

| State | Description |
|-------|-------------|
| `NOT_SUBSCRIBED` | Customer has not subscribed |
| `PENDING` | Awaiting confirmation (double opt-in) |
| `SUBSCRIBED` | Customer is subscribed |
| `UNSUBSCRIBED` | Customer has unsubscribed |
| `REDACTED` | Customer data has been redacted |
| `INVALID` | Invalid contact information |

## Opt-In Levels

| Level | Description |
|-------|-------------|
| `SINGLE_OPT_IN` | Subscribed without confirmation |
| `CONFIRMED_OPT_IN` | Subscribed with email/SMS confirmation |
| `UNKNOWN` | Opt-in level not specified |

## UTM Parameters

Track marketing attribution with UTM parameters:

| Parameter | Description |
|-----------|-------------|
| `campaign` | Campaign name |
| `source` | Traffic source (google, facebook, email) |
| `medium` | Marketing medium (cpc, banner, newsletter) |
| `term` | Paid search keywords |
| `content` | Differentiate similar content/links |

## API Scopes Required

- `read_marketing_events` - Read marketing events
- `write_marketing_events` - Create/update marketing events
- `read_customers` - Read customer marketing consent
- `write_customers` - Update customer marketing consent

### references/markets.md

# Shopify Markets

Manage international markets for localized shopping experiences via the GraphQL Admin API.

## Overview

Markets define customized shopping experiences for different regions, including pricing, currency, content, and fulfillment settings.

## List Markets

```graphql
query ListMarkets($first: Int!) {
  markets(first: $first) {
    nodes {
      id
      name
      handle
      enabled
      primary
      currencySettings {
        baseCurrency {
          currencyCode
        }
        localCurrencies
      }
      regions(first: 10) {
        nodes {
          ... on MarketRegionCountry {
            code
            name
          }
        }
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Market

```graphql
query GetMarket($id: ID!) {
  market(id: $id) {
    id
    name
    handle
    enabled
    primary
    currencySettings {
      baseCurrency {
        currencyCode
      }
      localCurrencies
    }
    priceInclusions {
      includeTaxes
    }
    webPresence {
      domain {
        host
      }
      defaultLocale
      alternateLocales
      subfolderSuffix
    }
    regions(first: 20) {
      nodes {
        ... on MarketRegionCountry {
          code
          name
        }
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Market/123" }`

## Create Market

```graphql
mutation CreateMarket($input: MarketCreateInput!) {
  marketCreate(input: $input) {
    market {
      id
      name
      handle
      enabled
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "name": "European Union",
    "handle": "eu",
    "enabled": true,
    "regions": [
      { "countryCode": "DE" },
      { "countryCode": "FR" },
      { "countryCode": "IT" },
      { "countryCode": "ES" },
      { "countryCode": "NL" }
    ]
  }
}
```

## Update Market

```graphql
mutation UpdateMarket($id: ID!, $input: MarketUpdateInput!) {
  marketUpdate(id: $id, input: $input) {
    market {
      id
      name
      enabled
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Market/123",
  "input": {
    "name": "EU Market",
    "enabled": true
  }
}
```

## Delete Market

```graphql
mutation DeleteMarket($id: ID!) {
  marketDelete(id: $id) {
    deletedId
    userErrors {
      field
      message
    }
  }
}
```

## Market Localizations

### Get Market Localizable Resource

```graphql
query GetMarketLocalizableResource($resourceId: ID!) {
  marketLocalizableResource(resourceId: $resourceId) {
    resourceId
    marketLocalizableContent {
      key
      value
      digest
      marketLocalizationsCount {
        count
      }
    }
  }
}
```

### List Market Localizable Resources

```graphql
query ListMarketLocalizableResources($resourceType: MarketLocalizableResourceType!, $first: Int!) {
  marketLocalizableResources(resourceType: $resourceType, first: $first) {
    nodes {
      resourceId
      marketLocalizableContent {
        key
        value
        digest
      }
    }
  }
}
```

### Register Market Localizations

```graphql
mutation RegisterMarketLocalizations($resourceId: ID!, $marketLocalizations: [MarketLocalizationRegisterInput!]!) {
  marketLocalizationsRegister(resourceId: $resourceId, marketLocalizations: $marketLocalizations) {
    marketLocalizations {
      key
      value
      marketId
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "resourceId": "gid://shopify/Product/123",
  "marketLocalizations": [
    {
      "key": "title",
      "value": "Summer Collection T-Shirt (EU Edition)",
      "marketId": "gid://shopify/Market/456",
      "marketLocalizableContentDigest": "abc123digest"
    }
  ]
}
```

### Remove Market Localizations

```graphql
mutation RemoveMarketLocalizations($resourceId: ID!, $marketLocalizationKeys: [String!]!, $marketIds: [ID!]!) {
  marketLocalizationsRemove(resourceId: $resourceId, marketLocalizationKeys: $marketLocalizationKeys, marketIds: $marketIds) {
    marketLocalizations {
      key
      marketId
    }
    userErrors {
      field
      message
    }
  }
}
```

## Resolve Market for Buyer

```graphql
query ResolveMarket($buyerSignal: BuyerSignalInput!) {
  marketsResolvedValues(buyerSignal: $buyerSignal) {
    market {
      id
      name
    }
    country {
      code
    }
    language
    currency
  }
}
```
Variables:
```json
{
  "buyerSignal": {
    "countryCode": "DE",
    "language": "de"
  }
}
```

## Market Types

| Type | Description |
|------|-------------|
| `PRIMARY` | Default market (usually domestic) |
| `INTERNATIONAL` | Standard international markets |
| `B2B` | Business-to-business markets |
| `SINGLE_COUNTRY` | Market for one country |
| `MULTI_COUNTRY` | Market spanning multiple countries |

## Market Localizable Resource Types

| Type | Description |
|------|-------------|
| `PRODUCT` | Products |
| `PRODUCT_VARIANT` | Product variants |
| `COLLECTION` | Collections |
| `METAFIELD` | Metafields |
| `METAOBJECT` | Metaobjects |

## Currency Settings

Markets can use:
- **Base currency** - The shop's default currency
- **Local currencies** - Show prices in buyer's local currency

```graphql
query GetMarketCurrencySettings($id: ID!) {
  market(id: $id) {
    currencySettings {
      baseCurrency {
        currencyCode
        currencyName
      }
      localCurrencies
    }
  }
}
```

## Web Presence

Configure how the market appears on the storefront:

```graphql
query GetMarketWebPresence($id: ID!) {
  market(id: $id) {
    webPresence {
      domain {
        host
      }
      subfolderSuffix
      defaultLocale
      alternateLocales
      rootUrls {
        locale
        url
      }
    }
  }
}
```

## API Scopes Required

- `read_markets` - Read market configurations
- `write_markets` - Create, update, delete markets
- `read_translations` - Read market localizations
- `write_translations` - Manage market localizations

## Notes

- Each shop has one primary market (usually domestic sales)
- Markets can overlap in regions but buyers are matched to one market
- Market-specific content overrides default translations
- Currency conversion uses Shopify's exchange rates

### references/menus.md

# Shopify Menus

Manage navigation menus for the online store via the GraphQL Admin API.

## Overview

Menus organize navigation links that help customers find collections, products, pages, blogs, and external URLs. Menus support nested items up to three levels deep.

## List Menus

```graphql
query ListMenus($first: Int!) {
  menus(first: $first) {
    nodes {
      id
      title
      handle
      itemsCount {
        count
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Menu

```graphql
query GetMenu($id: ID!) {
  menu(id: $id) {
    id
    title
    handle
    items {
      id
      title
      type
      url
      resourceId
      items {
        id
        title
        type
        url
        items {
          id
          title
          url
        }
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Menu/123" }`

## Create Menu

```graphql
mutation CreateMenu($title: String!, $handle: String!, $items: [MenuItemCreateInput!]!) {
  menuCreate(title: $title, handle: $handle, items: $items) {
    menu {
      id
      title
      handle
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "title": "Main Menu",
  "handle": "main-menu",
  "items": [
    {
      "title": "Home",
      "type": "FRONTPAGE",
      "url": "/"
    },
    {
      "title": "Shop",
      "type": "COLLECTION",
      "resourceId": "gid://shopify/Collection/123"
    },
    {
      "title": "About",
      "type": "PAGE",
      "resourceId": "gid://shopify/Page/456"
    },
    {
      "title": "Contact",
      "type": "HTTP",
      "url": "/pages/contact"
    }
  ]
}
```

## Create Menu with Nested Items

```graphql
mutation CreateMenuWithNesting($title: String!, $handle: String!, $items: [MenuItemCreateInput!]!) {
  menuCreate(title: $title, handle: $handle, items: $items) {
    menu {
      id
      title
      items {
        title
        items {
          title
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "title": "Shop By Category",
  "handle": "shop-categories",
  "items": [
    {
      "title": "Clothing",
      "type": "COLLECTION",
      "resourceId": "gid://shopify/Collection/100",
      "items": [
        {
          "title": "T-Shirts",
          "type": "COLLECTION",
          "resourceId": "gid://shopify/Collection/101"
        },
        {
          "title": "Pants",
          "type": "COLLECTION",
          "resourceId": "gid://shopify/Collection/102"
        },
        {
          "title": "Dresses",
          "type": "COLLECTION",
          "resourceId": "gid://shopify/Collection/103"
        }
      ]
    },
    {
      "title": "Accessories",
      "type": "COLLECTION",
      "resourceId": "gid://shopify/Collection/200",
      "items": [
        {
          "title": "Hats",
          "type": "COLLECTION",
          "resourceId": "gid://shopify/Collection/201"
        },
        {
          "title": "Bags",
          "type": "COLLECTION",
          "resourceId": "gid://shopify/Collection/202"
        }
      ]
    }
  ]
}
```

## Update Menu

```graphql
mutation UpdateMenu($id: ID!, $title: String!, $handle: String, $items: [MenuItemUpdateInput!]!) {
  menuUpdate(id: $id, title: $title, handle: $handle, items: $items) {
    menu {
      id
      title
      handle
      items {
        title
        url
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Menu/123",
  "title": "Main Navigation",
  "items": [
    {
      "title": "Home",
      "type": "FRONTPAGE",
      "url": "/"
    },
    {
      "title": "New Arrivals",
      "type": "COLLECTION",
      "resourceId": "gid://shopify/Collection/789"
    },
    {
      "title": "Sale",
      "type": "COLLECTION",
      "resourceId": "gid://shopify/Collection/999"
    }
  ]
}
```

## Delete Menu

```graphql
mutation DeleteMenu($id: ID!) {
  menuDelete(id: $id) {
    deletedMenuId
    userErrors {
      field
      message
    }
  }
}
```

## Menu Item Types

| Type | Description | Required Field |
|------|-------------|----------------|
| `FRONTPAGE` | Link to homepage | `url: "/"` |
| `COLLECTION` | Link to a collection | `resourceId` |
| `PRODUCT` | Link to a product | `resourceId` |
| `PAGE` | Link to a page | `resourceId` |
| `BLOG` | Link to a blog | `resourceId` |
| `ARTICLE` | Link to an article | `resourceId` |
| `HTTP` | Custom URL (internal) | `url` |
| `SEARCH` | Link to search page | - |
| `CATALOG` | Link to catalog | - |

## Common Menu Handles

| Handle | Description |
|--------|-------------|
| `main-menu` | Primary navigation |
| `footer` | Footer navigation |
| `header` | Header links |

## Footer Menu Example

```json
{
  "title": "Footer",
  "handle": "footer",
  "items": [
    {
      "title": "Quick Links",
      "type": "HTTP",
      "url": "#",
      "items": [
        {
          "title": "Search",
          "type": "SEARCH"
        },
        {
          "title": "About Us",
          "type": "PAGE",
          "resourceId": "gid://shopify/Page/123"
        }
      ]
    },
    {
      "title": "Policies",
      "type": "HTTP",
      "url": "#",
      "items": [
        {
          "title": "Privacy Policy",
          "type": "PAGE",
          "resourceId": "gid://shopify/Page/456"
        },
        {
          "title": "Terms of Service",
          "type": "PAGE",
          "resourceId": "gid://shopify/Page/789"
        }
      ]
    }
  ]
}
```

## API Scopes Required

- `read_online_store_navigation` - Read menus
- `write_online_store_navigation` - Create, update, delete menus

## Notes

- Default menus (`main-menu`, `footer`) cannot have their handles changed
- Maximum nesting depth is 3 levels
- Menu updates replace all items (not partial update)
- Resource IDs must be valid Shopify global IDs
- Use `HTTP` type for relative URLs within the store

### references/metafields.md

# Shopify Metafields & Metaobjects

Manage custom data with metafields and metaobjects via the GraphQL Admin API.

## Overview

- **Metafields**: Custom fields attached to existing resources (products, customers, orders, etc.)
- **Metaobjects**: Standalone custom data structures with their own definitions

## Metafields

### Set Metafields

```graphql
mutation SetMetafields($metafields: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $metafields) {
    metafields {
      id
      namespace
      key
      value
      type
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "metafields": [
    {
      "ownerId": "gid://shopify/Product/123",
      "namespace": "custom",
      "key": "material",
      "value": "100% Cotton",
      "type": "single_line_text_field"
    },
    {
      "ownerId": "gid://shopify/Product/123",
      "namespace": "custom",
      "key": "care_instructions",
      "value": "Machine wash cold, tumble dry low",
      "type": "multi_line_text_field"
    }
  ]
}
```

### Delete Metafields

```graphql
mutation DeleteMetafields($metafields: [MetafieldIdentifierInput!]!) {
  metafieldsDelete(metafields: $metafields) {
    deletedMetafields {
      ownerId
      namespace
      key
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "metafields": [
    {
      "ownerId": "gid://shopify/Product/123",
      "namespace": "custom",
      "key": "material"
    }
  ]
}
```

## Metafield Definitions

### List Definitions

```graphql
query ListMetafieldDefinitions($ownerType: MetafieldOwnerType!, $first: Int!) {
  metafieldDefinitions(ownerType: $ownerType, first: $first) {
    nodes {
      id
      name
      namespace
      key
      type {
        name
      }
      description
      pinnedPosition
    }
  }
}
```
Variables: `{ "ownerType": "PRODUCT", "first": 20 }`

### Create Definition

```graphql
mutation CreateMetafieldDefinition($definition: MetafieldDefinitionInput!) {
  metafieldDefinitionCreate(definition: $definition) {
    createdDefinition {
      id
      name
      namespace
      key
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "definition": {
    "name": "Material",
    "namespace": "custom",
    "key": "material",
    "type": "single_line_text_field",
    "ownerType": "PRODUCT",
    "description": "Product material composition",
    "pin": true
  }
}
```

### Update Definition

```graphql
mutation UpdateMetafieldDefinition($definition: MetafieldDefinitionUpdateInput!) {
  metafieldDefinitionUpdate(definition: $definition) {
    updatedDefinition {
      id
      name
    }
    userErrors {
      field
      message
    }
  }
}
```

### Delete Definition

```graphql
mutation DeleteMetafieldDefinition($id: ID!, $deleteAllAssociatedMetafields: Boolean!) {
  metafieldDefinitionDelete(id: $id, deleteAllAssociatedMetafields: $deleteAllAssociatedMetafields) {
    deletedDefinitionId
    userErrors {
      field
      message
    }
  }
}
```

## Metafield Types

| Type | Example Value |
|------|---------------|
| `single_line_text_field` | `"Hello"` |
| `multi_line_text_field` | `"Line 1\nLine 2"` |
| `number_integer` | `"42"` |
| `number_decimal` | `"19.99"` |
| `boolean` | `"true"` |
| `date` | `"2025-01-15"` |
| `date_time` | `"2025-01-15T10:00:00Z"` |
| `json` | `"{\"key\": \"value\"}"` |
| `color` | `"#FF5733"` |
| `weight` | `"{\"value\": 1.5, \"unit\": \"kg\"}"` |
| `dimension` | `"{\"value\": 10, \"unit\": \"cm\"}"` |
| `volume` | `"{\"value\": 500, \"unit\": \"ml\"}"` |
| `url` | `"https://example.com"` |
| `money` | `"{\"amount\": \"29.99\", \"currency_code\": \"USD\"}"` |
| `rating` | `"{\"value\": \"4.5\", \"scale_min\": \"1\", \"scale_max\": \"5\"}"` |
| `rich_text_field` | `"{\"type\":\"root\",\"children\":[...]}"` |
| `file_reference` | `"gid://shopify/MediaImage/123"` |
| `product_reference` | `"gid://shopify/Product/123"` |
| `collection_reference` | `"gid://shopify/Collection/123"` |
| `page_reference` | `"gid://shopify/Page/123"` |
| `metaobject_reference` | `"gid://shopify/Metaobject/123"` |
| `list.single_line_text_field` | `"[\"Item 1\", \"Item 2\"]"` |

## Metafield Owner Types

| Type | Description |
|------|-------------|
| `PRODUCT` | Products |
| `PRODUCTVARIANT` | Product variants |
| `COLLECTION` | Collections |
| `CUSTOMER` | Customers |
| `ORDER` | Orders |
| `SHOP` | Shop settings |
| `COMPANY` | B2B companies |
| `COMPANYLOCATION` | B2B company locations |
| `DRAFTORDER` | Draft orders |
| `ARTICLE` | Blog articles |
| `BLOG` | Blogs |
| `PAGE` | Pages |
| `LOCATION` | Locations |

## Metaobjects

### List Metaobject Definitions

```graphql
query ListMetaobjectDefinitions($first: Int!) {
  metaobjectDefinitions(first: $first) {
    nodes {
      id
      name
      type
      fieldDefinitions {
        name
        key
        type {
          name
        }
      }
    }
  }
}
```

### Create Metaobject Definition

```graphql
mutation CreateMetaobjectDefinition($definition: MetaobjectDefinitionCreateInput!) {
  metaobjectDefinitionCreate(definition: $definition) {
    metaobjectDefinition {
      id
      name
      type
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "definition": {
    "name": "Store Location",
    "type": "store_location",
    "fieldDefinitions": [
      {
        "name": "Name",
        "key": "name",
        "type": "single_line_text_field",
        "required": true
      },
      {
        "name": "Address",
        "key": "address",
        "type": "multi_line_text_field"
      },
      {
        "name": "Phone",
        "key": "phone",
        "type": "single_line_text_field"
      },
      {
        "name": "Image",
        "key": "image",
        "type": "file_reference"
      }
    ],
    "capabilities": {
      "publishable": {
        "enabled": true
      }
    }
  }
}
```

### List Metaobjects

```graphql
query ListMetaobjects($type: String!, $first: Int!) {
  metaobjects(type: $type, first: $first) {
    nodes {
      id
      handle
      displayName
      fields {
        key
        value
      }
    }
  }
}
```
Variables: `{ "type": "store_location", "first": 10 }`

### Create Metaobject

```graphql
mutation CreateMetaobject($metaobject: MetaobjectCreateInput!) {
  metaobjectCreate(metaobject: $metaobject) {
    metaobject {
      id
      handle
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "metaobject": {
    "type": "store_location",
    "handle": "new-york-store",
    "fields": [
      {
        "key": "name",
        "value": "New York Flagship Store"
      },
      {
        "key": "address",
        "value": "123 Broadway, New York, NY 10001"
      },
      {
        "key": "phone",
        "value": "+1 (212) 555-0100"
      }
    ]
  }
}
```

### Update Metaobject

```graphql
mutation UpdateMetaobject($id: ID!, $metaobject: MetaobjectUpdateInput!) {
  metaobjectUpdate(id: $id, metaobject: $metaobject) {
    metaobject {
      id
      fields {
        key
        value
      }
    }
    userErrors {
      field
      message
    }
  }
}
```

### Upsert Metaobject

```graphql
mutation UpsertMetaobject($handle: MetaobjectHandleInput!, $metaobject: MetaobjectUpsertInput!) {
  metaobjectUpsert(handle: $handle, metaobject: $metaobject) {
    metaobject {
      id
      handle
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "handle": {
    "type": "store_location",
    "handle": "new-york-store"
  },
  "metaobject": {
    "fields": [
      {
        "key": "phone",
        "value": "+1 (212) 555-0200"
      }
    ]
  }
}
```

### Delete Metaobject

```graphql
mutation DeleteMetaobject($id: ID!) {
  metaobjectDelete(id: $id) {
    deletedId
    userErrors {
      field
      message
    }
  }
}
```

### Bulk Delete Metaobjects

```graphql
mutation BulkDeleteMetaobjects($where: MetaobjectBulkDeleteWhereCondition!) {
  metaobjectBulkDelete(where: $where) {
    job {
      id
      done
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "where": {
    "type": "store_location",
    "ids": ["gid://shopify/Metaobject/1", "gid://shopify/Metaobject/2"]
  }
}
```

## API Scopes Required

- `read_metafields` - Read metafields
- `write_metafields` - Create, update, delete metafields
- `read_metaobject_definitions` - Read metaobject definitions
- `write_metaobject_definitions` - Manage metaobject definitions
- `read_metaobjects` - Read metaobjects
- `write_metaobjects` - Create, update, delete metaobjects

## Notes

- Namespace `$app:` is reserved for app-specific metafields
- Metafield values are always strings (even for numbers/booleans)
- Use definitions for validation and admin UI integration
- Metaobjects are useful for structured content like FAQs, team members, store locations
- Maximum 25 metafields per `metafieldsSet` call

### references/orders.md

# Shopify Orders

## List Orders

```graphql
query ListOrders($first: Int!, $after: String, $query: String) {
  orders(first: $first, after: $after, query: $query) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      name
      createdAt
      displayFinancialStatus
      displayFulfillmentStatus
      totalPriceSet {
        shopMoney {
          amount
          currencyCode
        }
      }
      customer {
        id
        displayName
        defaultEmailAddress {
          emailAddress
        }
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

Order query syntax:
- `financial_status:paid` - PENDING, AUTHORIZED, PARTIALLY_PAID, PAID, PARTIALLY_REFUNDED, REFUNDED, VOIDED
- `fulfillment_status:unfulfilled` - UNFULFILLED, PARTIALLY_FULFILLED, FULFILLED
- `created_at:>2024-01-01` - date filters
- `name:#1001` - by order number

## Get Order by ID

```graphql
query GetOrder($id: ID!) {
  order(id: $id) {
    id
    name
    email
    createdAt
    displayFinancialStatus
    displayFulfillmentStatus
    totalPriceSet {
      shopMoney {
        amount
        currencyCode
      }
    }
    subtotalPriceSet {
      shopMoney {
        amount
        currencyCode
      }
    }
    totalShippingPriceSet {
      shopMoney {
        amount
        currencyCode
      }
    }
    totalTaxSet {
      shopMoney {
        amount
        currencyCode
      }
    }
    lineItems(first: 50) {
      nodes {
        id
        title
        quantity
        sku
        originalUnitPriceSet {
          shopMoney {
            amount
            currencyCode
          }
        }
        variant {
          id
          title
        }
      }
    }
    shippingAddress {
      address1
      address2
      city
      province
      country
      zip
      phone
    }
    customer {
      id
      displayName
      email
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Order/123" }`

## Cancel Order

> REQUIRES PERMISSION: Cancelling an order may trigger automatic refunds to the customer and affects inventory if restocking is enabled. This is a significant business operation. Always ask the user for explicit confirmation, show the order details and refund method, and wait for approval before executing this operation.

```graphql
mutation CancelOrder($orderId: ID!, $reason: OrderCancelReason!, $restock: Boolean!, $refundMethod: OrderCancelRefundMethodInput) {
  orderCancel(orderId: $orderId, reason: $reason, restock: $restock, refundMethod: $refundMethod) {
    job {
      id
    }
    orderCancelUserErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "orderId": "gid://shopify/Order/123",
  "reason": "CUSTOMER",
  "restock": true,
  "refundMethod": {
    "originalPaymentMethodsRefund": true
  }
}
```
Reasons: CUSTOMER, FRAUD, INVENTORY, DECLINED, OTHER

Refund options:
- `originalPaymentMethodsRefund: true` - refund to original payment method
- `storeCreditRefund: { fullAmount: true }` - refund as store credit

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `orderCancel` | Cancels order and may trigger automatic refunds to customer | Partial - Order status change is permanent, but new order can be created |

Permission Protocol: Before executing `orderCancel`:
1. Show the order ID, order number, and customer information
2. Display the order total and line items
3. Indicate whether inventory will be restocked
4. Show the refund method (original payment vs store credit)
5. Explain the cancellation reason being used
6. Wait for explicit user confirmation with "yes", "confirm", or "proceed"
7. Warn that refunds cannot be reversed once processed

### references/pages.md

# Shopify Pages

Manage online store pages (About Us, Contact, policies, etc.) via the GraphQL Admin API.

## Overview

Pages are custom content pages displayed on the storefront, separate from products and collections.

## List Pages

```graphql
query ListPages($first: Int!, $after: String, $query: String) {
  pages(first: $first, after: $after, query: $query, sortKey: TITLE) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      title
      handle
      isPublished
      createdAt
      updatedAt
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Page

```graphql
query GetPage($id: ID!) {
  page(id: $id) {
    id
    title
    handle
    body
    isPublished
    publishedAt
    createdAt
    updatedAt
    templateSuffix
    metafields(first: 10) {
      nodes {
        key
        namespace
        value
        type
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Page/123" }`

## Get Pages Count

```graphql
query GetPagesCount {
  pagesCount {
    count
  }
}
```

## Create Page

```graphql
mutation CreatePage($page: PageCreateInput!) {
  pageCreate(page: $page) {
    page {
      id
      title
      handle
      isPublished
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "page": {
    "title": "About Us",
    "handle": "about-us",
    "body": "<h1>About Our Company</h1><p>We are passionate about delivering quality products...</p>",
    "isPublished": true
  }
}
```

## Create Page with Metafields

```graphql
mutation CreatePageWithMetafields($page: PageCreateInput!) {
  pageCreate(page: $page) {
    page {
      id
      title
      metafields(first: 5) {
        nodes {
          key
          value
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "page": {
    "title": "Store Locations",
    "body": "<p>Find a store near you.</p>",
    "isPublished": true,
    "metafields": [
      {
        "namespace": "custom",
        "key": "show_map",
        "value": "true",
        "type": "boolean"
      }
    ]
  }
}
```

## Update Page

```graphql
mutation UpdatePage($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) {
    page {
      id
      title
      body
      isPublished
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Page/123",
  "page": {
    "body": "<h1>About Our Company</h1><p>Updated content with new information...</p>"
  }
}
```

## Publish/Unpublish Page

```graphql
mutation PublishPage($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) {
    page {
      id
      isPublished
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Page/123",
  "page": {
    "isPublished": true
  }
}
```

## Delete Page

```graphql
mutation DeletePage($id: ID!) {
  pageDelete(id: $id) {
    deletedPageId
    userErrors {
      field
      message
    }
  }
}
```

## Search Pages

```graphql
query SearchPages($query: String!) {
  pages(first: 10, query: $query) {
    nodes {
      id
      title
      handle
      isPublished
    }
  }
}
```
Variables: `{ "query": "title:contact OR title:about" }`

## Page Fields

| Field | Type | Description |
|-------|------|-------------|
| `title` | String | Page title |
| `handle` | String | URL handle (e.g., `/pages/about-us`) |
| `body` | HTML | Page content (HTML) |
| `isPublished` | Boolean | Visibility status |
| `publishedAt` | DateTime | Publication timestamp |
| `templateSuffix` | String | Custom template suffix |

## Template Suffixes

Use template suffixes to apply custom page templates:

```json
{
  "page": {
    "title": "Contact Us",
    "body": "<p>Get in touch...</p>",
    "templateSuffix": "contact"
  }
}
```

This uses `page.contact.liquid` template in the theme.

## Search Query Filters

| Filter | Example | Description |
|--------|---------|-------------|
| `title` | `title:about` | Filter by title |
| `created_at` | `created_at:>2024-01-01` | Filter by creation date |
| `updated_at` | `updated_at:>2024-01-01` | Filter by update date |
| `published_status` | `published_status:published` | Filter by publish status |

## API Scopes Required

- `read_content` - Read pages
- `write_content` - Create, update, delete pages

## Common Use Cases

### Policy Pages
```json
{
  "page": {
    "title": "Privacy Policy",
    "handle": "privacy-policy",
    "body": "<h1>Privacy Policy</h1><p>Your privacy is important to us...</p>",
    "isPublished": true
  }
}
```

### FAQ Page
```json
{
  "page": {
    "title": "Frequently Asked Questions",
    "handle": "faq",
    "body": "<h1>FAQ</h1><details><summary>How do I track my order?</summary><p>You can track your order...</p></details>",
    "isPublished": true
  }
}
```

### Contact Page with Custom Template
```json
{
  "page": {
    "title": "Contact Us",
    "handle": "contact",
    "body": "",
    "isPublished": true,
    "templateSuffix": "contact"
  }
}
```

## Notes

- Handles must be unique and URL-safe
- HTML in body is sanitized by Shopify
- Pages are separate from product and collection pages
- Use metafields to store additional structured data

### references/products.md

# Shopify Products & Variants

## Products

### List Products

```graphql
query ListProducts($first: Int!, $after: String) {
  products(first: $first, after: $after) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      title
      status
      vendor
      productType
      createdAt
      updatedAt
    }
  }
}
```
Variables: `{ "first": 10 }`

### Get Product by ID

```graphql
query GetProduct($id: ID!) {
  product(id: $id) {
    id
    title
    descriptionHtml
    status
    vendor
    productType
    tags
    options {
      name
      values
    }
    variants(first: 100) {
      nodes {
        id
        title
        sku
        price
        inventoryQuantity
        selectedOptions {
          name
          value
        }
      }
    }
    images(first: 10) {
      nodes {
        id
        url
        altText
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Product/123" }`

### Search Products

```graphql
query SearchProducts($query: String!, $first: Int!) {
  products(first: $first, query: $query) {
    nodes {
      id
      title
      status
      vendor
    }
  }
}
```
Variables: `{ "query": "title:*shirt*", "first": 10 }`

Search query syntax:
- `title:*keyword*` - title contains keyword
- `status:ACTIVE` - by status (ACTIVE, DRAFT, ARCHIVED)
- `vendor:Nike` - by vendor
- `product_type:Shoes` - by product type
- Combine with `AND`, `OR`: `status:ACTIVE AND vendor:Nike`

### Create Product

```graphql
mutation CreateProduct($product: ProductCreateInput!, $media: [CreateMediaInput!]) {
  productCreate(product: $product, media: $media) {
    product {
      id
      title
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "product": {
    "title": "New Product",
    "descriptionHtml": "<p>Product description</p>",
    "vendor": "My Store",
    "productType": "Clothing",
    "status": "DRAFT",
    "tags": ["new", "featured"]
  }
}
```

### Update Product

> REQUIRES PERMISSION: If changing product status from DRAFT to ACTIVE, this publishes the product and makes it visible to customers. Always ask the user for explicit confirmation before changing status to ACTIVE.

```graphql
mutation UpdateProduct($product: ProductUpdateInput!) {
  productUpdate(product: $product) {
    product {
      id
      title
      status
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "product": {
    "id": "gid://shopify/Product/123",
    "title": "Updated Title",
    "status": "ACTIVE"
  }
}
```

### Delete Product

> REQUIRES PERMISSION: Deleting a product is PERMANENT and removes it from your store completely. All variants, images, and data will be lost and cannot be recovered. Always ask the user for explicit confirmation, show the product title and ID, and wait for approval before executing this operation.

```graphql
mutation DeleteProduct($input: ProductDeleteInput!) {
  productDelete(input: $input) {
    deletedProductId
    userErrors {
      field
      message
    }
  }
}
```
Variables: `{ "input": { "id": "gid://shopify/Product/123" } }`

---

## Product Variants

### Create Variants (Bulk)

```graphql
mutation CreateVariants($productId: ID!, $variants: [ProductVariantsBulkInput!]!) {
  productVariantsBulkCreate(productId: $productId, variants: $variants) {
    productVariants {
      id
      title
      sku
      price
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "productId": "gid://shopify/Product/123",
  "variants": [
    {
      "barcode": "1234567890",
      "price": "29.99",
      "optionValues": [
        { "optionName": "Size", "name": "Small" },
        { "optionName": "Color", "name": "Blue" }
      ],
      "inventoryItem": {
        "sku": "SKU-001"
      }
    }
  ]
}
```

### Update Variants (Bulk)

```graphql
mutation UpdateVariants($productId: ID!, $variants: [ProductVariantsBulkInput!]!) {
  productVariantsBulkUpdate(productId: $productId, variants: $variants) {
    productVariants {
      id
      price
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "productId": "gid://shopify/Product/123",
  "variants": [
    {
      "id": "gid://shopify/ProductVariant/456",
      "price": "34.99"
    }
  ]
}
```

### Delete Variants (Bulk)

> REQUIRES PERMISSION: Bulk deleting product variants is PERMANENT and cannot be undone. All variant data will be lost. Always ask the user for explicit confirmation, list the variants to be deleted, and wait for approval before executing this operation.

```graphql
mutation DeleteVariants($productId: ID!, $variantsIds: [ID!]!) {
  productVariantsBulkDelete(productId: $productId, variantsIds: $variantsIds) {
    product {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "productId": "gid://shopify/Product/123",
  "variantsIds": ["gid://shopify/ProductVariant/456"]
}
```

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `productUpdate` (status: ACTIVE) | Publishes product and makes it visible to customers | Yes (can set back to DRAFT) |
| `productDelete` | Permanently deletes product and all variants | No - IRREVERSIBLE |
| `productVariantsBulkDelete` | Permanently deletes multiple variants at once | No - IRREVERSIBLE |

Permission Protocol: 
- For status changes to ACTIVE: Show product title and confirm publication
- For deletions: Show product/variant details, emphasize permanence, wait for explicit "yes", "confirm", or "proceed"

### references/refunds.md

# Shopify Refunds

Process refunds for orders via the GraphQL Admin API.

## Overview

Refunds return money to customers for returned items, cancelled orders, or service issues. Refunds can include restocking items and refunding shipping.

## Get Refund

```graphql
query GetRefund($id: ID!) {
  refund(id: $id) {
    id
    createdAt
    note
    totalRefundedSet {
      shopMoney {
        amount
        currencyCode
      }
    }
    refundLineItems(first: 20) {
      nodes {
        lineItem {
          title
          sku
        }
        quantity
        restockType
        subtotalSet {
          shopMoney {
            amount
          }
        }
      }
    }
    transactions(first: 5) {
      nodes {
        id
        kind
        status
        amountSet {
          shopMoney {
            amount
          }
        }
        gateway
      }
    }
    order {
      id
      name
    }
  }
}
```
Variables: `{ "id": "gid://shopify/Refund/123" }`

## List Refunds on Order

```graphql
query GetOrderRefunds($orderId: ID!) {
  order(id: $orderId) {
    id
    name
    refunds(first: 10) {
      id
      createdAt
      totalRefundedSet {
        shopMoney {
          amount
          currencyCode
        }
      }
      refundLineItems(first: 10) {
        nodes {
          lineItem {
            title
          }
          quantity
        }
      }
    }
  }
}
```

## Create Refund

> REQUIRES PERMISSION: Creating a refund is a PERMANENT financial transaction that returns money to the customer and CANNOT BE UNDONE. Always ask the user for explicit confirmation, show the refund amount and items, and wait for approval before executing this operation.

```graphql
mutation CreateRefund($input: RefundInput!) {
  refundCreate(input: $input) {
    refund {
      id
      totalRefundedSet {
        shopMoney {
          amount
          currencyCode
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "orderId": "gid://shopify/Order/123",
    "refundLineItems": [
      {
        "lineItemId": "gid://shopify/LineItem/456",
        "quantity": 1,
        "restockType": "RETURN"
      }
    ],
    "notify": true,
    "note": "Customer returned item - wrong size"
  }
}
```

## Create Full Refund

```graphql
mutation CreateFullRefund($input: RefundInput!) {
  refundCreate(input: $input) {
    refund {
      id
      totalRefundedSet {
        shopMoney {
          amount
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "orderId": "gid://shopify/Order/123",
    "refundLineItems": [
      {
        "lineItemId": "gid://shopify/LineItem/456",
        "quantity": 2,
        "restockType": "RETURN"
      },
      {
        "lineItemId": "gid://shopify/LineItem/789",
        "quantity": 1,
        "restockType": "RETURN"
      }
    ],
    "shipping": {
      "fullRefund": true
    },
    "notify": true
  }
}
```

## Refund Shipping Only

```graphql
mutation RefundShipping($input: RefundInput!) {
  refundCreate(input: $input) {
    refund {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "orderId": "gid://shopify/Order/123",
    "shipping": {
      "amount": {
        "amount": "9.99",
        "currencyCode": "USD"
      }
    },
    "note": "Shipping refund - delayed delivery"
  }
}
```

## Refund Without Restock

For items not being returned:

```graphql
mutation RefundNoRestock($input: RefundInput!) {
  refundCreate(input: $input) {
    refund {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "orderId": "gid://shopify/Order/123",
    "refundLineItems": [
      {
        "lineItemId": "gid://shopify/LineItem/456",
        "quantity": 1,
        "restockType": "NO_RESTOCK"
      }
    ],
    "note": "Item damaged - no return required"
  }
}
```

## Refund Duties

```graphql
mutation RefundDuties($input: RefundInput!) {
  refundCreate(input: $input) {
    refund {
      id
      totalRefundedSet {
        shopMoney {
          amount
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "orderId": "gid://shopify/Order/123",
    "refundDuties": [
      {
        "dutyId": "gid://shopify/Duty/456",
        "refundType": "FULL"
      }
    ]
  }
}
```

## Calculate Suggested Refund

Before creating a refund, calculate the suggested amounts:

```graphql
mutation CalculateSuggestedRefund($input: SuggestedRefundInput!) {
  suggestedRefund(input: $input) {
    suggestedTransactions {
      kind
      amount
      gateway
    }
    subtotalSet {
      shopMoney {
        amount
      }
    }
    totalTaxSet {
      shopMoney {
        amount
      }
    }
    totalCartDiscountAmountSet {
      shopMoney {
        amount
      }
    }
    refundLineItems {
      lineItem {
        title
      }
      quantity
      subtotalSet {
        shopMoney {
          amount
        }
      }
    }
  }
}
```
Variables:
```json
{
  "input": {
    "orderId": "gid://shopify/Order/123",
    "refundLineItems": [
      {
        "lineItemId": "gid://shopify/LineItem/456",
        "quantity": 1
      }
    ],
    "refundShipping": true
  }
}
```

## Restock Types

| Type | Description |
|------|-------------|
| `RETURN` | Item returned, add back to inventory |
| `CANCEL` | Item cancelled, add back to inventory |
| `NO_RESTOCK` | Don't add back to inventory |
| `LEGACY_RESTOCK` | Legacy restock behavior |

## Refund Transaction Kinds

| Kind | Description |
|------|-------------|
| `REFUND` | Money returned to customer |
| `VOID` | Authorization voided |
| `CHANGE` | Refund as store credit |

## Transaction Status

| Status | Description |
|--------|-------------|
| `SUCCESS` | Refund processed |
| `PENDING` | Processing |
| `FAILURE` | Refund failed |
| `ERROR` | Error occurred |

## Duty Refund Types

| Type | Description |
|------|-------------|
| `FULL` | Full duty refund |
| `PROPORTIONAL` | Proportional to items |

## API Scopes Required

- `read_orders` - Read order and refund information
- `write_orders` - Create refunds

## Best Practices

1. **Calculate first** - Use `suggestedRefund` before creating
2. **Notify customers** - Set `notify: true` for email confirmation
3. **Add notes** - Document refund reasons
4. **Choose restock type** - Match business logic (return vs damage)
5. **Handle partial refunds** - Refund specific quantities

## Notes

- Refunds are final and cannot be undone
- Multiple refunds can be issued for one order
- Restocking automatically adjusts inventory
- Shipping can be refunded separately from items
- Duties are refunded separately for international orders

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `refundCreate` | Permanently refunds money to customer (financial transaction) | No - IRREVERSIBLE |
| `suggestedRefund` | Calculates refund amounts (read-only, safe) | N/A - Read-only |

Permission Protocol: Before executing `refundCreate`:
1. Show the order ID and customer information
2. List all items being refunded with quantities and amounts
3. Show total refund amount including shipping and taxes
4. Indicate whether inventory will be restocked
5. Wait for explicit user confirmation with "yes", "confirm", or "proceed"
6. Emphasize that this action CANNOT be undone

### references/segments.md

# Shopify Customer Segments

Create and manage customer segments for targeted marketing using the GraphQL Admin API.

## Overview

Customer segments are dynamic groups defined by ShopifyQL queries. Segments automatically update as customers meet or no longer meet the defined criteria.

## List Segments

```graphql
query ListSegments($first: Int!, $after: String) {
  segments(first: $first, after: $after, sortKey: CREATION_DATE, reverse: true) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      id
      name
      query
      creationDate
      lastEditDate
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Segment

```graphql
query GetSegment($id: ID!) {
  segment(id: $id) {
    id
    name
    query
    creationDate
    lastEditDate
  }
}
```
Variables: `{ "id": "gid://shopify/Segment/123" }`

## Get Segment Count

```graphql
query GetSegmentsCount {
  segmentsCount {
    count
  }
}
```

## Create Segment

```graphql
mutation CreateSegment($name: String!, $query: String!) {
  segmentCreate(name: $name, query: $query) {
    segment {
      id
      name
      query
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "name": "VIP Customers",
  "query": "amount_spent > 500"
}
```

## Update Segment

```graphql
mutation UpdateSegment($id: ID!, $name: String, $query: String) {
  segmentUpdate(id: $id, name: $name, query: $query) {
    segment {
      id
      name
      query
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/Segment/123",
  "name": "Premium VIP Customers",
  "query": "amount_spent > 1000"
}
```

## Delete Segment

```graphql
mutation DeleteSegment($id: ID!) {
  segmentDelete(id: $id) {
    deletedSegmentId
    userErrors {
      field
      message
    }
  }
}
```

## Get Segment Members

```graphql
query GetSegmentMembers($segmentId: ID!, $first: Int!, $after: String) {
  customerSegmentMembers(segmentId: $segmentId, first: $first, after: $after) {
    pageInfo {
      hasNextPage
      endCursor
    }
    totalCount
    nodes {
      id
      firstName
      lastName
      defaultEmailAddress {
        emailAddress
      }
      amountSpent {
        amount
        currencyCode
      }
      numberOfOrders
    }
  }
}
```
Variables:
```json
{
  "segmentId": "gid://shopify/Segment/123",
  "first": 25
}
```

## Check Customer Segment Membership

```graphql
query CheckSegmentMembership($customerId: ID!, $segmentIds: [ID!]!) {
  customerSegmentMembership(customerId: $customerId, segmentIds: $segmentIds) {
    memberships {
      segmentId
      isMember
    }
  }
}
```
Variables:
```json
{
  "customerId": "gid://shopify/Customer/123",
  "segmentIds": ["gid://shopify/Segment/456", "gid://shopify/Segment/789"]
}
```

## Get Segment Filters

```graphql
query GetSegmentFilters($first: Int!) {
  segmentFilters(first: $first) {
    nodes {
      localizedName
      queryName
    }
  }
}
```

## Segment Filter Suggestions

```graphql
query GetFilterSuggestions($search: String!, $first: Int!) {
  segmentFilterSuggestions(search: $search, first: $first) {
    nodes {
      localizedName
      queryName
    }
  }
}
```
Variables: `{ "search": "order", "first": 10 }`

## Segment Value Suggestions

Get suggested values for a specific filter:

```graphql
query GetValueSuggestions($search: String!, $filterQueryName: String!) {
  segmentValueSuggestions(search: $search, filterQueryName: $filterQueryName, first: 10) {
    nodes {
      value
      localizedValue
    }
  }
}
```
Variables:
```json
{
  "search": "new",
  "filterQueryName": "customer_tags"
}
```

## Common Segment Query Examples

### By Spend Amount
```
amount_spent > 500
amount_spent >= 100 AND amount_spent < 500
```

### By Order Count
```
number_of_orders >= 3
number_of_orders = 0
```

### By Customer Tags
```
customer_tags CONTAINS 'vip'
customer_tags CONTAINS 'wholesale'
```

### By Location
```
customer_cities CONTAINS 'New York'
customer_countries CONTAINS 'US'
```

### By Email Subscription
```
email_subscription_status = 'SUBSCRIBED'
```

### By Product Purchased
```
products_purchased(id: 123)
products_purchased(tag: 'summer')
```

### By Date
```
customer_added_date > 2024-01-01
last_order_date > -30d
```

### Combined Conditions
```
amount_spent > 200 AND number_of_orders >= 2 AND email_subscription_status = 'SUBSCRIBED'
```

## Create Segment Members Query (Async)

For large segments, use async queries:

```graphql
mutation CreateSegmentMembersQuery($input: CustomerSegmentMembersQueryInput!) {
  customerSegmentMembersQueryCreate(input: $input) {
    customerSegmentMembersQuery {
      id
      done
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "input": {
    "segmentId": "gid://shopify/Segment/123"
  }
}
```

Then poll for results:

```graphql
query GetSegmentMembersQuery($id: ID!) {
  customerSegmentMembersQuery(id: $id) {
    id
    done
  }
}
```

## API Scopes Required

- `read_customers` - Read segments and members
- `write_customers` - Create, update, delete segments

## Notes

- Segment queries use [ShopifyQL syntax](https://shopify.dev/docs/api/shopifyql/segment-query-language-reference)
- Segments update dynamically as customer data changes
- Maximum page size for segment members is 1000
- Use segments with discounts via the `context.customerSegments` field

### references/shipping.md

# Shopify Shipping & Delivery

Manage delivery profiles, shipping zones, and rates via the GraphQL Admin API.

## Overview

Delivery profiles define shipping settings for products, including zones, rates, and fulfillment locations.

## List Delivery Profiles

```graphql
query ListDeliveryProfiles($first: Int!) {
  deliveryProfiles(first: $first) {
    nodes {
      id
      name
      default
      profileLocationGroups {
        locationGroup {
          id
          locations(first: 5) {
            nodes {
              name
            }
          }
        }
        locationGroupZones(first: 10) {
          nodes {
            zone {
              id
              name
              countries {
                code {
                  countryCode
                }
                provinces {
                  code
                  name
                }
              }
            }
            methodDefinitions(first: 5) {
              nodes {
                id
                name
                active
                rateProvider {
                  ... on DeliveryRateDefinition {
                    price {
                      amount
                      currencyCode
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

## Get Delivery Profile

```graphql
query GetDeliveryProfile($id: ID!) {
  deliveryProfile(id: $id) {
    id
    name
    default
    profileItems(first: 20) {
      nodes {
        product {
          id
          title
        }
        variants(first: 5) {
          nodes {
            id
            title
          }
        }
      }
    }
    profileLocationGroups {
      locationGroup {
        locations(first: 10) {
          nodes {
            id
            name
          }
        }
      }
      locationGroupZones(first: 10) {
        nodes {
          zone {
            name
          }
          methodDefinitions(first: 5) {
            nodes {
              name
              active
            }
          }
        }
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/DeliveryProfile/123" }`

## Create Delivery Profile

```graphql
mutation CreateDeliveryProfile($profile: DeliveryProfileInput!) {
  deliveryProfileCreate(profile: $profile) {
    profile {
      id
      name
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "profile": {
    "name": "Heavy Items",
    "locationGroupsToCreate": [
      {
        "locations": ["gid://shopify/Location/123"],
        "zonesToCreate": [
          {
            "name": "Domestic",
            "countries": [
              {
                "code": "US",
                "includeAllProvinces": true
              }
            ],
            "methodDefinitionsToCreate": [
              {
                "name": "Standard Shipping",
                "active": true,
                "rateDefinition": {
                  "price": {
                    "amount": "9.99",
                    "currencyCode": "USD"
                  }
                }
              },
              {
                "name": "Express Shipping",
                "active": true,
                "rateDefinition": {
                  "price": {
                    "amount": "19.99",
                    "currencyCode": "USD"
                  }
                }
              }
            ]
          }
        ]
      }
    ],
    "variantsToAssociate": [
      "gid://shopify/ProductVariant/456",
      "gid://shopify/ProductVariant/789"
    ]
  }
}
```

## Update Delivery Profile

```graphql
mutation UpdateDeliveryProfile($id: ID!, $profile: DeliveryProfileInput!) {
  deliveryProfileUpdate(id: $id, profile: $profile) {
    profile {
      id
      name
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/DeliveryProfile/123",
  "profile": {
    "name": "Heavy Items - Updated",
    "locationGroupsToUpdate": [
      {
        "id": "gid://shopify/DeliveryLocationGroup/456",
        "zonesToCreate": [
          {
            "name": "Canada",
            "countries": [
              {
                "code": "CA",
                "includeAllProvinces": true
              }
            ],
            "methodDefinitionsToCreate": [
              {
                "name": "Canada Standard",
                "active": true,
                "rateDefinition": {
                  "price": {
                    "amount": "14.99",
                    "currencyCode": "USD"
                  }
                }
              }
            ]
          }
        ]
      }
    ]
  }
}
```

## Delete Delivery Profile

```graphql
mutation DeleteDeliveryProfile($id: ID!) {
  deliveryProfileRemove(id: $id) {
    job {
      id
      done
    }
    userErrors {
      field
      message
    }
  }
}
```

## Add Products to Profile

```graphql
mutation AddProductsToProfile($id: ID!, $profile: DeliveryProfileInput!) {
  deliveryProfileUpdate(id: $id, profile: $profile) {
    profile {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/DeliveryProfile/123",
  "profile": {
    "variantsToAssociate": [
      "gid://shopify/ProductVariant/111",
      "gid://shopify/ProductVariant/222"
    ]
  }
}
```

## Remove Products from Profile

```graphql
mutation RemoveProductsFromProfile($id: ID!, $profile: DeliveryProfileInput!) {
  deliveryProfileUpdate(id: $id, profile: $profile) {
    profile {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/DeliveryProfile/123",
  "profile": {
    "variantsToDissociate": [
      "gid://shopify/ProductVariant/111"
    ]
  }
}
```

## Rate Types

### Flat Rate
```json
{
  "rateDefinition": {
    "price": {
      "amount": "9.99",
      "currencyCode": "USD"
    }
  }
}
```

### Weight-Based Rate
```json
{
  "weightConditionsToCreate": [
    {
      "criteria": {
        "unit": "KILOGRAMS",
        "value": 5.0
      },
      "operator": "LESS_THAN_OR_EQUAL_TO"
    }
  ],
  "rateDefinition": {
    "price": {
      "amount": "9.99",
      "currencyCode": "USD"
    }
  }
}
```

### Price-Based Rate
```json
{
  "priceConditionsToCreate": [
    {
      "criteria": {
        "amount": "50.00",
        "currencyCode": "USD"
      },
      "operator": "GREATER_THAN_OR_EQUAL_TO"
    }
  ],
  "rateDefinition": {
    "price": {
      "amount": "0.00",
      "currencyCode": "USD"
    }
  }
}
```

## Delivery Zone Structure

| Component | Description |
|-----------|-------------|
| **Profile** | Top-level shipping configuration |
| **Location Group** | Group of fulfillment locations |
| **Zone** | Geographic region (countries/provinces) |
| **Method Definition** | Shipping option with rate |

## Country Code Examples

| Code | Country |
|------|---------|
| `US` | United States |
| `CA` | Canada |
| `GB` | United Kingdom |
| `AU` | Australia |
| `DE` | Germany |
| `FR` | France |

## Condition Operators

| Operator | Description |
|----------|-------------|
| `GREATER_THAN` | > value |
| `GREATER_THAN_OR_EQUAL_TO` | >= value |
| `LESS_THAN` | < value |
| `LESS_THAN_OR_EQUAL_TO` | <= value |
| `BETWEEN` | Between two values |

## API Scopes Required

- `read_shipping` - Read delivery profiles
- `write_shipping` - Create, update, delete delivery profiles

## Notes

- Default profile applies to products not in other profiles
- Products can only belong to one delivery profile
- Zones define geographic areas for shipping
- Rates can be flat, weight-based, or price-based
- Multiple locations can share the same zone configuration
- Carrier-calculated rates require additional setup

### references/shop.md

# Shopify Shop

Query shop information and settings via the GraphQL Admin API.

## Overview

The Shop object contains core store settings, features, billing information, and configuration details.

## Get Shop Information

```graphql
query GetShop {
  shop {
    id
    name
    email
    myshopifyDomain
    primaryDomain {
      host
      sslEnabled
    }
    contactEmail
    description
    currencyCode
    currencyFormats {
      moneyFormat
      moneyWithCurrencyFormat
    }
    weightUnit
    unitSystem
    timezoneAbbreviation
    ianaTimezone
    createdAt
    plan {
      displayName
      partnerDevelopment
      shopifyPlus
    }
  }
}
```

## Get Shop Address

```graphql
query GetShopAddress {
  shop {
    billingAddress {
      address1
      address2
      city
      province
      provinceCode
      country
      countryCodeV2
      zip
      phone
      company
    }
  }
}
```

## Get Shop Features

```graphql
query GetShopFeatures {
  shop {
    features {
      branding {
        shopifyBranding
      }
      storefront {
        internationalPriceOverrides
        internationalPriceRules
      }
      internationalDomains {
        enabled
      }
    }
  }
}
```

## Get Shop Locales

```graphql
query GetShopLocales {
  shopLocales(published: true) {
    locale
    name
    primary
    published
  }
}
```

## Get All Locales (Including Unpublished)

```graphql
query GetAllShopLocales {
  shopLocales(published: false) {
    locale
    name
    primary
    published
  }
}
```

## Get Shop Billing Preferences

```graphql
query GetBillingPreferences {
  shopBillingPreferences {
    currency {
      currencyCode
      currencyName
    }
  }
}
```

## Get Shopify Payments Account

```graphql
query GetPaymentsAccount {
  shopifyPaymentsAccount {
    activated
    balance {
      amount
      currencyCode
    }
    country
    defaultCurrency
    payoutSchedule {
      interval
    }
  }
}
```

## Get Available API Versions

```graphql
query GetApiVersions {
  publicApiVersions {
    handle
    displayName
    supported
  }
}
```

## Execute ShopifyQL Query

```graphql
query RunShopifyQL($query: String!) {
  shopifyqlQuery(query: $query) {
    ... on TableResponse {
      tableData {
        columns {
          name
          dataType
          displayName
        }
        rowData
      }
    }
    ... on PolarisVizResponse {
      data
    }
    parseErrors {
      message
    }
  }
}
```
Variables:
```json
{
  "query": "FROM orders SHOW sum(total_sales) AS total_revenue SINCE -30d UNTIL today"
}
```

## Common ShopifyQL Queries

### Sales Summary
```
FROM orders
SHOW sum(total_sales) AS revenue, count() AS order_count
SINCE -30d UNTIL today
```

### Top Products
```
FROM products
SHOW sum(quantity) AS units_sold
GROUP BY product_title
ORDER BY units_sold DESC
LIMIT 10
SINCE -30d
```

### Sales by Region
```
FROM orders
SHOW sum(total_sales) AS revenue
GROUP BY billing_country
ORDER BY revenue DESC
SINCE -30d
```

### Daily Sales Trend
```
FROM orders
SHOW sum(total_sales) AS daily_revenue
GROUP BY day
SINCE -30d UNTIL today
```

## Get Shop Functions

```graphql
query GetShopFunctions($first: Int!) {
  shopifyFunctions(first: $first) {
    nodes {
      id
      title
      apiType
      apiVersion
      app {
        title
      }
    }
  }
}
```
Variables: `{ "first": 20 }`

## Get Specific Function

```graphql
query GetFunction($id: String!) {
  shopifyFunction(id: $id) {
    id
    title
    apiType
    apiVersion
    description
    app {
      title
    }
  }
}
```

## Shop Settings Fields

| Field | Description |
|-------|-------------|
| `name` | Store name |
| `email` | Store email |
| `myshopifyDomain` | *.myshopify.com domain |
| `primaryDomain` | Custom domain if set |
| `currencyCode` | Store currency |
| `weightUnit` | Weight unit (KILOGRAMS, POUNDS, etc.) |
| `unitSystem` | METRIC or IMPERIAL |
| `ianaTimezone` | Timezone (e.g., America/New_York) |

## Plan Information

| Field | Description |
|-------|-------------|
| `displayName` | Plan name (Basic, Shopify, Advanced, Plus) |
| `partnerDevelopment` | Is development store |
| `shopifyPlus` | Is Shopify Plus |

## Weight Units

| Unit | Description |
|------|-------------|
| `KILOGRAMS` | Kilograms |
| `GRAMS` | Grams |
| `POUNDS` | Pounds |
| `OUNCES` | Ounces |

## Currency Formats

| Field | Example |
|-------|---------|
| `moneyFormat` | `${{amount}}` |
| `moneyWithCurrencyFormat` | `${{amount}} USD` |

## API Scopes Required

- No specific scope needed for basic shop info
- `read_shopify_payments_accounts` - For payments account info
- `read_locales` - For locale information

## Notes

- Shop info is read-only through GraphQL
- Use REST API for some shop settings updates
- ShopifyQL is for analytics queries
- Functions require apps with function capabilities
- Domain and billing changes are done through admin UI

### references/subscriptions.md

# Shopify Subscriptions

Manage subscription contracts and billing via the GraphQL Admin API.

## Overview

Subscriptions enable recurring orders for products. Subscription contracts define the billing schedule, products, and delivery details.

## List Subscription Contracts

```graphql
query ListSubscriptionContracts($first: Int!, $query: String) {
  subscriptionContracts(first: $first, query: $query, sortKey: CREATED_AT, reverse: true) {
    nodes {
      id
      status
      createdAt
      nextBillingDate
      customer {
        displayName
        defaultEmailAddress {
          emailAddress
        }
      }
      deliveryPolicy {
        interval
        intervalCount
      }
      billingPolicy {
        interval
        intervalCount
      }
      lines(first: 5) {
        nodes {
          title
          quantity
          currentPrice {
            amount
            currencyCode
          }
        }
      }
    }
  }
}
```
Variables: `{ "first": 10 }`

## Get Subscription Contract

```graphql
query GetSubscriptionContract($id: ID!) {
  subscriptionContract(id: $id) {
    id
    status
    createdAt
    updatedAt
    nextBillingDate
    customer {
      id
      displayName
    }
    customerPaymentMethod {
      id
      instrument {
        ... on CustomerCreditCard {
          brand
          lastDigits
          expiryMonth
          expiryYear
        }
      }
    }
    deliveryPolicy {
      interval
      intervalCount
    }
    billingPolicy {
      interval
      intervalCount
      minCycles
      maxCycles
    }
    deliveryPrice {
      amount
      currencyCode
    }
    lines(first: 10) {
      nodes {
        id
        title
        variantId
        quantity
        currentPrice {
          amount
          currencyCode
        }
        sellingPlanId
        sellingPlanName
      }
    }
    orders(first: 5) {
      nodes {
        id
        name
        createdAt
      }
    }
  }
}
```
Variables: `{ "id": "gid://shopify/SubscriptionContract/123" }`

## Get Billing Cycles

```graphql
query GetBillingCycles($contractId: ID!, $first: Int!) {
  subscriptionBillingCycles(contractId: $contractId, first: $first) {
    nodes {
      cycleIndex
      cycleStartAt
      cycleEndAt
      status
      skipped
      billingAttemptExpectedDate
    }
  }
}
```
Variables: `{ "contractId": "gid://shopify/SubscriptionContract/123", "first": 12 }`

## Get Specific Billing Cycle

```graphql
query GetBillingCycle($billingCycleInput: SubscriptionBillingCycleInput!) {
  subscriptionBillingCycle(billingCycleInput: $billingCycleInput) {
    cycleIndex
    cycleStartAt
    cycleEndAt
    status
    skipped
    billingAttemptExpectedDate
    sourceContract {
      id
    }
  }
}
```
Variables:
```json
{
  "billingCycleInput": {
    "contractId": "gid://shopify/SubscriptionContract/123",
    "selector": {
      "index": 3
    }
  }
}
```

## List Billing Attempts

```graphql
query ListBillingAttempts($first: Int!) {
  subscriptionBillingAttempts(first: $first, sortKey: CREATED_AT, reverse: true) {
    nodes {
      id
      createdAt
      ready
      errorMessage
      subscriptionContract {
        id
      }
      order {
        id
        name
      }
    }
  }
}
```

## Create Subscription Draft

```graphql
mutation CreateSubscriptionDraft($input: SubscriptionDraftInput!) {
  subscriptionDraftCreate(input: $input) {
    draft {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```

## Update Subscription Draft

```graphql
mutation UpdateSubscriptionDraft($draftId: ID!, $input: SubscriptionDraftInput!) {
  subscriptionDraftUpdate(draftId: $draftId, input: $input) {
    draft {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "draftId": "gid://shopify/SubscriptionDraft/123",
  "input": {
    "deliveryPolicy": {
      "interval": "MONTH",
      "intervalCount": 2
    }
  }
}
```

## Add Line to Draft

```graphql
mutation AddLineToDraft($draftId: ID!, $input: SubscriptionLineInput!) {
  subscriptionDraftLineAdd(draftId: $draftId, input: $input) {
    draft {
      id
      lines(first: 10) {
        nodes {
          title
          quantity
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "draftId": "gid://shopify/SubscriptionDraft/123",
  "input": {
    "productVariantId": "gid://shopify/ProductVariant/456",
    "quantity": 1,
    "currentPrice": {
      "amount": "29.99",
      "currencyCode": "USD"
    }
  }
}
```

## Commit Draft (Activate)

```graphql
mutation CommitSubscriptionDraft($draftId: ID!) {
  subscriptionDraftCommit(draftId: $draftId) {
    contract {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Pause Subscription

```graphql
mutation PauseSubscription($subscriptionContractId: ID!) {
  subscriptionContractPause(subscriptionContractId: $subscriptionContractId) {
    contract {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Resume Subscription

```graphql
mutation ActivateSubscription($subscriptionContractId: ID!) {
  subscriptionContractActivate(subscriptionContractId: $subscriptionContractId) {
    contract {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Cancel Subscription

```graphql
mutation CancelSubscription($subscriptionContractId: ID!) {
  subscriptionContractCancel(subscriptionContractId: $subscriptionContractId) {
    contract {
      id
      status
    }
    userErrors {
      field
      message
    }
  }
}
```

## Skip Billing Cycle

```graphql
mutation SkipBillingCycle($billingCycleInput: SubscriptionBillingCycleInput!) {
  subscriptionBillingCycleSkip(billingCycleInput: $billingCycleInput) {
    billingCycle {
      cycleIndex
      skipped
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "billingCycleInput": {
    "contractId": "gid://shopify/SubscriptionContract/123",
    "selector": {
      "index": 5
    }
  }
}
```

## Contract Status

| Status | Description |
|--------|-------------|
| `ACTIVE` | Subscription is active |
| `PAUSED` | Temporarily paused |
| `CANCELLED` | Permanently cancelled |
| `EXPIRED` | Reached max cycles |
| `FAILED` | Billing failed |

## Billing/Delivery Intervals

| Interval | Description |
|----------|-------------|
| `DAY` | Daily |
| `WEEK` | Weekly |
| `MONTH` | Monthly |
| `YEAR` | Yearly |

## Billing Cycle Status

| Status | Description |
|--------|-------------|
| `UNBILLED` | Not yet billed |
| `BILLED` | Successfully billed |
| `SKIPPED` | Skipped by customer/merchant |

## Add Discount to Draft

```graphql
mutation AddDiscountToDraft($draftId: ID!, $input: SubscriptionManualDiscountInput!) {
  subscriptionDraftDiscountAdd(draftId: $draftId, input: $input) {
    draft {
      id
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "draftId": "gid://shopify/SubscriptionDraft/123",
  "input": {
    "title": "Loyalty Discount",
    "value": {
      "percentage": 10
    },
    "recurringCycleLimit": 3
  }
}
```

## API Scopes Required

- `read_own_subscription_contracts` - Read contracts
- `write_own_subscription_contracts` - Manage contracts
- `read_customer_payment_methods` - Read payment methods

## Notes

- Subscriptions require selling plans on products
- Billing attempts are processed automatically
- Customers can manage subscriptions via customer portal
- Failed billing triggers retry logic
- Drafts must be committed to create/update contracts
- Skipped cycles don't charge the customer

### references/translations.md

# Shopify Translations

Manage translations for products, collections, pages, and other resources via the GraphQL Admin API.

## Overview

Shopify supports translating content into multiple locales. Each translatable field has a `digest` value used to register translations.

## Get Translatable Resource

```graphql
query GetTranslatableResource($resourceId: ID!) {
  translatableResource(resourceId: $resourceId) {
    resourceId
    translatableContent {
      key
      value
      digest
      locale
    }
    translations(locale: "fr") {
      key
      value
      locale
      outdated
    }
  }
}
```
Variables: `{ "resourceId": "gid://shopify/Product/123" }`

## List Translatable Resources

```graphql
query ListTranslatableResources($resourceType: TranslatableResourceType!, $first: Int!) {
  translatableResources(resourceType: $resourceType, first: $first) {
    nodes {
      resourceId
      translatableContent {
        key
        value
        digest
      }
    }
  }
}
```
Variables: `{ "resourceType": "PRODUCT", "first": 10 }`

## Get Resources by IDs

```graphql
query GetTranslatableResourcesByIds($resourceIds: [ID!]!, $first: Int!) {
  translatableResourcesByIds(resourceIds: $resourceIds, first: $first) {
    nodes {
      resourceId
      translatableContent {
        key
        value
        digest
      }
      translations(locale: "es") {
        key
        value
        outdated
      }
    }
  }
}
```
Variables:
```json
{
  "resourceIds": ["gid://shopify/Product/123", "gid://shopify/Product/456"],
  "first": 10
}
```

## Register Translations

```graphql
mutation RegisterTranslations($resourceId: ID!, $translations: [TranslationInput!]!) {
  translationsRegister(resourceId: $resourceId, translations: $translations) {
    translations {
      key
      value
      locale
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "resourceId": "gid://shopify/Product/123",
  "translations": [
    {
      "key": "title",
      "value": "Chandail d'été",
      "locale": "fr",
      "translatableContentDigest": "abc123digest"
    },
    {
      "key": "body_html",
      "value": "<p>Un chandail léger parfait pour l'été.</p>",
      "locale": "fr",
      "translatableContentDigest": "def456digest"
    }
  ]
}
```

## Register Market-Specific Translations

```graphql
mutation RegisterMarketTranslations($resourceId: ID!, $translations: [TranslationInput!]!) {
  translationsRegister(resourceId: $resourceId, translations: $translations) {
    translations {
      key
      value
      locale
      market {
        id
        name
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "resourceId": "gid://shopify/Product/123",
  "translations": [
    {
      "key": "title",
      "value": "Summer Jumper",
      "locale": "en-GB",
      "translatableContentDigest": "abc123digest",
      "marketId": "gid://shopify/Market/456"
    }
  ]
}
```

## Remove Translations

```graphql
mutation RemoveTranslations($resourceId: ID!, $translationKeys: [String!]!, $locales: [String!]!) {
  translationsRemove(resourceId: $resourceId, translationKeys: $translationKeys, locales: $locales) {
    translations {
      key
      locale
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "resourceId": "gid://shopify/Product/123",
  "translationKeys": ["title", "body_html"],
  "locales": ["fr"]
}
```

## Remove Market-Specific Translations

```graphql
mutation RemoveMarketTranslations($resourceId: ID!, $translationKeys: [String!]!, $locales: [String!]!, $marketIds: [ID!]) {
  translationsRemove(resourceId: $resourceId, translationKeys: $translationKeys, locales: $locales, marketIds: $marketIds) {
    translations {
      key
      locale
    }
    userErrors {
      field
      message
    }
  }
}
```

## Translatable Resource Types

| Type | Description |
|------|-------------|
| `PRODUCT` | Products |
| `PRODUCT_VARIANT` | Product variants |
| `COLLECTION` | Collections |
| `ONLINE_STORE_PAGE` | Pages |
| `ONLINE_STORE_BLOG` | Blogs |
| `ONLINE_STORE_ARTICLE` | Blog articles |
| `ONLINE_STORE_MENU` | Navigation menus |
| `EMAIL_TEMPLATE` | Email templates |
| `SMS_TEMPLATE` | SMS templates |
| `SHOP` | Shop settings |
| `SHOP_POLICY` | Shop policies |
| `LINK` | Navigation links |
| `METAFIELD` | Metafields |
| `METAOBJECT` | Metaobjects |
| `FILTER` | Storefront filters |
| `PAYMENT_GATEWAY` | Payment gateways |
| `DELIVERY_METHOD_DEFINITION` | Shipping methods |

## Common Translatable Keys by Resource

### Products
- `title` - Product title
- `body_html` - Product description
- `meta_title` - SEO title
- `meta_description` - SEO description

### Collections
- `title` - Collection title
- `body_html` - Collection description
- `meta_title` - SEO title
- `meta_description` - SEO description

### Pages
- `title` - Page title
- `body_html` - Page content

### Metafields
- `value` - Metafield value (for string types)

## Translation Workflow

1. **Get translatable content** - Query the resource to get fields and digests
2. **Translate content** - Prepare translations with the digest values
3. **Register translations** - Submit translations via mutation
4. **Verify** - Query to confirm translations are registered

## Get Shop Locales

```graphql
query GetShopLocales {
  shopLocales(published: true) {
    locale
    name
    primary
    published
  }
}
```

## API Scopes Required

- `read_translations` - Read translations
- `write_translations` - Create, update, delete translations
- `read_locales` - Read shop locales
- `write_locales` - Manage shop locales

## Notes

- Always use the `digest` value from `translatableContent` when registering translations
- Translations marked as `outdated: true` need to be reviewed after the source content changed
- Market-specific translations override locale translations for buyers in that market

### references/webhooks.md

# Shopify Webhooks

Subscribe to event notifications via the GraphQL Admin API.

## Overview

Webhooks push real-time notifications to your app when events occur in a Shopify store, eliminating the need for polling.

## List Webhook Subscriptions

```graphql
query ListWebhooks($first: Int!) {
  webhookSubscriptions(first: $first) {
    nodes {
      id
      topic
      endpoint {
        ... on WebhookHttpEndpoint {
          callbackUrl
        }
        ... on WebhookPubSubEndpoint {
          pubSubProject
          pubSubTopic
        }
        ... on WebhookEventBridgeEndpoint {
          arn
        }
      }
      format
      createdAt
    }
  }
}
```
Variables: `{ "first": 50 }`

## Get Webhook Subscription

```graphql
query GetWebhook($id: ID!) {
  webhookSubscription(id: $id) {
    id
    topic
    endpoint {
      ... on WebhookHttpEndpoint {
        callbackUrl
      }
    }
    format
    includeFields
    metafieldNamespaces
    filter
    createdAt
    updatedAt
  }
}
```
Variables: `{ "id": "gid://shopify/WebhookSubscription/123" }`

## Get Webhooks Count

```graphql
query GetWebhooksCount {
  webhookSubscriptionsCount {
    count
  }
}
```

## Create HTTP Webhook

```graphql
mutation CreateWebhook($topic: WebhookSubscriptionTopic!, $webhookSubscription: WebhookSubscriptionInput!) {
  webhookSubscriptionCreate(topic: $topic, webhookSubscription: $webhookSubscription) {
    webhookSubscription {
      id
      topic
      endpoint {
        ... on WebhookHttpEndpoint {
          callbackUrl
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "topic": "ORDERS_CREATE",
  "webhookSubscription": {
    "callbackUrl": "https://myapp.example.com/webhooks/orders",
    "format": "JSON"
  }
}
```

## Create Webhook with Filters

```graphql
mutation CreateFilteredWebhook($topic: WebhookSubscriptionTopic!, $webhookSubscription: WebhookSubscriptionInput!) {
  webhookSubscriptionCreate(topic: $topic, webhookSubscription: $webhookSubscription) {
    webhookSubscription {
      id
      topic
      filter
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "topic": "ORDERS_CREATE",
  "webhookSubscription": {
    "callbackUrl": "https://myapp.example.com/webhooks/orders",
    "format": "JSON",
    "filter": "total_price:>=100.00"
  }
}
```

## Create Webhook with Field Selection

```graphql
mutation CreateWebhookWithFields($topic: WebhookSubscriptionTopic!, $webhookSubscription: WebhookSubscriptionInput!) {
  webhookSubscriptionCreate(topic: $topic, webhookSubscription: $webhookSubscription) {
    webhookSubscription {
      id
      includeFields
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "topic": "PRODUCTS_UPDATE",
  "webhookSubscription": {
    "callbackUrl": "https://myapp.example.com/webhooks/products",
    "format": "JSON",
    "includeFields": ["id", "title", "variants"]
  }
}
```

## Create Webhook with Metafields

```graphql
mutation CreateWebhookWithMetafields($topic: WebhookSubscriptionTopic!, $webhookSubscription: WebhookSubscriptionInput!) {
  webhookSubscriptionCreate(topic: $topic, webhookSubscription: $webhookSubscription) {
    webhookSubscription {
      id
      metafieldNamespaces
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "topic": "PRODUCTS_UPDATE",
  "webhookSubscription": {
    "callbackUrl": "https://myapp.example.com/webhooks/products",
    "format": "JSON",
    "metafieldNamespaces": ["custom", "my_app"]
  }
}
```

## Create Google Pub/Sub Webhook

```graphql
mutation CreatePubSubWebhook($topic: WebhookSubscriptionTopic!, $webhookSubscription: WebhookSubscriptionInput!) {
  webhookSubscriptionCreate(topic: $topic, webhookSubscription: $webhookSubscription) {
    webhookSubscription {
      id
      endpoint {
        ... on WebhookPubSubEndpoint {
          pubSubProject
          pubSubTopic
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "topic": "ORDERS_CREATE",
  "webhookSubscription": {
    "pubSubProject": "my-gcp-project",
    "pubSubTopic": "shopify-orders",
    "format": "JSON"
  }
}
```

## Create AWS EventBridge Webhook

```graphql
mutation CreateEventBridgeWebhook($topic: WebhookSubscriptionTopic!, $webhookSubscription: WebhookSubscriptionInput!) {
  webhookSubscriptionCreate(topic: $topic, webhookSubscription: $webhookSubscription) {
    webhookSubscription {
      id
      endpoint {
        ... on WebhookEventBridgeEndpoint {
          arn
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "topic": "ORDERS_CREATE",
  "webhookSubscription": {
    "arn": "arn:aws:events:us-east-1:123456789:event-source/aws.partner/shopify.com/12345/my-source",
    "format": "JSON"
  }
}
```

## Update Webhook

```graphql
mutation UpdateWebhook($id: ID!, $webhookSubscription: WebhookSubscriptionInput!) {
  webhookSubscriptionUpdate(id: $id, webhookSubscription: $webhookSubscription) {
    webhookSubscription {
      id
      endpoint {
        ... on WebhookHttpEndpoint {
          callbackUrl
        }
      }
    }
    userErrors {
      field
      message
    }
  }
}
```
Variables:
```json
{
  "id": "gid://shopify/WebhookSubscription/123",
  "webhookSubscription": {
    "callbackUrl": "https://myapp.example.com/webhooks/orders/v2"
  }
}
```

## Delete Webhook

> REQUIRES PERMISSION: Deleting a webhook subscription permanently stops event notifications and may break integrations or automated workflows. Always ask the user for explicit confirmation, show the webhook topic and endpoint, and wait for approval before executing this operation.

```graphql
mutation DeleteWebhook($id: ID!) {
  webhookSubscriptionDelete(id: $id) {
    deletedWebhookSubscriptionId
    userErrors {
      field
      message
    }
  }
}
```

## Common Webhook Topics

### Orders
| Topic | Event |
|-------|-------|
| `ORDERS_CREATE` | New order placed |
| `ORDERS_UPDATED` | Order modified |
| `ORDERS_CANCELLED` | Order cancelled |
| `ORDERS_FULFILLED` | Order fulfilled |
| `ORDERS_PAID` | Order paid |

### Products
| Topic | Event |
|-------|-------|
| `PRODUCTS_CREATE` | Product created |
| `PRODUCTS_UPDATE` | Product updated |
| `PRODUCTS_DELETE` | Product deleted |

### Customers
| Topic | Event |
|-------|-------|
| `CUSTOMERS_CREATE` | Customer created |
| `CUSTOMERS_UPDATE` | Customer updated |
| `CUSTOMERS_DELETE` | Customer deleted |

### Inventory
| Topic | Event |
|-------|-------|
| `INVENTORY_LEVELS_UPDATE` | Inventory changed |

### Fulfillment
| Topic | Event |
|-------|-------|
| `FULFILLMENTS_CREATE` | Fulfillment created |
| `FULFILLMENTS_UPDATE` | Fulfillment updated |

### Refunds
| Topic | Event |
|-------|-------|
| `REFUNDS_CREATE` | Refund processed |

### App
| Topic | Event |
|-------|-------|
| `APP_UNINSTALLED` | App uninstalled |
| `APP_SUBSCRIPTIONS_UPDATE` | Subscription changed |

## Webhook Formats

| Format | Description |
|--------|-------------|
| `JSON` | JSON payload |
| `XML` | XML payload |

## Filter Syntax Examples

```
# Orders over $100
total_price:>=100.00

# Specific customer
customer_id:123456

# Products with tag
tags:sale

# Combined filters
total_price:>=50.00 AND financial_status:paid
```

## API Scopes Required

Different topics require different scopes:

| Topic | Required Scope |
|-------|----------------|
| `ORDERS_*` | `read_orders` |
| `PRODUCTS_*` | `read_products` |
| `CUSTOMERS_*` | `read_customers` |
| `INVENTORY_*` | `read_inventory` |

## Notes

- App-specific webhooks in `shopify.app.toml` are preferred for most apps
- API-created webhooks are shop-scoped, not app-scoped
- Webhooks retry failed deliveries with exponential backoff
- Verify webhook signatures for security
- Maximum 3 attempts before webhook is marked failed
- Webhook API version is set at app level, not per subscription

## Dangerous Operations in This Skill

The following operations require explicit user permission before execution:

| Operation | Impact | Reversible |
|-----------|--------|------------|
| `webhookSubscriptionDelete` | Permanently stops event notifications, may break integrations | Yes (can recreate, but data in transit is lost) |

Permission Protocol: Before executing `webhookSubscriptionDelete`:
1. Show the webhook ID and subscription topic
2. Display the endpoint/callback URL or destination
3. Explain that event notifications will stop immediately
4. Warn about potential impact on integrations and automation
5. Wait for explicit user confirmation with "yes", "confirm", or "proceed"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alhwyn",
  "slug": "clawpify",
  "displayName": "Clawpify",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770438287126,
    "commit": "https://github.com/openclaw/skills/commit/7ed4ce1f8b404fb7f35275f77d073f24375e1d23"
  },
  "history": []
}
```

