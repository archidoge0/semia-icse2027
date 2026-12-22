---
name: revenuecat
description: RevenueCat metrics, customer data, and documentation search. Use when querying subscription analytics, MRR, churn, customers, or RevenueCat docs.
license: MIT
metadata:
  {
    "openclaw":
      {
        "emoji": "😻",
        "requires": { "bins": ["curl"], "env": ["RC_API_KEY"] },
        "primaryEnv": "RC_API_KEY",
      },
  }
---

# RevenueCat

Query RevenueCat metrics and search documentation.

## Config

Set `RC_API_KEY` environment variable, which should be a v2 secret API key.

## Context

Query the RevenueCat API (`GET /projects`) to get information about the project you have access to. Your RevenueCat API key allows access to a single project. Use the project ID in subsequent API calls.

## API Access

```bash
{baseDir}/scripts/rc-api.sh <endpoint>
```

Example: `{baseDir}/scripts/rc-api.sh /projects` to list projects.

## Local API Reference

Start with `{baseDir}/references/api-v2.md` for auth, pagination, and common patterns. Then load the domain file you need:

| Domain             | File                               | Covers                                                                                                   |
| ------------------ | ---------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Customers          | `references/customers.md`          | CRUD, attributes, aliases, entitlements, subscriptions, purchases, invoices, virtual currencies, actions |
| Subscriptions      | `references/subscriptions.md`      | List, get, transactions, cancel, refund, management URL                                                  |
| Products           | `references/products.md`           | CRUD, create in store, test prices                                                                       |
| Offerings          | `references/offerings.md`          | Offerings, packages, package products                                                                    |
| Entitlements       | `references/entitlements.md`       | CRUD, attach/detach products                                                                             |
| Purchases          | `references/purchases.md`          | List, get, refund, entitlements                                                                          |
| Projects           | `references/projects.md`           | Projects, apps, API keys, StoreKit config                                                                |
| Metrics            | `references/metrics.md`            | Overview metrics, charts, chart options                                                                  |
| Paywalls           | `references/paywalls.md`           | Paywall creation                                                                                         |
| Integrations       | `references/integrations.md`       | Integrations CRUD                                                                                        |
| Virtual Currencies | `references/virtual-currencies.md` | Virtual currencies CRUD                                                                                  |
| Error Handling     | `references/error-handling.md`     | Error handling                                                                                           |
| Rate Limits        | `references/rate-limits.md`        | Rate limits                                                                                              |

Only load the reference file relevant to the current task — don't load them all.

## Remote Documentation Search

The RevenueCat documentation is available at https://www.revenuecat.com/docs. Use https://www.revenuecat.com/docs/llms.txt and /sitemap.xml as a guide to the content that is available. Add .md to the end of a documentation URL to get the markdown version of the page.

## [Additional Markdown]

### references/api-v2.md

# RevenueCat Developer API v2 Reference

## Base URL
```
https://api.revenuecat.com/v2
```

## Authentication
Bearer HTTP authentication. Allowed headers -- Authorization: Bearer <api_key>

## Pagination

Top-level API resources have support for bulk fetches via "list" API methods. For instance, you can list products, list entitlements, and list offerings. These list API methods share a common structure, taking at least these two parameters: `limit` and `starting_after`.

When a response or a field contains multiple entities of the same type, it returns a `list` object of the following structure:

```json title="JSON"
{
  "object": "list",
  "items": [{}],
  "next_page": "LIST_BASE_URL?starting_after=LAST_ID",
  "url": "LIST_BASE_URL"
}
```

Where…

- `url` is the full path base URL of the list endpoint (i.e., if you make a request to this endpoint, you will get the first page), e.g. `/v2/projects/{project_id}/products`
- `next_page` is the URL for the next page, if there is one. If there is no next page, the `next_page` field will not be present. Example: `/v2/projects/{project_id}/products?starting_after={last_id}`
- `items` is an array of the entries of the list.

The `starting_after` query parameter of list endpoints accepts the ID of the first list item that will not be part of the list (in other words, the ID of the last item of the previous page).

At the moment we only support forward pagination.

### Parameters
`limit` _optional, default is 20_

A limit on the number of objects to be returned.

`starting_after` _optional_

