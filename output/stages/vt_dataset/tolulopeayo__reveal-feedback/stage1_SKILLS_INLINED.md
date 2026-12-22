---
name: reveal-feedback
description: Interact with Reveal feedback infrastructure to manage products, create review tasks, read AI-analyzed user feedback, get sentiment insights, view submissions, manage notifications, and register webhooks. Use when the user asks about product feedback, user reviews, testing tasks, sentiment analysis, top issues, review submissions, marketing videos, or anything related to their Reveal account.
metadata: {"openclaw":{"requires":{"env":["REVEAL_API_KEY"]},"primaryEnv":"REVEAL_API_KEY","emoji":"📊","homepage":"https://testreveal.ai"}}
---

# Reveal Feedback Infrastructure

Reveal is a universal feedback platform where human reviewers screen-record themselves using products and provide AI-analyzed feedback. This skill connects to the Reveal REST API to manage the full feedback lifecycle.

## Authentication

All API calls require the `REVEAL_API_KEY` environment variable. The key is a vendor API key generated from the Reveal dashboard under Settings → API Keys.

Every request uses this header:
```
Authorization: Bearer $REVEAL_API_KEY
```

Base URL: `https://www.testreveal.ai/api/v1`
(Override with `REVEAL_BASE_URL` env var if set.)

## Capabilities

### 1. Check dashboard overview

Fetch products, active review tasks, and unread notifications to give the user a quick status update.

Steps:
1. GET `/products` to list vendor products
2. GET `/review-tasks?status=active` to list active tasks
3. GET `/notifications?unread=true&limit=5` to get unread notifications
4. Summarize: product count, active tasks with submission progress, and recent notifications

### 2. Get feedback insights for a product

Fetch AI-aggregated insights: top issues, top positives, sentiment distribution, and suggestions.

Steps:
1. GET `/products` to find the product ID matching the user's request
2. GET `/insights/{productId}` to get aggregated insights
3. Present: sentiment breakdown, top issues ranked by frequency, top positives, unique issue count

### 3. Get product analytics

Fetch quantitative metrics for a product.

Steps:
1. GET `/products/{productId}/analytics`
2. Present: total submissions, analyzed count, average completion rate, sentiment distribution, top issues, top positives

### 4. View review submissions

Get individual review submissions with transcripts, AI analysis, sentiment, and issue counts.

Steps:
1. GET `/review-tasks?status=active&limit=5` to find the relevant task (or use a task ID if provided)
2. GET `/review-tasks/{taskId}/submissions` to get all submissions
3. For each submission, present: status, sentiment, issue count, positive count, transcript preview

### 5. Create a review task

Create a new user-testing task so reviewers can test a product.

Steps:
1. GET `/products` to find the product matching the user's description
2. Extract from the user's message: title, objective, steps, feedback focus, reviewer count
3. POST `/review-tasks` with body:
```json
{
  "title": "extracted title",
  "productId": "matched product ID",
  "requiredReviewers": 5,
  "instructions": {
    "objective": "what the reviewer should accomplish",
    "steps": "step-by-step instructions",
    "feedback": "what feedback to focus on"
  }
}
```
4. Confirm creation with task ID and details

### 6. Update a review task

Close, pause, or modify an existing review task.

Steps:
1. PATCH `/review-tasks/{taskId}` with fields to update (status, title, description, requiredReviewers)
2. Confirm the update

### 7. List products

Show all products registered on the vendor's Reveal account.

Steps:
1. GET `/products?limit=50`
2. Present each product: name, category, platform support (web/mobile), website

### 8. Get notifications

Check for new activity on Reveal.

Steps:
1. GET `/notifications?unread=true&limit=20`
2. Present notification messages with timestamps
3. If user says to mark as read: PATCH `/notifications` with `{"markAllRead": true}`

### 9. Register a webhook

Set up real-time event notifications.

Steps:
1. POST `/webhooks` with body:
```json
{
  "url": "https://user-provided-url",
  "events": ["review.submitted", "review.analyzed", "task.completed", "video.generated"]
}
```
2. Return the webhook ID and signing secret. Instruct user to store the secret securely.