A cursor for use in pagination. `starting_after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 20 objects, ending with foo, your subsequent call can include `starting_after=foo` in order to fetch the next page of the list.

## Expandable Fields

Expandables allow you to retrieve related data along with the request without making additional requests. Fields in the REST API will allow you to request additional information as an expanded response by using the `expand` query parameter.

For example, a `product` object will have an associated `app_id` field. This `app_id` field can be expanded in the same request with the `expand` query parameter and will include an `app` object in the response.

## Additional References

- [rate-limits.md](./rate-limits.md)
- [error-handling.md](./error-handling.md)


---

## API Domain References

The API is organized by domain for progressive disclosure. Each domain contains related endpoints:

### [projects.md](./projects.md)
- App — Operations about apps.
- Project — Operations about projects.

### [metrics.md](./metrics.md)
- Charts & Metrics — Operations about chart metrics.

### [customers.md](./customers.md)
- Customer — Operations about customers.
- Invoice — Operations about invoices.

### [entitlements.md](./entitlements.md)
- Entitlement — Operations about entitlements.

### [offerings.md](./offerings.md)
- Offering — Operations about offerings.
- Package — Operations about packages.

### [products.md](./products.md)
- Product — Operations about products.

### [virtual-currencies.md](./virtual-currencies.md)
- Virtual Currency — Operations about virtual currencies.

### [purchases.md](./purchases.md)
- Purchase — Operations about purchases.

### [subscriptions.md](./subscriptions.md)
- Subscription — Operations about subscriptions.

### [paywalls.md](./paywalls.md)
- Paywall — Operations about paywalls.

### [integrations.md](./integrations.md)
- Integration — Operations about integrations.

### references/customers.md

# Customer

Operations about customers.

## Endpoints

### GET /projects/{project_id}/customers

Get a list of customers

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10), search (query, optional) — Search term. Currently, only searching by email is supported (searching for exact matches in the $email attribute). (e.g., "example@example.com")
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's customers. If not present / null, there is no next page (e.g., "/v2/projects/projec1a2b3c4d/customers?starting_after=223xx1100")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/projec1a2b3c4d/customers")
- **Status:** public

### POST /projects/{project_id}/customers

Create a customer

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Body:**
  - id: string (required) — The ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - attributes: array
- **Response:**
  - object: enum: customer (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - project_id: string (required) — ID of the project to which the customer belongs (e.g., "proj1ab2c3d4")
  - first_seen_at: integer(int64) (required) — The first time the customer was seen (e.g., 1658399423658)
  - last_seen_at: integer(int64), nullable (required) — The last time the customer was seen (e.g., 1658399423658)
  - last_seen_app_version: string, nullable (required) — The last app version the customer was seen on (e.g., "1.0.0")
  - last_seen_country: string, nullable (required) — The last country the customer was seen in (e.g., "US")
  - last_seen_platform: string, nullable (required) — The last platform the customer was seen on (e.g., "android")
  - last_seen_platform_version: string, nullable (required) — The last platform version the customer was seen on (e.g., "35")
  - active_entitlements: object — List of the entitlements currently active for the customer. This property is only available in the "Get a customer" endpoint.
  - experiment: object, nullable — The experiment enrollment object
  - attributes: object — List of the attributes of the customer. This is an expandable property, only available in the "Get a customer" endpoint.
- **Status:** public

### DELETE /projects/{project_id}/customers/{customer_id}

Delete a customer

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Response:**
  - object: enum: app, customer, entitlement, offering, package, product, virtual_currency, webhook_integration (required) — The type of the deleted object
  - id: string (required) — The ID of the deleted object
  - deleted_at: integer(int64) (required) — The date when the object was deleted in ms since epoch (e.g., 1658399423658)
- **Status:** public

### GET /projects/{project_id}/customers/{customer_id}

Get a customer

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `attributes` (requires `customer_information:customers:read` permission).
- **Response:**
  - object: enum: customer (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - project_id: string (required) — ID of the project to which the customer belongs (e.g., "proj1ab2c3d4")
  - first_seen_at: integer(int64) (required) — The first time the customer was seen (e.g., 1658399423658)
  - last_seen_at: integer(int64), nullable (required) — The last time the customer was seen (e.g., 1658399423658)
  - last_seen_app_version: string, nullable (required) — The last app version the customer was seen on (e.g., "1.0.0")
  - last_seen_country: string, nullable (required) — The last country the customer was seen in (e.g., "US")
  - last_seen_platform: string, nullable (required) — The last platform the customer was seen on (e.g., "android")
  - last_seen_platform_version: string, nullable (required) — The last platform version the customer was seen on (e.g., "35")
  - active_entitlements: object — List of the entitlements currently active for the customer. This property is only available in the "Get a customer" endpoint.
  - experiment: object, nullable — The experiment enrollment object
  - attributes: object — List of the attributes of the customer. This is an expandable property, only available in the "Get a customer" endpoint.
- **Status:** public

### POST /projects/{project_id}/customers/{customer_id}/actions/assign_offering

Assign or clear an offering override for a customer

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Body:**
  - offering_id: string, nullable (required) — The ID of the offering to assign to the customer. Set to null to clear any existing override. (e.g., "offrng1b2c3d4e5")
- **Response:**
  - (empty)
- **Status:** public

### POST /projects/{project_id}/customers/{customer_id}/actions/grant_entitlement

Grant an entitlement to a customer unless one already exists. As a side effect, a promotional subscription is created.

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Body:**
  - entitlement_id: string (required) — The ID of the entitlement to grant to the customer. (e.g., "entla1b2c3d4e5")
  - expires_at: integer(int64) (required) — The date after which the access to the entitlement expires in ms since epoch. (e.g., 1658399423658)
- **Response:**
  - object: enum: customer (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - project_id: string (required) — ID of the project to which the customer belongs (e.g., "proj1ab2c3d4")
  - first_seen_at: integer(int64) (required) — The first time the customer was seen (e.g., 1658399423658)
  - last_seen_at: integer(int64), nullable (required) — The last time the customer was seen (e.g., 1658399423658)
  - last_seen_app_version: string, nullable (required) — The last app version the customer was seen on (e.g., "1.0.0")
  - last_seen_country: string, nullable (required) — The last country the customer was seen in (e.g., "US")
  - last_seen_platform: string, nullable (required) — The last platform the customer was seen on (e.g., "android")
  - last_seen_platform_version: string, nullable (required) — The last platform version the customer was seen on (e.g., "35")
  - active_entitlements: object — List of the entitlements currently active for the customer. This property is only available in the "Get a customer" endpoint.
  - experiment: object, nullable — The experiment enrollment object
  - attributes: object — List of the attributes of the customer. This is an expandable property, only available in the "Get a customer" endpoint.
- **Status:** public

### POST /projects/{project_id}/customers/{customer_id}/actions/revoke_granted_entitlement

Revoke a granted entitlement from a customer. As a side effect, the promotional subscription associated with the granted entitlement is expired.

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Body:**
  - entitlement_id: string (required) — The ID of the granted entitlement to revoke from the customer. (e.g., "entla1b2c3d4e5")
- **Response:**
  - object: enum: customer (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - project_id: string (required) — ID of the project to which the customer belongs (e.g., "proj1ab2c3d4")
  - first_seen_at: integer(int64) (required) — The first time the customer was seen (e.g., 1658399423658)
  - last_seen_at: integer(int64), nullable (required) — The last time the customer was seen (e.g., 1658399423658)
  - last_seen_app_version: string, nullable (required) — The last app version the customer was seen on (e.g., "1.0.0")
  - last_seen_country: string, nullable (required) — The last country the customer was seen in (e.g., "US")
  - last_seen_platform: string, nullable (required) — The last platform the customer was seen on (e.g., "android")
  - last_seen_platform_version: string, nullable (required) — The last platform version the customer was seen on (e.g., "35")
  - active_entitlements: object — List of the entitlements currently active for the customer. This property is only available in the "Get a customer" endpoint.
  - experiment: object, nullable — The experiment enrollment object
  - attributes: object — List of the attributes of the customer. This is an expandable property, only available in the "Get a customer" endpoint.
- **Status:** public

### POST /projects/{project_id}/customers/{customer_id}/actions/transfer

Transfer customer's subscriptions and one-time purchases to another customer

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Body:**
  - target_customer_id: string (required) — The ID of the customer to whom the subscriptions and one-time purchases will be transferred.
  - app_ids: array, nullable — Optional. The IDs of the apps to filter the transfer by. When specified, only purchases and subscriptions associated with these apps will be transferred.
- **Response:**
  - source_customer: object (required) — The original customer before the transfer
  - target_customer: object (required) — The target customer after the transfer
- **Status:** public

### GET /projects/{project_id}/customers/{customer_id}/active_entitlements

Get a list of customer's active entitlements

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's active entitlements. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/active_entitlements?starting_after=entlab21dac")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/active_entitlements")
- **Status:** public

### GET /projects/{project_id}/customers/{customer_id}/aliases

Get a list of the customer's aliases

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's aliases. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/aliases?starting_after=9fjeja8fjed")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/aliases")
- **Status:** public

### GET /projects/{project_id}/customers/{customer_id}/attributes

Get a list of the customer's attributes

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's aliases. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/attributes?starting_after=myCustomAttribute")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/attributes")
- **Status:** public

### POST /projects/{project_id}/customers/{customer_id}/attributes

Set a customer's attributes

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Body:**
  - attributes: array (required)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's aliases. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/attributes?starting_after=myCustomAttribute")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/attributes")
- **Status:** public

### GET /projects/{project_id}/customers/{customer_id}/purchases

Get a list of purchases associated with a customer

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** environment (query, optional) (e.g., "production"), starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's purchases. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/purchases?starting_after=purc1a2b3c4d5e")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/purchases")
- **Status:** public

### GET /projects/{project_id}/customers/{customer_id}/subscriptions

Get a list of subscriptions associated with a customer

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** environment (query, optional) (e.g., "production"), starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's subscriptions. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/subscriptions?starting_after=sub1a2b3c4d")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/subscriptions")
- **Status:** public

### GET /projects/{project_id}/customers/{customer_id}/virtual_currencies

Get a list of customer's virtual currencies balances

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** include_empty_balances (query, optional) (e.g., true), starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's balances. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/virtual_currencies?starting_after=9fjeja8fjed")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/virtual_currencies")
- **Status:** public

### POST /projects/{project_id}/customers/{customer_id}/virtual_currencies/transactions

Create a virtual currencies transaction

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** include_empty_balances (query, optional) (e.g., true)
- **Body:**
  - adjustments: object (required) — The adjustments to the virtual currencies
  - reference: string, nullable — The reference of the transaction
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's balances. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/virtual_currencies?starting_after=9fjeja8fjed")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/virtual_currencies")
- **Status:** public

### POST /projects/{project_id}/customers/{customer_id}/virtual_currencies/update_balance

Update a virtual currencies balance without creating a transaction

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** include_empty_balances (query, optional) (e.g., true)
- **Body:**
  - adjustments: object (required) — The adjustments to the virtual currencies
  - reference: string, nullable — The reference of the transaction
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's balances. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/virtual_currencies?starting_after=9fjeja8fjed")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/virtual_currencies")
- **Status:** public

### GET /projects/{project_id}/customers/blocked_customers

List blocked customers

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Response:**
  - object: enum: blocked_customer (required) — String representing the object's type. Objects of the same type share the same value.
- **Status:** beta

### DELETE /projects/{project_id}/customers/blocked_customers/{customer_id}

Remove a customer from the block list

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Response:**
  - (empty)
- **Status:** beta

### POST /projects/{project_id}/customers/blocked_customers/{customer_id}

Add a customer to the block list

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Response:**
  - (empty)
- **Status:** beta

# Invoice

Operations about invoices.

## Endpoints

### GET /projects/{project_id}/customers/{customer_id}/invoices

Get a list of the customer's invoices

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's invoice. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/invoices?starting_after=rcbin1a2b3c4d5e")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/invoices")
- **Status:** public

### GET /projects/{project_id}/customers/{customer_id}/invoices/{invoice_id}/file

Get an invoice

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), customer_id (path, required) — ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2"), invoice_id (path, required) — ID of the invoice (e.g., "rcbin1a2b3c4d5e")
- **Status:** public

### references/entitlements.md

# Entitlement

Operations about entitlements.

## Endpoints

### GET /projects/{project_id}/entitlements

Get a list of entitlements

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10), expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `items.product` (requires `project_configuration:products:read` permission).
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's entitlements. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/entitlements?starting_after=entlab21dac")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/entitlements")
- **Status:** public

### POST /projects/{project_id}/entitlements

Create an entitlement

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Body:**
  - lookup_key: string (required) — The identifier of the entitlement (e.g., "premium")
  - display_name: string (required) — The display name of the entitlement (e.g., "Premium access to all features")
- **Response:**
  - object: enum: entitlement (required) — String representing the object's type. Objects of the same type share the same value.
  - project_id: string (required) — ID of the project to which the entitlement belongs (e.g., "proj1ab2c3d4")
  - id: string (required) — The id of the entitlement (e.g., "entla1b2c3d4e5")
  - lookup_key: string (required) — A custom identifier of the entitlement (e.g., "premium")
  - display_name: string (required) — The display name of the entitlement (e.g., "Premium")
  - created_at: integer(int64) (required) — The date when the entitlement was created in ms since epoch (e.g., 1658399423658)
  - products: object, nullable — List of products attached to the entitlement
- **Status:** public

### DELETE /projects/{project_id}/entitlements/{entitlement_id}

Delete an entitlement

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), entitlement_id (path, required) — ID of the entitlement (e.g., "entla1b2c3d4e5")
- **Response:**
  - object: enum: app, customer, entitlement, offering, package, product, virtual_currency, webhook_integration (required) — The type of the deleted object
  - id: string (required) — The ID of the deleted object
  - deleted_at: integer(int64) (required) — The date when the object was deleted in ms since epoch (e.g., 1658399423658)
- **Status:** public

### GET /projects/{project_id}/entitlements/{entitlement_id}

Get an entitlement

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), entitlement_id (path, required) — ID of the entitlement (e.g., "entla1b2c3d4e5")
- **Query:** expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `product` (requires `project_configuration:products:read` permission).
- **Response:**
  - object: enum: entitlement (required) — String representing the object's type. Objects of the same type share the same value.
  - project_id: string (required) — ID of the project to which the entitlement belongs (e.g., "proj1ab2c3d4")
  - id: string (required) — The id of the entitlement (e.g., "entla1b2c3d4e5")
  - lookup_key: string (required) — A custom identifier of the entitlement (e.g., "premium")
  - display_name: string (required) — The display name of the entitlement (e.g., "Premium")
  - created_at: integer(int64) (required) — The date when the entitlement was created in ms since epoch (e.g., 1658399423658)
  - products: object, nullable — List of products attached to the entitlement
- **Status:** public

### POST /projects/{project_id}/entitlements/{entitlement_id}

Update an entitlement

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), entitlement_id (path, required) — ID of the entitlement (e.g., "entla1b2c3d4e5")
- **Body:**
  - display_name: string (required) — The display name of the entitlement (e.g., "Premium")
- **Response:**
  - object: enum: entitlement (required) — String representing the object's type. Objects of the same type share the same value.
  - project_id: string (required) — ID of the project to which the entitlement belongs (e.g., "proj1ab2c3d4")
  - id: string (required) — The id of the entitlement (e.g., "entla1b2c3d4e5")
  - lookup_key: string (required) — A custom identifier of the entitlement (e.g., "premium")
  - display_name: string (required) — The display name of the entitlement (e.g., "Premium")
  - created_at: integer(int64) (required) — The date when the entitlement was created in ms since epoch (e.g., 1658399423658)
  - products: object, nullable — List of products attached to the entitlement
- **Status:** public

### POST /projects/{project_id}/entitlements/{entitlement_id}/actions/attach_products

Attach a set of products to an entitlement

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), entitlement_id (path, required) — ID of the entitlement (e.g., "entla1b2c3d4e5")
- **Body:**
  - product_ids: array (required) — IDs of the products to be attached to the entitlement.
- **Response:**
  - object: enum: entitlement (required) — String representing the object's type. Objects of the same type share the same value.
  - project_id: string (required) — ID of the project to which the entitlement belongs (e.g., "proj1ab2c3d4")
  - id: string (required) — The id of the entitlement (e.g., "entla1b2c3d4e5")
  - lookup_key: string (required) — A custom identifier of the entitlement (e.g., "premium")
  - display_name: string (required) — The display name of the entitlement (e.g., "Premium")
  - created_at: integer(int64) (required) — The date when the entitlement was created in ms since epoch (e.g., 1658399423658)
  - products: object, nullable — List of products attached to the entitlement
- **Status:** public

### POST /projects/{project_id}/entitlements/{entitlement_id}/actions/detach_products

Detach a set of product from an entitlement

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), entitlement_id (path, required) — ID of the entitlement (e.g., "entla1b2c3d4e5")
- **Body:**
  - product_ids: array (required) — IDs of the products to be detached from the entitlement.
- **Response:**
  - object: enum: entitlement (required) — String representing the object's type. Objects of the same type share the same value.
  - project_id: string (required) — ID of the project to which the entitlement belongs (e.g., "proj1ab2c3d4")
  - id: string (required) — The id of the entitlement (e.g., "entla1b2c3d4e5")
  - lookup_key: string (required) — A custom identifier of the entitlement (e.g., "premium")
  - display_name: string (required) — The display name of the entitlement (e.g., "Premium")
  - created_at: integer(int64) (required) — The date when the entitlement was created in ms since epoch (e.g., 1658399423658)
  - products: object, nullable — List of products attached to the entitlement
- **Status:** public

### GET /projects/{project_id}/entitlements/{entitlement_id}/products

Get a list of products attached to a given entitlement

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), entitlement_id (path, required) — ID of the entitlement (e.g., "entla1b2c3d4e5")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the entitlement's products. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/entitlements/entla1b2c3d4e5/products?starting_after=prod1a2b3c4d5")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/entitlements/entla1b2c3d4e5/products")
- **Status:** public

### references/error-handling.md

# Error Handling

RevenueCat uses [standard HTTP status codes](#tag/Error-Handling/Error-Codes) to indicate the success or failure of an API request. Codes in the `2XX` range indicate the request was successful. `4XX` codes indicate an error caused by the client. `5XX` codes indicate an error in RevenueCat servers.

Successful modifications return the modified entity. Errors return the following fields:

```json title="Sample Error Response"
{
  "type": "parameter_error",
  "param": "customer_id",
  "message": "id is too long",
  "retryable": false,
  "doc_url": "https://errors.rev.cat/parameter-error"
}
```

For more information on the `type` field and how to resolve these errors, please visit our [Error Types](#tag/Error-Handling/Error-Types) documentation.

## Error Codes

| Code | Name                  | Description                                                                                                                                                                                          |
| :--- | :-------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 200  | OK                    | Processed as expected                                                                                                                                                                                |
| 201  | Created               | Entity was created                                                                                                                                                                                   |
| 202  | Accepted              | Request acknowledged, but cannot be processed in real time (for instance, async job)                                                                                                                 |
| 204  | No content            | The request was successful and there was no content that could be returned                                                                                                                           |
| 400  | Bad Request           | Client error                                                                                                                                                                                         |
| 401  | Unauthorized          | Not authenticated                                                                                                                                                                                    |
| 403  | Forbidden             | Authorization failed                                                                                                                                                                                 |
| 404  | Not Found             | No resource was found                                                                                                                                                                                |
| 409  | Conflict              | Uniqueness constraint violation                                                                                                                                                                      |
| 418  | I'm a teapot          | RevenueCat refuses to brew coffee                                                                                                                                                                    |
| 422  | Unprocessable entity  | The request was valid and the syntax correct, but we were unable to process the contained instructions.                                                                                              |
| 423  | Locked                | The request conflicted with another ongoing request                                                                                                                                                  |
| 429  | Too Many Requests     | Being [rate limited](#tag/Rate-Limit)                                                                                                                                                                 |
| 500  | Internal Server Error | The RevenueCat server ran into an unexpected problem – please check the [RevenueCat status page](https://status.revenuecat.com/) for any known outages and/or report the issue to RevenueCat support |
| 502  | Bad Gateway           | Invalid response from an upstream server                                                                                                                                                             |
| 503  | Service Unavailable   | There wasn’t a server to handle the request                                                                                                                                                          |
| 504  | Gateway Timeout       | We could not get the response in time from the upstream server                                                                                                                                       |

### references/integrations.md

# Integration

Operations about integrations.

## Endpoints

### GET /projects/{project_id}/integrations/webhooks

List webhook integrations

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the
  - same value.
  - items: array (required) — Webhook integrations configured for the project.
  - next_page: string, nullable — URL to access the next page of webhook integrations. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/integrations/webhooks?starting_after=whintgr1a2b3c4d")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/integrations/webhooks")
- **Status:** public

### POST /projects/{project_id}/integrations/webhooks

Create a webhook integration

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Body:**
  - name: string (required) — The display name of the webhook integration (e.g., "Customer updates webhook")
  - url: string (required) — The URL RevenueCat will send webhook notifications to (e.g., "https://hooks.example.com/revenuecat")
  - authorization_header: string, nullable — Optional authorization header that will be sent with webhook notifications (e.g., "Bearer 123456")
  - environment: enum: production, sandbox, , nullable — The environment the webhook integration is configured for
  - event_types: array, nullable — Event types that will trigger the webhook
  - app_id: string, nullable — The ID of the app the webhook integration is scoped to (e.g., "app_1234567890abcdef")
- **Response:**
  - object: enum: webhook_integration (required) — String representing the object's type. Objects of the same type share the
  - same value.
  - id: string (required) — The ID of the webhook integration (e.g., "wh_1234567890abcdef")
  - project_id: string (required) — The ID of the project the webhook integration belongs to (e.g., "proj_1234567890abcdef")
  - name: string (required) — The display name of the webhook integration (e.g., "Customer updates webhook")
  - url: string (required) — The URL RevenueCat will send webhook notifications to (e.g., "https://hooks.example.com/revenuecat")
  - environment: enum: production, sandbox, , nullable (required) — The environment the webhook integration is configured for. Only events for the selected environment will be sent.
  - event_types: array, nullable — Event types that will trigger the webhook. Only events for the selected event types will be sent.
  - app_id: string, nullable (required) — The ID of the app the webhook integration is scoped to. If not provided, the webhook integration will be scoped to all apps in the project. (e.g., "app_1234567890abcdef")
  - created_at: integer(int64) (required) — The timestamp in ms since epoch when the webhook integration was created (e.g., 1658399423658)
- **Status:** public

### DELETE /projects/{project_id}/integrations/webhooks/{webhook_integration_id}

Delete a webhook integration

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), webhook_integration_id (path, required) — The ID of the webhook integration (e.g., "wh_1234567890abcdef")
- **Response:**
  - object: enum: app, customer, entitlement, offering, package, product, virtual_currency, webhook_integration (required) — The type of the deleted object
  - id: string (required) — The ID of the deleted object
  - deleted_at: integer(int64) (required) — The date when the object was deleted in ms since epoch (e.g., 1658399423658)
- **Status:** public

### GET /projects/{project_id}/integrations/webhooks/{webhook_integration_id}

Get a webhook integration

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), webhook_integration_id (path, required) — The ID of the webhook integration (e.g., "wh_1234567890abcdef")
- **Response:**
  - object: enum: webhook_integration (required) — String representing the object's type. Objects of the same type share the
  - same value.
  - id: string (required) — The ID of the webhook integration (e.g., "wh_1234567890abcdef")
  - project_id: string (required) — The ID of the project the webhook integration belongs to (e.g., "proj_1234567890abcdef")
  - name: string (required) — The display name of the webhook integration (e.g., "Customer updates webhook")
  - url: string (required) — The URL RevenueCat will send webhook notifications to (e.g., "https://hooks.example.com/revenuecat")
  - environment: enum: production, sandbox, , nullable (required) — The environment the webhook integration is configured for. Only events for the selected environment will be sent.
  - event_types: array, nullable — Event types that will trigger the webhook. Only events for the selected event types will be sent.
  - app_id: string, nullable (required) — The ID of the app the webhook integration is scoped to. If not provided, the webhook integration will be scoped to all apps in the project. (e.g., "app_1234567890abcdef")
  - created_at: integer(int64) (required) — The timestamp in ms since epoch when the webhook integration was created (e.g., 1658399423658)
- **Status:** public

### POST /projects/{project_id}/integrations/webhooks/{webhook_integration_id}

Update a webhook integration

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), webhook_integration_id (path, required) — The ID of the webhook integration (e.g., "wh_1234567890abcdef")
- **Body:**
  - name: string — The display name of the webhook integration (e.g., "Customer updates webhook")
  - url: string — The URL RevenueCat will send webhook notifications to (e.g., "https://hooks.example.com/revenuecat")
  - authorization_header: string, nullable — Optional authorization header that will be sent with webhook notifications (e.g., "Bearer 123456")
  - environment: enum: production, sandbox, , nullable — The environment the webhook integration is configured for
  - event_types: array, nullable — Event types that will trigger the webhook
  - app_id: string, nullable — The ID of the app the webhook integration is scoped to (e.g., "app_1234567890abcdef")
- **Response:**
  - object: enum: webhook_integration (required) — String representing the object's type. Objects of the same type share the
  - same value.
  - id: string (required) — The ID of the webhook integration (e.g., "wh_1234567890abcdef")
  - project_id: string (required) — The ID of the project the webhook integration belongs to (e.g., "proj_1234567890abcdef")
  - name: string (required) — The display name of the webhook integration (e.g., "Customer updates webhook")
  - url: string (required) — The URL RevenueCat will send webhook notifications to (e.g., "https://hooks.example.com/revenuecat")
  - environment: enum: production, sandbox, , nullable (required) — The environment the webhook integration is configured for. Only events for the selected environment will be sent.
  - event_types: array, nullable — Event types that will trigger the webhook. Only events for the selected event types will be sent.
  - app_id: string, nullable (required) — The ID of the app the webhook integration is scoped to. If not provided, the webhook integration will be scoped to all apps in the project. (e.g., "app_1234567890abcdef")
  - created_at: integer(int64) (required) — The timestamp in ms since epoch when the webhook integration was created (e.g., 1658399423658)
- **Status:** public

### references/metrics.md

# Charts & Metrics

Operations about chart metrics.

Note: Charts have two versions. v3 is the default. Use `realtime=false` to request v2 charts when v3 is unavailable.

Available charts (static list):

- actives
- actives_movement
- actives_new
- arr
- churn
- cohort_explorer
- conversion_to_paying
- customers_active
- customers_new
- ltv_per_customer
- ltv_per_paying_customer
- mrr
- mrr_movement
- refund_rate
- revenue
- subscription_retention
- subscription_status
- trial_conversion_rate
- trials
- trials_movement
- trials_new

## Endpoints

### GET /projects/{project_id}/metrics/overview

Get overview metrics for a project

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** currency (query, optional) — ISO 4217 currency code (e.g., "EUR")
- **Response:**
  - object: enum: overview_metrics (required) — String representing the object's type. Objects of the same type share the same value.
  - metrics: array (required) — Details about each overview metric.
- **Status:** public

### GET /projects/{project_id}/charts/{chart_name}

Get chart data

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), chart_name (path, required) — Name of the chart to retrieve. (e.g., "revenue")
- **Query:** realtime (query, optional, default: true) — Whether to request real-time (v3) charts. Defaults to true. Set to false to request the v2 charts., filters (query, optional) — JSON array of chart filters. Each filter is a ChartFilter object. (e.g., "[{"name":"country","values":["US","UK"]}]"), selectors (query, optional) — JSON object of chart selectors. (e.g., "{"conversion_timeframe":"7_days","revenue_type":"proceeds"}"), currency (query, optional) — ISO 4217 currency code (e.g., "EUR"), resolution (query, optional) — Time resolution for the chart data. Use the chart options endpoint to discover available resolutions and their IDs. (e.g., "0"), start_date (query, optional) — Start date for the data range (ISO 8601 format) (e.g., "2024-01-01"), end_date (query, optional) — End date for the data range (ISO 8601 format) (e.g., "2024-12-31"), segment (query, optional) — Segment the data by this dimension. Use the chart options endpoint to discover available segments for a chart. (e.g., "country")
- **Response:**
  - object: enum: chart_data (required) — String representing the object's type. Objects of the same type share the same value.
  - category: string (required) — Category the chart belongs to (e.g., "revenue")
  - display_type: string (required) — Type of chart visualization (e.g., "line")
  - display_name: string (required) — Human-readable name of the chart (e.g., "Revenue")
  - description: string (required) — Description of what the chart shows
  - documentation_link: string, nullable — Link to documentation for this chart
  - last_computed_at: integer(int64), nullable — Timestamp when the chart data was last computed (ms since epoch)
  - start_date: integer(int64), nullable — Start date of the data range (ms since epoch)
  - end_date: integer(int64), nullable — End date of the data range (ms since epoch)
  - yaxis_currency: string — Currency used for monetary values (e.g., "USD")
  - filtering_allowed: boolean — Whether filtering is allowed for this chart
  - segmenting_allowed: boolean — Whether segmentation is allowed for this chart
  - resolution: enum: day, week, month, quarter, year (required) — Time resolution of the data points (e.g., "day")
  - values: array (required) — Chart data points. Structure varies by chart type - can be arrays of numbers or objects with timestamps and values.
  - summary: object, nullable — Summary statistics for the chart data
  - yaxis: string (required) — Y-axis configuration including unit (e.g., "$")
  - segments: array, nullable — Segment information when data is segmented
  - segments_limit: integer, nullable — Maximum number of segments returned
  - measures: array, nullable — Measure definitions for the chart (v3 charts)
  - user_selectors: object, nullable — Currently selected values for user-configurable selectors (keyed by selector name)
  - unsupported_params: object, nullable — Parameters that were provided but not supported
- **Status:** public

### GET /projects/{project_id}/charts/{chart_name}/options

Get available options for a chart

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), chart_name (path, required) — Name of the chart to retrieve. (e.g., "revenue")
- **Query:** realtime (query, optional, default: true) — Whether to request real-time (v3) charts. Defaults to true. Set to false to request the v2 charts.
- **Response:**
  - object: enum: chart_options (required) — String representing the object's type. Objects of the same type share the same value.
  - resolutions: array (required) — Available time resolutions for the chart (e.g., [{"id":"0","display_name":"day"},{"id":"1","display_name":"week"},{"id":"2","display_name":"month"}])
  - segments: array (required) — Available segmentation options
  - filters: array (required) — Available filter options
  - user_selectors: object, nullable — User-configurable selectors for the chart (keyed by selector name)
- **Status:** public

### references/offerings.md

# Offering

Operations about offerings.

## Endpoints

### GET /projects/{project_id}/offerings

Get a list of offerings

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10), expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `items.package` (requires `project_configuration:packages:read` permission), `items.package.product` (requires `project_configuration:products:read` permission).
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's offerings. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/offerings?starting_after=ofrngeab21da")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/offerings")
- **Status:** public

### POST /projects/{project_id}/offerings

Create an offering

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Body:**
  - lookup_key: string (required) — The custom identifier of the offering (e.g., "default")
  - display_name: string (required) — The display_name of the offering (e.g., "The standard set of packages")
  - metadata: object, nullable — Custom metadata of the offering (e.g., {"color":"blue","call_to_action":"Subscribe Now!"})
- **Response:**
  - object: enum: offering (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the offering (e.g., "ofrnge1a2b3c4d5")
  - lookup_key: string (required) — A custom identifier of the entitlement (e.g., "default")
  - display_name: string (required) — The display name of the offering (e.g., "The standard set of packages")
  - is_current: boolean (required) — Indicates if the offering is the current offering (e.g., true)
  - created_at: integer(int64) (required) — The date the offering was created at in ms since epoch (e.g., 1658399423658)
  - project_id: string (required) — ID of the project to which the offering belongs (e.g., "proj1ab2c3d4")
  - metadata: object, nullable — Custom metadata of the offering (e.g., {"color":"blue","call_to_action":"Subscribe Now!"})
  - packages: object, nullable
- **Status:** public

### DELETE /projects/{project_id}/offerings/{offering_id}

Delete an offering and its attached packages

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), offering_id (path, required) — ID of the offering (e.g., "ofrnge1a2b3c4d5")
- **Response:**
  - object: enum: app, customer, entitlement, offering, package, product, virtual_currency, webhook_integration (required) — The type of the deleted object
  - id: string (required) — The ID of the deleted object
  - deleted_at: integer(int64) (required) — The date when the object was deleted in ms since epoch (e.g., 1658399423658)
- **Status:** public

### GET /projects/{project_id}/offerings/{offering_id}

Get an offering

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), offering_id (path, required) — ID of the offering (e.g., "ofrnge1a2b3c4d5")
- **Query:** expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `package` (requires `project_configuration:packages:read` permission), `package.product` (requires `project_configuration:products:read` permission).
- **Response:**
  - object: enum: offering (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the offering (e.g., "ofrnge1a2b3c4d5")
  - lookup_key: string (required) — A custom identifier of the entitlement (e.g., "default")
  - display_name: string (required) — The display name of the offering (e.g., "The standard set of packages")
  - is_current: boolean (required) — Indicates if the offering is the current offering (e.g., true)
  - created_at: integer(int64) (required) — The date the offering was created at in ms since epoch (e.g., 1658399423658)
  - project_id: string (required) — ID of the project to which the offering belongs (e.g., "proj1ab2c3d4")
  - metadata: object, nullable — Custom metadata of the offering (e.g., {"color":"blue","call_to_action":"Subscribe Now!"})
  - packages: object, nullable
- **Status:** public

### POST /projects/{project_id}/offerings/{offering_id}

Update an offering

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), offering_id (path, required) — ID of the offering (e.g., "ofrnge1a2b3c4d5")
- **Body:**
  - display_name: string — The display name of the offering (e.g., "premium access to features")
  - is_current: boolean — Indicates if the offering is the current offering (e.g., true)
  - metadata: object, nullable — Custom metadata of the offering (e.g., {"color":"blue","call_to_action":"Subscribe Now!"})
- **Response:**
  - object: enum: offering (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the offering (e.g., "ofrnge1a2b3c4d5")
  - lookup_key: string (required) — A custom identifier of the entitlement (e.g., "default")
  - display_name: string (required) — The display name of the offering (e.g., "The standard set of packages")
  - is_current: boolean (required) — Indicates if the offering is the current offering (e.g., true)
  - created_at: integer(int64) (required) — The date the offering was created at in ms since epoch (e.g., 1658399423658)
  - project_id: string (required) — ID of the project to which the offering belongs (e.g., "proj1ab2c3d4")
  - metadata: object, nullable — Custom metadata of the offering (e.g., {"color":"blue","call_to_action":"Subscribe Now!"})
  - packages: object, nullable
- **Status:** public

# Package

Operations about packages.

## Endpoints

### GET /projects/{project_id}/offerings/{offering_id}/packages

Get a list of packages in an offering

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), offering_id (path, required) — ID of the offering (e.g., "ofrnge1a2b3c4d5")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10), expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `items.product` (requires `project_configuration:products:read` permission).
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's packages. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/offerings/ofrnge1a2b3c4d5/packages?starting_after=pkgeab21dac")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/offerings/ofrnge1a2b3c4d5/packages")
- **Status:** public

### POST /projects/{project_id}/offerings/{offering_id}/packages

Create a package

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), offering_id (path, required) — ID of the offering (e.g., "ofrnge1a2b3c4d5")
- **Body:**
  - lookup_key: string (required) — The lookup_key of the package (e.g., "monthly")
  - display_name: string (required) — The display name of the package (e.g., "monthly with one-week trial")
  - position: integer — The position of the package in the offering (e.g., 1)
- **Response:**
  - object: enum: package (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the package (e.g., "pkge1a2b3c4d5")
  - lookup_key: string (required) — The lookup_key of the package (e.g., "monthly")
  - display_name: string (required) — The display name of the package (e.g., "Monthly discounted with 3-day trial")
  - position: integer, nullable (required) — The position of the package within the offering (e.g., 1)
  - created_at: integer(int64) (required) — The date the package was created at in ms since epoch (e.g., 1658399423658)
  - products: object, nullable
- **Status:** public

### DELETE /projects/{project_id}/packages/{package_id}

Delete a package

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), package_id (path, required) — ID of the package (e.g., "pkge1a2b3c4d5")
- **Response:**
  - object: enum: app, customer, entitlement, offering, package, product, virtual_currency, webhook_integration (required) — The type of the deleted object
  - id: string (required) — The ID of the deleted object
  - deleted_at: integer(int64) (required) — The date when the object was deleted in ms since epoch (e.g., 1658399423658)
- **Status:** public

### GET /projects/{project_id}/packages/{package_id}

Get a package

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), package_id (path, required) — ID of the package (e.g., "pkge1a2b3c4d5")
- **Query:** expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `product` (requires `project_configuration:products:read` permission).
- **Response:**
  - object: enum: package (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the package (e.g., "pkge1a2b3c4d5")
  - lookup_key: string (required) — The lookup_key of the package (e.g., "monthly")
  - display_name: string (required) — The display name of the package (e.g., "Monthly discounted with 3-day trial")
  - position: integer, nullable (required) — The position of the package within the offering (e.g., 1)
  - created_at: integer(int64) (required) — The date the package was created at in ms since epoch (e.g., 1658399423658)
  - products: object, nullable
- **Status:** public

### POST /projects/{project_id}/packages/{package_id}

Update a package

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), package_id (path, required) — ID of the package (e.g., "pkge1a2b3c4d5")
- **Body:**
  - display_name: string — The display name of the package (e.g., "monthly with one-week trial")
  - position: integer — The position of the package within the offering (e.g., 2)
- **Response:**
  - object: enum: package (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the package (e.g., "pkge1a2b3c4d5")
  - lookup_key: string (required) — The lookup_key of the package (e.g., "monthly")
  - display_name: string (required) — The display name of the package (e.g., "Monthly discounted with 3-day trial")
  - position: integer, nullable (required) — The position of the package within the offering (e.g., 1)
  - created_at: integer(int64) (required) — The date the package was created at in ms since epoch (e.g., 1658399423658)
  - products: object, nullable
- **Status:** public

### POST /projects/{project_id}/packages/{package_id}/actions/attach_products

Attach a set of products to a package

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), package_id (path, required) — ID of the package (e.g., "pkge1a2b3c4d5")
- **Body:**
  - products: array (required) — Product association list
- **Response:**
  - object: enum: package (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the package (e.g., "pkge1a2b3c4d5")
  - lookup_key: string (required) — The lookup_key of the package (e.g., "monthly")
  - display_name: string (required) — The display name of the package (e.g., "Monthly discounted with 3-day trial")
  - position: integer, nullable (required) — The position of the package within the offering (e.g., 1)
  - created_at: integer(int64) (required) — The date the package was created at in ms since epoch (e.g., 1658399423658)
  - products: object, nullable
- **Status:** public

### POST /projects/{project_id}/packages/{package_id}/actions/detach_products

Detach a set of products from a package

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), package_id (path, required) — ID of the package (e.g., "pkge1a2b3c4d5")
- **Body:**
  - product_ids: array (required) — IDs of the products to detach from the package
- **Response:**
  - object: enum: package (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the package (e.g., "pkge1a2b3c4d5")
  - lookup_key: string (required) — The lookup_key of the package (e.g., "monthly")
  - display_name: string (required) — The display name of the package (e.g., "Monthly discounted with 3-day trial")
  - position: integer, nullable (required) — The position of the package within the offering (e.g., 1)
  - created_at: integer(int64) (required) — The date the package was created at in ms since epoch (e.g., 1658399423658)
  - products: object, nullable
- **Status:** public

### GET /projects/{project_id}/packages/{package_id}/products

Get a list of products attached to a given package of an offering

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), package_id (path, required) — ID of the package (e.g., "pkge1a2b3c4d5")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the entitlement's products. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/packages/pkge1a2b3c4d5/products?starting_after=prod1a2b3c4d5")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/packages/pkge1a2b3c4d5/products")
- **Status:** public

### references/paywalls.md

# Paywall

Operations about paywalls.

## Endpoints

### POST /projects/{project_id}/paywalls

Create a paywall

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Body:**
  - offering_id: string (required) — The ID of the offering the paywall will be created for. (e.g., "ofrng123456789a")
- **Response:**
  - object: enum: paywall (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the paywall (e.g., "pw123456789abcdef")
  - name: string, nullable (required) — The name of the paywall (e.g., "My Awesome Paywall")
  - offering_id: string (required) — The ID of the offering the paywall is for. (e.g., "ofrng123456789a")
  - created_at: integer(int64) (required) — The date the paywall was created at in ms since epoch (e.g., 1658399423658)
  - published_at: integer(int64), nullable (required) — The date the paywall was published at in ms since epoch (e.g., 1658399423958)
- **Status:** public

### references/products.md

# Product

Operations about products.

## Endpoints

### GET /projects/{project_id}/products

Get a list of products

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** app_id (query, optional) — This is an optional query parameter to get a list of products of a given entitlement associated with a particular app (e.g., "app1a2b3c4"), starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10), expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `items.app` (requires `project_configuration:apps:read` permission).
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's products. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/products?starting_after=prodab21dac")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/products")
- **Status:** public

### POST /projects/{project_id}/products

Create a product

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Body:**
  - store_identifier: string (required) — The store identifier of the product. (e.g., "com.revenuecat.magicweather.monthly")
  - For Apple App Store products this is the product ID of the subscription or in-app product.
  - For Google's Play Store, it should follow the format 'productId:basePlanId' for subscription products and SKU for one-time purchase products.
  - For Stripe, the product identifier that always starts with "prod_"
  - For Amazon, if it's a subscription, the term SKU of the subscription. If it's a one-time purchase, the SKU of the product.
  - For Roku, this is the product identifier of the subscription or one-time purchase product.
  - app_id: string (required) — The ID of the app (e.g., "app1a2b3c4")
  - type: enum: subscription, one_time, consumable, non_consumable, non_renewing_subscription (required) — The product type
  - display_name: string, nullable — The display name of the product (e.g., "Premium Monthly 2023")
  - subscription: object, nullable — Subscription parameters. Only supported for test store products.
    - duration: enum: P1W, P1M, P2M, P3M, P6M, P1Y (required) — The duration of the subscription. Only supported for test store products. (e.g., "P1W")
  - title: string, nullable — The user-facing title of the product. This field is required for Test Store products. (e.g., "Premium Monthly 2023")
- **Response:**
  - object: enum: product (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - id: string (required) — The id of the product (e.g., "prod1a2b3c4d5e")
  - store_identifier: string (required) — The store product identifier (e.g., "rc_1w_199")
  - type: enum: subscription, one_time, consumable, non_consumable, non_renewing_subscription (required) — The product type
  - subscription: object, nullable — The subscription product object
  - one_time: object, nullable — The one time product object
  - created_at: integer(int64) (required) — The date when the product was created in ms since epoch (e.g., 1658399423658)
  - app_id: string (required) — The id of the app (e.g., "app1a2b3c4")
  - app: object, nullable — The app associated with the product
  - display_name: string, nullable (required) — The display name of the product (e.g., "Premium Monthly 2023")
- **Status:** public

### DELETE /projects/{project_id}/products/{product_id}

Delete a product

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), product_id (path, required) — ID of the product (e.g., "prod1a2b3c4d5")
- **Response:**
  - object: enum: app, customer, entitlement, offering, package, product, virtual_currency, webhook_integration (required) — The type of the deleted object
  - id: string (required) — The ID of the deleted object
  - deleted_at: integer(int64) (required) — The date when the object was deleted in ms since epoch (e.g., 1658399423658)
- **Status:** public

### GET /projects/{project_id}/products/{product_id}

Get a product

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), product_id (path, required) — ID of the product (e.g., "prod1a2b3c4d5")
- **Query:** expand (query, optional) — Specifies which fields in the response should be expanded. Accepted values are: `app` (requires `project_configuration:apps:read` permission).
- **Response:**
  - object: enum: product (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - id: string (required) — The id of the product (e.g., "prod1a2b3c4d5e")
  - store_identifier: string (required) — The store product identifier (e.g., "rc_1w_199")
  - type: enum: subscription, one_time, consumable, non_consumable, non_renewing_subscription (required) — The product type
  - subscription: object, nullable — The subscription product object
  - one_time: object, nullable — The one time product object
  - created_at: integer(int64) (required) — The date when the product was created in ms since epoch (e.g., 1658399423658)
  - app_id: string (required) — The id of the app (e.g., "app1a2b3c4")
  - app: object, nullable — The app associated with the product
  - display_name: string, nullable (required) — The display name of the product (e.g., "Premium Monthly 2023")
- **Status:** public

### POST /projects/{project_id}/products/{product_id}/create_in_store

Push a product to the store

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), product_id (path, required) — ID of the product (e.g., "prod1a2b3c4d5")
- **Body:**
  - store_information: object — Store-specific information for creating the product in the store
    - duration: enum: ONE_WEEK, ONE_MONTH, TWO_MONTHS, THREE_MONTHS, SIX_MONTHS, ONE_YEAR (required) — The subscription duration period
    - subscription_group_name: string (required) — The name of the subscription group
    - subscription_group_id: string, nullable — The ID of the subscription group (optional)
- **Response:**
  - created_product: object (required)
- **Status:** public

### references/projects.md

# App

Operations about apps.

## Endpoints

### GET /projects/{project_id}/apps

Get a list of apps

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's apps. If not present / null, there is no next page (e.g., "/v2/projects/projec1a2b3c4d/apps?starting_after=app1a2b3c4d")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/projec1a2b3c4d/apps")
- **Status:** public

### POST /projects/{project_id}/apps

Create an App

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Body:**
  - name: string (required) — The name of the app
  - type: enum: amazon, app_store, mac_app_store, play_store, stripe, rc_billing, roku, paddle (required) — The platform of the app.
  - Mac App Store is disabled by default. See [Legacy Mac Apps](https://www.revenuecat.com/docs/legacy-mac-apps) for more details.
  - amazon: object — Amazon type details. Should only be used when type is amazon.
    - package_name: string (required) — The package name of the app
    - shared_secret: string — Your Amazon Developer Identity Shared Key
  - app_store: object — App Store type details. Should only be used when type is app_store.
    - bundle_id: string (required) — The bundle ID of the app
    - shared_secret: string — The shared secret of the app
    - subscription_private_key: string — PKCS /#8 In App Key downloaded from App Store Connect in PEM format. Copy the contents
    - of the file in this field. See instructions on how to get it in:
    - https://www.revenuecat.com/docs/in-app-purchase-key-configuration
    - subscription_key_id: string — In App Key id. The ID of the downloaded in app key. You can get it from App Store Connect
    - subscription_key_issuer: string — The key Issuer id. See instructions on how to obtain this in: https://www.revenuecat.com/docs/in-app-purchase-key-configuration#3-providing-the-issuer-id-to-revenuecat
    - app_store_connect_api_key: string — App Store Connect API Key downloaded from App Store Connect in PEM format. Copy the contents
    - of the file in this field. This is optional and used for advanced features like product imports.
    - app_store_connect_api_key_id: string — App Store Connect API Key ID. The ID of the downloaded API key. You can get it from App Store Connect.
    - app_store_connect_api_key_issuer: string — App Store Connect API Key Issuer ID.
    - app_store_connect_vendor_number: string — Your vendor number from App Store Connect. Required for some features like financial reports.
  - mac_app_store: object — Mac App Store type details. Should only be used when type is mac_app_store.
    - bundle_id: string (required) — The bundle ID of the app
    - shared_secret: string — The shared secret of the app
  - play_store: object — Play Store type details. Should only be used when type is play_store.
    - package_name: string (required) — The package name of the app
  - stripe: object — Stripe type details. Should only be used when type is stripe.
    - stripe_account_id: string, nullable — It needs to be connected to your RevenueCat account. It can be omitted if you only have a single Stripe account connected to your RevenueCat account.
  - rc_billing: object, nullable — Revenue Cat Billing Store type details
    - stripe_account_id: string, nullable — It needs to be connected to your RevenueCat account. It can be omitted if you only have a single Stripe account connected to your RevenueCat account.
    - app_name: string (required) — Shown in checkout, emails, and receipts sent to customers.
    - support_email: string, nullable — Used as the `reply to` address in all emails sent to customers, to allow them to receive support.  If you leave this field blank, your RevenueCat account email address will be used.
    - default_currency: enum: USD, EUR, JPY, GBP, AUD, CAD, BRL, KRW, CNY, MXN, ... (46 total) — ISO 4217 currency code (e.g., "USD")
  - roku: object, nullable — Roku Channel Store details. Should only be used when type is roku.
    - roku_api_key: string, nullable — Roku Pay API key provided on the Roku Pay Web Services page.
    - roku_channel_id: string, nullable — Channel ID provided on the Roku Channel page.
    - roku_channel_name: string, nullable — Channel name that is displayed on the Roku Channel page.
  - paddle: object, nullable — Paddle Billing details. Should only be used when type is paddle.
    - paddle_api_key: string, nullable — Paddle Server-side API key provided on the Paddle dashboard.
    - paddle_is_sandbox: boolean, nullable — [Deprecated] Whether the app is tied to the sandbox environment. (e.g., true)
    - This field is deprecated and will be removed in the future.
    - The environment is determined by the `paddle_api_key` format.
- **Response:**
  - object: enum: app (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the app (e.g., "app1a2b3c4")
  - name: string (required) — The name of the app
  - created_at: integer(int64) (required) — The date when the app was created in ms since epoch (e.g., 1658399423658)
  - type: enum: amazon, app_store, mac_app_store, play_store, stripe, rc_billing, roku, paddle, test_store (required) — The platform of the app (e.g., "app_store")
  - project_id: string (required) — The id of the project (e.g., "proj1a2b3c4")
  - amazon: object — Amazon type details
  - app_store: object — App Store type details
  - mac_app_store: object — Legacy Mac App Store type details
  - play_store: object — Play Store type details
  - stripe: object — Stripe type details
  - rc_billing: object — Revenue Cat Billing Store type details
  - roku: object — Roku Channel Store type details
  - paddle: object — Paddle Billing type details
- **Status:** public

### DELETE /projects/{project_id}/apps/{app_id}

Delete an app

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), app_id (path, required) — ID of the app (e.g., "app1ab2c3d4")
- **Response:**
  - object: enum: app, customer, entitlement, offering, package, product, virtual_currency, webhook_integration (required) — The type of the deleted object
  - id: string (required) — The ID of the deleted object
  - deleted_at: integer(int64) (required) — The date when the object was deleted in ms since epoch (e.g., 1658399423658)
- **Status:** public

### GET /projects/{project_id}/apps/{app_id}

Get an app

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), app_id (path, required) — ID of the app (e.g., "app1ab2c3d4")
- **Response:**
  - object: enum: app (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the app (e.g., "app1a2b3c4")
  - name: string (required) — The name of the app
  - created_at: integer(int64) (required) — The date when the app was created in ms since epoch (e.g., 1658399423658)
  - type: enum: amazon, app_store, mac_app_store, play_store, stripe, rc_billing, roku, paddle, test_store (required) — The platform of the app (e.g., "app_store")
  - project_id: string (required) — The id of the project (e.g., "proj1a2b3c4")
  - amazon: object — Amazon type details
  - app_store: object — App Store type details
  - mac_app_store: object — Legacy Mac App Store type details
  - play_store: object — Play Store type details
  - stripe: object — Stripe type details
  - rc_billing: object — Revenue Cat Billing Store type details
  - roku: object — Roku Channel Store type details
  - paddle: object — Paddle Billing type details
- **Status:** public

### POST /projects/{project_id}/apps/{app_id}

Update an app

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), app_id (path, required) — ID of the app (e.g., "app1ab2c3d4")
- **Body:**
  - name: string — The name of the app (e.g., "My App")
  - amazon: object — Amazon type details. Should only be used when type is amazon.
    - package_name: string — The package name of the app
    - shared_secret: string, nullable — Your Amazon Developer Identity Shared Key
  - app_store: object — App Store type details. Should only be used when type is app_store.
    - bundle_id: string — The bundle ID of the app
    - shared_secret: string, nullable — The shared secret of the app
    - subscription_private_key: string — PKCS
    - subscription_key_id: string — In App Key id. The ID of the downloaded in app key. You can get it from App Store Connect
    - subscription_key_issuer: string — The key Issuer id. See instructions on how to obtain this in https://www.revenuecat.com/docs/in-app-purchase-key-configuration#3-providing-the-issuer-id-to-revenuecat
    - app_store_connect_api_key: string — App Store Connect API Key downloaded from App Store Connect in PEM format. Copy the contents of the file in this field. This is optional and used for advanced features like product imports.
    - app_store_connect_api_key_id: string — App Store Connect API Key ID. The ID of the downloaded API key. You can get it from App Store Connect.
    - app_store_connect_api_key_issuer: string — App Store Connect API Key Issuer ID.
    - app_store_connect_vendor_number: string — Your vendor number from App Store Connect. Required for some features like financial reports.
  - mac_app_store: object — Legacy Mac App Store type details. Should only be used when type is mac_app_store.
    - bundle_id: string — The bundle ID of the app
    - shared_secret: string, nullable — The shared secret of the app
  - play_store: object — Play Store type details. Should only be used when type is play_store.
    - package_name: string (required) — The package name of the app
  - stripe: object — Stripe type details. Should only be used when type is stripe.
    - stripe_account_id: string — It needs to be connected to your RevenueCat account. It can be omitted if you only have a single Stripe account connected to your RevenueCat account.
  - rc_billing: object — Web Billing type details. Should only be used when type is rc_billing.
    - stripe_account_id: string, nullable — It needs to be connected to your RevenueCat account. It can be omitted if you only have a single Stripe account connected to your RevenueCat account.
    - app_name: string, nullable — Shown in checkout, emails, and receipts sent to customers.
    - support_email: string, nullable — Used as the `reply to` address in all emails sent to customers, to allow them to receive support. If you leave this field blank, your RevenueCat account email address will be used.
    - default_currency: enum: USD, EUR, JPY, GBP, AUD, CAD, BRL, KRW, CNY, MXN, ... (46 total) — ISO 4217 currency code (e.g., "USD")
  - roku: object — Roku Channel Store type details. Should only be used when type is roku.
    - roku_api_key: string, nullable — Roku Pay API key provided on the Roku Pay Web Services page.
    - roku_channel_id: string, nullable — Channel ID provided on the Roku Channel page.
    - roku_channel_name: string, nullable — Channel name that is displayed on the Roku Channel page.
  - paddle: object — Paddle Billing type details. Should only be used when type is paddle.
    - paddle_api_key: string, nullable — Paddle Server-side API key provided on the Paddle dashboard.
    - paddle_is_sandbox: boolean — Whether the app is tied to the sandbox environment. (e.g., true)
- **Response:**
  - object: enum: app (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the app (e.g., "app1a2b3c4")
  - name: string (required) — The name of the app
  - created_at: integer(int64) (required) — The date when the app was created in ms since epoch (e.g., 1658399423658)
  - type: enum: amazon, app_store, mac_app_store, play_store, stripe, rc_billing, roku, paddle, test_store (required) — The platform of the app (e.g., "app_store")
  - project_id: string (required) — The id of the project (e.g., "proj1a2b3c4")
  - amazon: object — Amazon type details
  - app_store: object — App Store type details
  - mac_app_store: object — Legacy Mac App Store type details
  - play_store: object — Play Store type details
  - stripe: object — Stripe type details
  - rc_billing: object — Revenue Cat Billing Store type details
  - roku: object — Roku Channel Store type details
  - paddle: object — Paddle Billing type details
- **Status:** public

### GET /projects/{project_id}/apps/{app_id}/public_api_keys

Get a list of the public API keys of an app

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), app_id (path, required) — ID of the app (e.g., "app1ab2c3d4")
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the app's public API keys. If not present / null, there is no next page (e.g., "/v2/projects/projec1a2b3c4d/apps/app1a2b3c4d/public_api_keys?starting_after=pub1a2b3c4d")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/projec1a2b3c4d/apps/app1a2b3c4d/public_api_keys")
- **Status:** public

### GET /projects/{project_id}/apps/{app_id}/store_kit_config

Get the StoreKit configuration for an app

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), app_id (path, required) — ID of the app (e.g., "app1ab2c3d4")
- **Response:**
  - object: enum: store_kit_config_file (required) — String representing the object's type. Objects of the same type share the same value.
  - contents: object (required) — Contents of the StoreKit config file
- **Status:** public

# Project

Operations about projects.

## Endpoints

### GET /projects

Get a list of projects

- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the projects. If not present / null, there is no next page (e.g., "/v2/projects?starting_after=projab21dac")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects")
- **Status:** public

### POST /projects

Creates a new project

- **Body:**
  - name: string (required) — The name of the project
- **Response:**
  - object: enum: project (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the project (e.g., "proj1ab2c3d4")
  - name: string (required) — The name of the project (e.g., "MagicWeather")
  - created_at: integer(int64) (required) — The date when the project was created in ms since epoch (e.g., 1658399423658)
  - icon_url: string, nullable — The URL of the project's icon (small size) (e.g., "https://www.appatar.io/abc123/small")
  - icon_url_large: string, nullable — The URL of the project's icon (large size) (e.g., "https://www.appatar.io/abc123/large")
- **Status:** public

### references/purchases.md

# Purchase

Operations about purchases.

## Endpoints

### GET /projects/{project_id}/purchases

Search one-time purchases by store purchase identifier

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** store_purchase_identifier (query, required) — Store ID associated with the one-time purchase.
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's purchases. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/purchases?starting_after=purc1a2b3c4d5e")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/purchases")
- **Status:** public

### GET /projects/{project_id}/purchases/{purchase_id}

Get a purchase

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), purchase_id (path, required) — ID of the purchase (e.g., "purc1a2b3c4d5e")
- **Response:**
  - object: enum: purchase (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the purchase (e.g., "purch1a2b3c4d5e")
  - customer_id: string (required) — The id of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - original_customer_id: string (required) — The ID of the original customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - product_id: string (required) — The ID of the product that was purchased (e.g., "prod1a2b3c4d5e")
  - purchased_at: integer(int64) (required) — The date when the purchase was made in ms since epoch (e.g., 1658399423658)
  - revenue_in_usd: object (required) — The revenue generated by the purchase in USD
  - quantity: integer (required) — The quantity of the product purchased in one transaction (e.g., 1)
  - status: enum: owned, refunded (required) — The status of a purchase (e.g., "owned")
  - presented_offering_id: string, nullable (required) — The ID of the offering the customer saw when they did the purchase (e.g., "ofrnge1a2b3c4d5")
  - entitlements: object (required)
  - environment: enum: production, sandbox (required) — The store environment (e.g., "production")
  - store: enum: amazon, app_store, mac_app_store, play_store, promotional, stripe, rc_billing (required) — Store the purchase belongs to (e.g., "amazon")
  - store_purchase_identifier: string (required) — The store purchase identifier (e.g., 12345678)
  - ownership: enum: purchased, family_shared (required) — Ownership of the purchase
  - country: enum: , AF, AL, DZ, AS, AD, AO, AI, AQ, AG, ... (250 total), nullable — Billing country in ISO alpha 2 code (e.g., "US")
- **Status:** public

### POST /projects/{project_id}/purchases/{purchase_id}/actions/refund

Refund a Web Billing purchase

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), purchase_id (path, required) — ID of the purchase (e.g., "purc1a2b3c4d5e")
- **Response:**
  - object: enum: purchase (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The id of the purchase (e.g., "purch1a2b3c4d5e")
  - customer_id: string (required) — The id of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - original_customer_id: string (required) — The ID of the original customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - product_id: string (required) — The ID of the product that was purchased (e.g., "prod1a2b3c4d5e")
  - purchased_at: integer(int64) (required) — The date when the purchase was made in ms since epoch (e.g., 1658399423658)
  - revenue_in_usd: object (required) — The revenue generated by the purchase in USD
  - quantity: integer (required) — The quantity of the product purchased in one transaction (e.g., 1)
  - status: enum: owned, refunded (required) — The status of a purchase (e.g., "owned")
  - presented_offering_id: string, nullable (required) — The ID of the offering the customer saw when they did the purchase (e.g., "ofrnge1a2b3c4d5")
  - entitlements: object (required)
  - environment: enum: production, sandbox (required) — The store environment (e.g., "production")
  - store: enum: amazon, app_store, mac_app_store, play_store, promotional, stripe, rc_billing (required) — Store the purchase belongs to (e.g., "amazon")
  - store_purchase_identifier: string (required) — The store purchase identifier (e.g., 12345678)
  - ownership: enum: purchased, family_shared (required) — Ownership of the purchase
  - country: enum: , AF, AL, DZ, AS, AD, AO, AI, AQ, AG, ... (250 total), nullable — Billing country in ISO alpha 2 code (e.g., "US")
- **Status:** public

### GET /projects/{project_id}/purchases/{purchase_id}/entitlements

Get a list of entitlements associated with a purchase

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), purchase_id (path, required) — ID of the purchase (e.g., "purc1a2b3c4d5e")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's entitlements. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/entitlements?starting_after=entlab21dac")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/entitlements")
- **Status:** public

### references/rate-limits.md

# Rate Limits

API v2 uses rate limiting to prevent abuse. Rate limits are configured per domain, and all endpoints within the same domain share the same rate limit.

## Rate Limits by Domain

| Domain | Rate Limit (requests per minute) |
|--------|-----------------------------------|
| Customer Information | 480 |
| Charts & Metrics | 5 |
| Project Configuration | 60 |
| Virtual Currencies - Create Transaction | 480 |

Each endpoint belongs to one of these domains. The rate limit applies per API key (for app-level keys) or per developer (for developer-level keys).

## Rate Limit Headers

We will return the following headers on all successful requests:

* `RevenueCat-Rate-Limit-Current-Usage`: the number of executed requests for the current rate limiting period, including the current request. The rate limiting period is one minute.
* `RevenueCat-Rate-Limit-Current-Limit`: the limit in requests per minute for this endpoint

If you reach the rate limit, as indicated by a 429 error code, we will also include the following header:

* `Retry-After`: the number of seconds to wait until you can retry this request.

Below is an example of the response body that will be sent when the rate limit is reached. The value of the `backoff_ms` field corresponds to the `Retry-After`` header but specified in milliseconds.

```
{
  "type": "rate_limit_error",
  "message": "Rate limit exceeded",
  "retryable": true,
  "doc_url": "https://errors.rev.cat/rate-limit-error",
  "backoff_ms": 1000
}
```

### references/subscriptions.md

# Subscription

Operations about subscriptions.

## Endpoints

### GET /projects/{project_id}/subscriptions

Search subscriptions by store subscription identifier

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** store_subscription_identifier (query, required) — Store ID associated with the subscription for the current or next period.
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the customer's subscriptions. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/subscriptions?starting_after=sub1a2b3c4d")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/customers/19b8de26-77c1-49f1-aa18-019a391603e2/subscriptions")
- **Status:** public

### GET /projects/{project_id}/subscriptions/{subscription_id}

Get a subscription

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), subscription_id (path, required) — ID of the subscription (e.g., "sub1a2b3c4d5e")
- **Response:**
  - object: enum: subscription (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The ID of the subscription (generated by RevenueCat) (e.g., "sub1ab2c3d4e5")
  - customer_id: string (required) — The ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - original_customer_id: string (required) — The ID of the original customer. Relevant for subscriptions that were transferred from one customer to another (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - product_id: string, nullable (required) — The RevenueCat ID of the product that the customer is subscribed to. Exists for all store types except for promotional. (e.g., "prod1a2b3c4d5e")
  - starts_at: integer(int64) (required) — The date when the subscription originally started in ms since epoch (e.g., 1658399423658)
  - current_period_starts_at: integer(int64) (required) — The date when the subscription billing period started in ms since epoch (e.g., 1658399423658)
  - current_period_ends_at: integer(int64), nullable (required) — The date when the subscription billing period is expected to end in ms since epoch. Can be null if the subscription is paused until an indefinite date. (e.g., 1658399423658)
  - ends_at: integer(int64), nullable (required) — The date when the latest subscription billing period is expected to end in ms since epoch. It will only be different from `current_period_ends_at` if `auto_renewal_status` is `has_already_renewed`, in which case it indicates the end of the next billing period. Can be null if the subscription is paused until an indefinite date. (e.g., 1658399423658)
  - gives_access: boolean (required) — Determines whether the customer should currently be provided access to the entitlements associated with the subscription (e.g., true)
  - pending_payment: boolean (required) — Determines whether there is a pending payment associated with the subscription (e.g., true)
  - auto_renewal_status: enum: will_renew, will_not_renew, will_change_product, will_pause, requires_price_increase_consent, has_already_renewed (required) — The auto renewal status of a subscription.<br><br>Possible values:<br>• `will_renew`: the subscription is currently set to automatically renew<br>• `will_not_renew`: the subscription is currently set to expire at the end of the period<br>• `will_change_product`: the subscription is currently set to change product at the end of the period (which might start a new subscription)<br>• `will_pause`: the subscription is currently set to pause at the end of the current period<br>• `requires_price_increase_consent`: the subscription will expire at the end of the current period unless the customer consents to the price increase<br>• `has_already_renewed`: the customer has already been charged for the upcoming renewal (so the renewal will take place even if the customer opts out of auto-renewal before the end of the period) (e.g., "will_renew")
  - status: enum: trialing, active, expired, in_grace_period, in_billing_retry, paused, unknown, incomplete (required) — The status of a subscription. Please note that additional states might be added in the future. To determine whether or not a subscription currently provides access to any associated entitlements, use the _gives_access_ field.<br><br>Possible values:<br>• `trialing`: the subscription is in a free trial period<br>• `active`: the subscription is active, in a paid period<br>• `expired`: the subscription is expired and no longer active<br>• `in_grace_period`: the subscription is past its regular expiry date and experienced a billing issue, but is currently still in an access-granting grace period<br>• `in_billing_retry`: the subscription has experienced a billing issue. Billing is being retried, access is suspended.-paused: the subscription is currently paused and should not provide access.<br>• `unknown`: the subscription is in an unknown state. Refer to the _gives_access_ field to determine whether or not to grant access.<br>• `incomplete`: the subscription is in an incomplete state, maybe due to incorrect billing details or because it's scheduled to start in the future. (e.g., "trialing")
  - total_revenue_in_usd: object (required) — Total revenue generated by a subscription in USD
  - presented_offering_id: string, nullable (required) — The ID of the offering the customer saw when purchasing the subscription (e.g., "ofrnge1a2b3c4d5")
  - entitlements: object (required)
  - environment: enum: production, sandbox (required) — The store environment
  - store: enum: amazon, app_store, mac_app_store, play_store, promotional, stripe, rc_billing (required) — Store the subscription belongs to (e.g., "amazon")
  - store_subscription_identifier: string (required) — The subscription identifier as per the store (e.g, for Apple App Store, the `transaction_id` of the latest transaction of the subscription, or for Google Play Store, the Order ID of the last renewal of the subscription) (e.g., 12345678)
  - ownership: enum: purchased, family_shared (required) — Ownership of the subscription
  - pending_changes: object, nullable — Indicates pending product changes. Present if the `auto_renewal_status` is `will_change_product`.
  - country: enum: , AF, AL, DZ, AS, AD, AO, AI, AQ, AG, ... (250 total), nullable — Billing country in ISO alpha 2 code (e.g., "US")
  - management_url: string, nullable (required) — The URL to manage the subscription (e.g., "https://apps.apple.com/account/subscriptions")
- **Status:** public

### POST /projects/{project_id}/subscriptions/{subscription_id}/actions/cancel

Cancel an active Web Billing subscription

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), subscription_id (path, required) — ID of the subscription (e.g., "sub1a2b3c4d5e")
- **Response:**
  - object: enum: subscription (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The ID of the subscription (generated by RevenueCat) (e.g., "sub1ab2c3d4e5")
  - customer_id: string (required) — The ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - original_customer_id: string (required) — The ID of the original customer. Relevant for subscriptions that were transferred from one customer to another (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - product_id: string, nullable (required) — The RevenueCat ID of the product that the customer is subscribed to. Exists for all store types except for promotional. (e.g., "prod1a2b3c4d5e")
  - starts_at: integer(int64) (required) — The date when the subscription originally started in ms since epoch (e.g., 1658399423658)
  - current_period_starts_at: integer(int64) (required) — The date when the subscription billing period started in ms since epoch (e.g., 1658399423658)
  - current_period_ends_at: integer(int64), nullable (required) — The date when the subscription billing period is expected to end in ms since epoch. Can be null if the subscription is paused until an indefinite date. (e.g., 1658399423658)
  - ends_at: integer(int64), nullable (required) — The date when the latest subscription billing period is expected to end in ms since epoch. It will only be different from `current_period_ends_at` if `auto_renewal_status` is `has_already_renewed`, in which case it indicates the end of the next billing period. Can be null if the subscription is paused until an indefinite date. (e.g., 1658399423658)
  - gives_access: boolean (required) — Determines whether the customer should currently be provided access to the entitlements associated with the subscription (e.g., true)
  - pending_payment: boolean (required) — Determines whether there is a pending payment associated with the subscription (e.g., true)
  - auto_renewal_status: enum: will_renew, will_not_renew, will_change_product, will_pause, requires_price_increase_consent, has_already_renewed (required) — The auto renewal status of a subscription.<br><br>Possible values:<br>• `will_renew`: the subscription is currently set to automatically renew<br>• `will_not_renew`: the subscription is currently set to expire at the end of the period<br>• `will_change_product`: the subscription is currently set to change product at the end of the period (which might start a new subscription)<br>• `will_pause`: the subscription is currently set to pause at the end of the current period<br>• `requires_price_increase_consent`: the subscription will expire at the end of the current period unless the customer consents to the price increase<br>• `has_already_renewed`: the customer has already been charged for the upcoming renewal (so the renewal will take place even if the customer opts out of auto-renewal before the end of the period) (e.g., "will_renew")
  - status: enum: trialing, active, expired, in_grace_period, in_billing_retry, paused, unknown, incomplete (required) — The status of a subscription. Please note that additional states might be added in the future. To determine whether or not a subscription currently provides access to any associated entitlements, use the _gives_access_ field.<br><br>Possible values:<br>• `trialing`: the subscription is in a free trial period<br>• `active`: the subscription is active, in a paid period<br>• `expired`: the subscription is expired and no longer active<br>• `in_grace_period`: the subscription is past its regular expiry date and experienced a billing issue, but is currently still in an access-granting grace period<br>• `in_billing_retry`: the subscription has experienced a billing issue. Billing is being retried, access is suspended.-paused: the subscription is currently paused and should not provide access.<br>• `unknown`: the subscription is in an unknown state. Refer to the _gives_access_ field to determine whether or not to grant access.<br>• `incomplete`: the subscription is in an incomplete state, maybe due to incorrect billing details or because it's scheduled to start in the future. (e.g., "trialing")
  - total_revenue_in_usd: object (required) — Total revenue generated by a subscription in USD
  - presented_offering_id: string, nullable (required) — The ID of the offering the customer saw when purchasing the subscription (e.g., "ofrnge1a2b3c4d5")
  - entitlements: object (required)
  - environment: enum: production, sandbox (required) — The store environment
  - store: enum: amazon, app_store, mac_app_store, play_store, promotional, stripe, rc_billing (required) — Store the subscription belongs to (e.g., "amazon")
  - store_subscription_identifier: string (required) — The subscription identifier as per the store (e.g, for Apple App Store, the `transaction_id` of the latest transaction of the subscription, or for Google Play Store, the Order ID of the last renewal of the subscription) (e.g., 12345678)
  - ownership: enum: purchased, family_shared (required) — Ownership of the subscription
  - pending_changes: object, nullable — Indicates pending product changes. Present if the `auto_renewal_status` is `will_change_product`.
  - country: enum: , AF, AL, DZ, AS, AD, AO, AI, AQ, AG, ... (250 total), nullable — Billing country in ISO alpha 2 code (e.g., "US")
  - management_url: string, nullable (required) — The URL to manage the subscription (e.g., "https://apps.apple.com/account/subscriptions")
- **Status:** public

### POST /projects/{project_id}/subscriptions/{subscription_id}/actions/refund

Refund an active Web Billing subscription

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), subscription_id (path, required) — ID of the subscription (e.g., "sub1a2b3c4d5e")
- **Response:**
  - object: enum: subscription (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The ID of the subscription (generated by RevenueCat) (e.g., "sub1ab2c3d4e5")
  - customer_id: string (required) — The ID of the customer (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - original_customer_id: string (required) — The ID of the original customer. Relevant for subscriptions that were transferred from one customer to another (e.g., "19b8de26-77c1-49f1-aa18-019a391603e2")
  - product_id: string, nullable (required) — The RevenueCat ID of the product that the customer is subscribed to. Exists for all store types except for promotional. (e.g., "prod1a2b3c4d5e")
  - starts_at: integer(int64) (required) — The date when the subscription originally started in ms since epoch (e.g., 1658399423658)
  - current_period_starts_at: integer(int64) (required) — The date when the subscription billing period started in ms since epoch (e.g., 1658399423658)
  - current_period_ends_at: integer(int64), nullable (required) — The date when the subscription billing period is expected to end in ms since epoch. Can be null if the subscription is paused until an indefinite date. (e.g., 1658399423658)
  - ends_at: integer(int64), nullable (required) — The date when the latest subscription billing period is expected to end in ms since epoch. It will only be different from `current_period_ends_at` if `auto_renewal_status` is `has_already_renewed`, in which case it indicates the end of the next billing period. Can be null if the subscription is paused until an indefinite date. (e.g., 1658399423658)
  - gives_access: boolean (required) — Determines whether the customer should currently be provided access to the entitlements associated with the subscription (e.g., true)
  - pending_payment: boolean (required) — Determines whether there is a pending payment associated with the subscription (e.g., true)
  - auto_renewal_status: enum: will_renew, will_not_renew, will_change_product, will_pause, requires_price_increase_consent, has_already_renewed (required) — The auto renewal status of a subscription.<br><br>Possible values:<br>• `will_renew`: the subscription is currently set to automatically renew<br>• `will_not_renew`: the subscription is currently set to expire at the end of the period<br>• `will_change_product`: the subscription is currently set to change product at the end of the period (which might start a new subscription)<br>• `will_pause`: the subscription is currently set to pause at the end of the current period<br>• `requires_price_increase_consent`: the subscription will expire at the end of the current period unless the customer consents to the price increase<br>• `has_already_renewed`: the customer has already been charged for the upcoming renewal (so the renewal will take place even if the customer opts out of auto-renewal before the end of the period) (e.g., "will_renew")
  - status: enum: trialing, active, expired, in_grace_period, in_billing_retry, paused, unknown, incomplete (required) — The status of a subscription. Please note that additional states might be added in the future. To determine whether or not a subscription currently provides access to any associated entitlements, use the _gives_access_ field.<br><br>Possible values:<br>• `trialing`: the subscription is in a free trial period<br>• `active`: the subscription is active, in a paid period<br>• `expired`: the subscription is expired and no longer active<br>• `in_grace_period`: the subscription is past its regular expiry date and experienced a billing issue, but is currently still in an access-granting grace period<br>• `in_billing_retry`: the subscription has experienced a billing issue. Billing is being retried, access is suspended.-paused: the subscription is currently paused and should not provide access.<br>• `unknown`: the subscription is in an unknown state. Refer to the _gives_access_ field to determine whether or not to grant access.<br>• `incomplete`: the subscription is in an incomplete state, maybe due to incorrect billing details or because it's scheduled to start in the future. (e.g., "trialing")
  - total_revenue_in_usd: object (required) — Total revenue generated by a subscription in USD
  - presented_offering_id: string, nullable (required) — The ID of the offering the customer saw when purchasing the subscription (e.g., "ofrnge1a2b3c4d5")
  - entitlements: object (required)
  - environment: enum: production, sandbox (required) — The store environment
  - store: enum: amazon, app_store, mac_app_store, play_store, promotional, stripe, rc_billing (required) — Store the subscription belongs to (e.g., "amazon")
  - store_subscription_identifier: string (required) — The subscription identifier as per the store (e.g, for Apple App Store, the `transaction_id` of the latest transaction of the subscription, or for Google Play Store, the Order ID of the last renewal of the subscription) (e.g., 12345678)
  - ownership: enum: purchased, family_shared (required) — Ownership of the subscription
  - pending_changes: object, nullable — Indicates pending product changes. Present if the `auto_renewal_status` is `will_change_product`.
  - country: enum: , AF, AL, DZ, AS, AD, AO, AI, AQ, AG, ... (250 total), nullable — Billing country in ISO alpha 2 code (e.g., "US")
  - management_url: string, nullable (required) — The URL to manage the subscription (e.g., "https://apps.apple.com/account/subscriptions")
- **Status:** public

### GET /projects/{project_id}/subscriptions/{subscription_id}/authenticated_management_url

Get an authenticated Web Billing customer portal URL

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), subscription_id (path, required) — ID of the subscription (e.g., "sub1a2b3c4d5e")
- **Response:**
  - object: enum: authenticated_management_url (required) — String representing the object's type. Objects of the same type share the same value.
  - management_url: string (required) — A secure, single-use URL that provides temporary access to the customer portal for a specific customer. This URL can only be used once and expires after use. (e.g., "https://billing.revenuecat.com/app1a2b3c4/sub1ab2c3d4e5?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9")
- **Status:** public

### GET /projects/{project_id}/subscriptions/{subscription_id}/entitlements

Get a list of entitlements associated with a subscription

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), subscription_id (path, required) — ID of the subscription (e.g., "sub1a2b3c4d5e")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's entitlements. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/entitlements?starting_after=entlab21dac")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/entitlements")
- **Status:** public

### GET /projects/{project_id}/subscriptions/{subscription_id}/transactions

Get a Play Store or App Store subscription's transactions

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), subscription_id (path, required) — ID of the subscription (e.g., "sub1a2b3c4d5e")
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the projects. If not present / null, there is no next page (e.g., "/v2/projects/proj123/subscriptions/sub123/transactions?starting_after=GPA.0000-0000-0000-00000")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj123/subscriptions/sub123/transactions")
- **Status:** public

### POST /projects/{project_id}/subscriptions/{subscription_id}/transactions/{transaction_id}/actions/refund

Refund a Play Store subscription's transaction

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), subscription_id (path, required) — ID of the subscription (e.g., "sub1a2b3c4d5e"), transaction_id (path, required) — Identifier of the transaction in the store (e.g., "GPA.000-000-000-000")
- **Response:**
  - object: enum: subscription_transaction (required) — String representing the object's type. Objects of the same type share the same value.
  - id: string (required) — The ID of the subscription transaction in the store (e.g., "GPA.0000-0000-0000-00000")
  - purchased_at: integer(int64) (required) — The date of the transaction in ms since epoch (e.g., 1658399423658)
  - product_store_identifier: string — The store identifier of the purchased product (e.g., "com.example.product")
  - expiration_date: integer(int64), nullable — The expiration date of the transaction in ms since epoch (e.g., 1658399423658)
  - effective_expiration_date: integer(int64), nullable — The effective expiration date of the transaction in ms since epoch, including potential grace period (e.g., 1658399423658)