### 10. List webhooks

Steps:
1. GET `/webhooks`
2. Present each webhook: URL, subscribed events, active status

## Response format

All API responses follow this structure:
- Success: `{ "data": { ... } }`
- Error: `{ "error": { "code": "ERROR_CODE", "message": "description" } }`

## Guardrails

- Never expose or log the API key in responses to the user
- If an API call fails with 401, tell the user their API key may be invalid or expired
- If a product is not found, suggest listing products first
- When creating review tasks, always confirm the details with the user before sending the POST
- Do not fabricate feedback data — only report what the API returns

## [Additional Markdown]

### references/api-reference.md

# Reveal REST API v1 Reference

Base URL: `https://www.testreveal.ai/api/v1`
Auth: `Authorization: Bearer <REVEAL_API_KEY>`

## Products

### GET /products
List vendor's products.
Query params: `limit` (int, default 20, max 50)
Response: `{ "data": { "products": [...], "total": n } }`

### GET /products/{id}
Get product details with review task count and total submissions.

### GET /products/{id}/analytics
Get product analytics.
Response fields: `productId`, `productName`, `reviewTasks`, `totalSubmissions`, `analyzedSubmissions`, `averageCompletionRate` (int, percent), `sentimentDistribution` (object), `topIssues` (array of {issue, mentions}), `topPositives` (array of {positive, mentions})

## Review Tasks

### GET /review-tasks
List review tasks.
Query params: `status` (active|completed|all), `productId`, `limit` (max 50)
Response: `{ "data": { "reviewTasks": [...], "total": n } }`

Each task: `id`, `title`, `description`, `status`, `taskType` (web|mobile), `productId`, `product`, `website`, `requiredReviewers`, `completedReviews`, `submissionCount`, `createdAt`

### POST /review-tasks
Create a review task.
Required body fields: `title` (string), `productId` (string), `instructions` (object with `objective`, `steps`, `feedback`)
Optional: `description`, `website`, `taskType` (web|mobile), `requiredReviewers` (int, default 5)

### GET /review-tasks/{id}
Get full task details including instructions and store URLs.

### PATCH /review-tasks/{id}
Update a task. Body: `status`, `title`, `description`, `requiredReviewers` (all optional)

## Submissions

### GET /review-tasks/{id}/submissions
Get all submissions for a task.
Query params: `status` (pending|completed|all)

Each submission: `index`, `status`, `videoUrl`, `submittedAt`, `notes`, `hasAnalysis`, `sentiment`, `issueCount`, `positiveCount`, `visualSummaryUrl`, `transcript`, `analysis` (object with `issues`, `positives`, `suggestions`, `sentiment`, `usabilityFriction`, `visualEvents`, `userExperience`)

## Insights

### GET /insights/{productId}
Aggregated AI insights across all submissions for a product.
Response: `totalAnalyzedSubmissions`, `sentimentDistribution`, `topIssues` (array of {text, mentions}), `topPositives`, `topSuggestions`, `uniqueIssues`, `uniquePositives`

## Webhooks

### GET /webhooks
List registered webhooks.

### POST /webhooks
Register a webhook.
Body: `url` (string, HTTPS required), `events` (array of: review.submitted, review.analyzed, task.completed, video.generated)
Response includes `secret` for HMAC-SHA256 signature verification via `X-Reveal-Signature` header.

### DELETE /webhooks?id={webhookId}
Delete a webhook.

## Notifications

### GET /notifications
Query params: `unread` (true|false, default true), `limit` (max 50)

### PATCH /notifications
Mark as read. Body: `{ "notificationId": "..." }` or `{ "markAllRead": true }`

## Error format

All errors: `{ "error": { "code": "ERROR_CODE", "message": "human readable" } }`
Common codes: UNAUTHORIZED (401), NOT_FOUND (404), VALIDATION_ERROR (400)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tolulopeayo",
  "slug": "reveal-feedback",
  "displayName": "Reveal Product Feedback",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771509677852,
    "commit": "https://github.com/openclaw/skills/commit/b9bddbb1ea20f3b758dafe4e8e12ecbcb47a813b"
  },
  "history": []
}
```