- **Status:** public

### references/virtual-currencies.md

# Virtual Currency

Operations about virtual currencies.

## Endpoints

### GET /projects/{project_id}/virtual_currencies

Get a list of virtual currencies

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Query:** starting_after (query, optional) (e.g., "ent12354"), limit (query, optional, default: 20) (e.g., 10)
- **Response:**
  - object: enum: list (required) — String representing the object's type. Objects of the same type share the same value. Always has the value `list`.
  - items: array (required) — Details about each object.
  - next_page: string, nullable (required) — URL to access the next page of the project's virtual currencies. If not present / null, there is no next page (e.g., "/v2/projects/proj1ab2c3d4/virtual_currencies?starting_after=GLD")
  - url: string (required) — The URL where this list can be accessed. (e.g., "/v2/projects/proj1ab2c3d4/virtual_currencies")
- **Status:** public

### POST /projects/{project_id}/virtual_currencies

Create a virtual currency

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4")
- **Body:**
  - code: string (required) — The unique code for this virtual currency (e.g., "GLD")
  - name: string (required) — The display name of the virtual currency (e.g., "Gold")
  - description: string, nullable — Description of the virtual currency (e.g., "Gold currency used in the game")
  - product_grants: array, nullable — Product grants that define how products grant this virtual currency
- **Response:**
  - object: enum: virtual_currency (required) — String representing the object's type. Objects of the same type share the same value.
  - project_id: string (required) — ID of the project to which the virtual currency belongs (e.g., "proj1ab2c3d4")
  - code: string (required) — The unique code for this virtual currency (e.g., "GLD")
  - name: string (required) — The display name of the virtual currency (e.g., "Gold")
  - created_at: integer(int64) (required) — The date the virtual currency was created at in ms since epoch (e.g., 1658399423658)
  - description: string, nullable — Description of the virtual currency (e.g., "Gold currency used in the game")
  - product_grants: array, nullable — The grants that define how products grant this virtual currency
- **Status:** public

### DELETE /projects/{project_id}/virtual_currencies/{virtual_currency_code}

Delete a virtual currency

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), virtual_currency_code (path, required) — The virtual currency code
- **Response:**
  - object: enum: app, customer, entitlement, offering, package, product, virtual_currency, webhook_integration (required) — The type of the deleted object
  - id: string (required) — The ID of the deleted object
  - deleted_at: integer(int64) (required) — The date when the object was deleted in ms since epoch (e.g., 1658399423658)
- **Status:** public

### GET /projects/{project_id}/virtual_currencies/{virtual_currency_code}

Get a virtual currency

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), virtual_currency_code (path, required) — The virtual currency code
- **Response:**
  - object: enum: virtual_currency (required) — String representing the object's type. Objects of the same type share the same value.
  - project_id: string (required) — ID of the project to which the virtual currency belongs (e.g., "proj1ab2c3d4")
  - code: string (required) — The unique code for this virtual currency (e.g., "GLD")
  - name: string (required) — The display name of the virtual currency (e.g., "Gold")
  - created_at: integer(int64) (required) — The date the virtual currency was created at in ms since epoch (e.g., 1658399423658)
  - description: string, nullable — Description of the virtual currency (e.g., "Gold currency used in the game")
  - product_grants: array, nullable — The grants that define how products grant this virtual currency
- **Status:** public

### POST /projects/{project_id}/virtual_currencies/{virtual_currency_code}

Update a virtual currency

- **Params:** project_id (path, required) — ID of the project (e.g., "proj1ab2c3d4"), virtual_currency_code (path, required) — The virtual currency code
- **Body:**
  - name: string — The display name of the virtual currency (e.g., "Gold")
  - description: string, nullable — Description of the virtual currency (e.g., "Gold currency used in the game")
  - product_grants: array, nullable — Product grants that define how products grant this virtual currency
- **Response:**
  - object: enum: virtual_currency (required) — String representing the object's type. Objects of the same type share the same value.
  - project_id: string (required) — ID of the project to which the virtual currency belongs (e.g., "proj1ab2c3d4")
  - code: string (required) — The unique code for this virtual currency (e.g., "GLD")
  - name: string (required) — The display name of the virtual currency (e.g., "Gold")
  - created_at: integer(int64) (required) — The date the virtual currency was created at in ms since epoch (e.g., 1658399423658)
  - description: string, nullable — Description of the virtual currency (e.g., "Gold currency used in the game")
  - product_grants: array, nullable — The grants that define how products grant this virtual currency
- **Status:** public


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeiting",
  "slug": "revenuecat",
  "displayName": "RevenueCat",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770239553187,
    "commit": "https://github.com/clawdbot/skills/commit/ba555220257d13c3b8d97cca12952ea4798bc3e0"
  },
  "history": []
}
```

### scripts/rc-api.sh

```shell
#!/usr/bin/env bash
# RevenueCat REST API v2 wrapper
# Requires: RC_API_KEY environment variable

set -euo pipefail

if [[ -z "${RC_API_KEY:-}" ]]; then
  echo "Error: RC_API_KEY not set" >&2
  exit 1
fi

if [[ $# -lt 1 ]]; then
  echo "Usage: rc-api.sh <endpoint>" >&2
  echo "Example: rc-api.sh /projects" >&2
  exit 1
fi

ENDPOINT="$1"
BASE_URL="https://api.revenuecat.com/v2"

curl -s -X GET "${BASE_URL}${ENDPOINT}" \
  -H "Authorization: Bearer ${RC_API_KEY}" \
  -H "Content-Type: application/json"
```

