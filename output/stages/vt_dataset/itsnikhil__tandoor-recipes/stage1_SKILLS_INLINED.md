---
name: tandoor-recipes
description: Manage recipes, meal plans, and shopping lists in Tandoor Recipe Manager. Use when the user wants to create recipes, plan meals, search for recipes, or manage their shopping list.
metadata: { "openclaw": { "emoji": "🍽️", "requires": { "bins": ["node"], "env": ["TANDOOR_URL", "TANDOOR_API_TOKEN"] }, "primaryEnv": "TANDOOR_API_TOKEN" } }
---

# Tandoor Recipe Manager

Interact with the user's Tandoor Recipe Manager to manage recipes, meal plans, and shopping lists.

## How to Use

**Required env vars:** `TANDOOR_URL` (Tandoor instance URL) and `TANDOOR_API_TOKEN`

```bash
node ./scripts/tandoor.js <command> [args...]
```

---

## What You Can Do

### 🔍 Find Recipes

**Search by name:**
```bash
node ./scripts/tandoor.js search-recipes "pasta"
node ./scripts/tandoor.js search-recipes "chicken" 20  # limit to 20 results
```

**Get full recipe details:**
```bash
node ./scripts/tandoor.js get-recipe 42
```

---

### 📅 Meal Planning

**See available meal types (Breakfast, Lunch, Dinner, etc.):**
```bash
node ./scripts/tandoor.js get-meal-types
```

**Add a recipe to the meal plan:**
```bash
node ./scripts/tandoor.js add-to-meal-plan <recipe_id> "<meal_type>" "<YYYY-MM-DD>"
# Example: Add recipe 42 as Dinner on Feb 10th
node ./scripts/tandoor.js add-to-meal-plan 42 "Dinner" "2025-02-10"
```

**View meal plans for a date range:**
```bash
node ./scripts/tandoor.js get-meal-plans "2025-02-08" "2025-02-14"
```

---

### 🛒 Shopping List

**View current shopping list:**
```bash
node ./scripts/tandoor.js get-shopping-list
node ./scripts/tandoor.js get-shopping-list "true"   # show checked items
node ./scripts/tandoor.js get-shopping-list "both"   # show all
```

**Add an item to the shopping list:**
```bash
node ./scripts/tandoor.js add-shopping-item "<food>" "<amount>" "<unit>" "[note]"
# Example:
node ./scripts/tandoor.js add-shopping-item "Chicken Breast" "500" "g" "For stir fry"
```

**Check off an item:**
```bash
node ./scripts/tandoor.js check-shopping-item <item_id>
```

**Remove an item:**
```bash
node ./scripts/tandoor.js remove-shopping-item <item_id>
```

---

### ➕ Create New Recipes

```bash
node ./scripts/tandoor.js create-recipe "<name>" "<ingredients>" "<instructions>" [servings]
```

Example:
```bash
node ./scripts/tandoor.js create-recipe "Grilled Cheese" \
  "2 slices bread
2 slices cheese
1 tbsp butter" \
  "1. Butter the bread
2. Add cheese between slices
3. Grill until golden brown" \
  2
```

---

### 📚 Browse Reference Data

```bash
node ./scripts/tandoor.js get-keywords          # all keywords
node ./scripts/tandoor.js get-keywords "italian" # search keywords
node ./scripts/tandoor.js get-foods "chicken"    # search foods
node ./scripts/tandoor.js get-units              # all units
```

---

## Workflows

### Plan Dinner for the Week

1. **Search for recipes** the user might enjoy:
   ```bash
   node ./scripts/tandoor.js search-recipes "chicken"
   ```
2. **Note the recipe IDs** from the results
3. **Get available meal types** (to confirm "Dinner" exists):
   ```bash
   node ./scripts/tandoor.js get-meal-types
   ```
4. **Add each recipe to a day** (repeat for each day):
   ```bash
   node ./scripts/tandoor.js add-to-meal-plan 42 "Dinner" "2025-02-10"
   node ./scripts/tandoor.js add-to-meal-plan 15 "Dinner" "2025-02-11"
   # ... continue for each day
   ```

---

### Check Today's Meal Plan

1. **Get today's meal plans**:
   ```bash
   node ./scripts/tandoor.js get-meal-plans "2025-02-08"
   ```
2. **If user wants recipe details**, get the full recipe:
   ```bash
   node ./scripts/tandoor.js get-recipe <recipe_id>
   ```

---

### Add Recipe Ingredients to Shopping List

1. **Get the recipe details** to see all ingredients:
   ```bash
   node ./scripts/tandoor.js get-recipe <recipe_id>
   ```
2. **Parse the ingredients** from the response (look at `steps[].ingredients[]`)
3. **Add each ingredient** to the shopping list:
   ```bash
   node ./scripts/tandoor.js add-shopping-item "Chicken Breast" "500" "g"
   node ./scripts/tandoor.js add-shopping-item "Onion" "2" "piece"
   # ... continue for each ingredient
   ```

---

### Create and Schedule a New Recipe

1. **Create the recipe**:
   ```bash
   node ./scripts/tandoor.js create-recipe "Pasta Carbonara" \
     "200g spaghetti
   100g pancetta
   2 eggs
   50g parmesan" \
     "1. Cook pasta
   2. Fry pancetta
   3. Mix eggs with parmesan
   4. Combine all and serve" \
     2
   ```
2. **Note the recipe ID** from the response
3. **Add to meal plan**:
   ```bash
   node ./scripts/tandoor.js add-to-meal-plan <new_recipe_id> "Dinner" "2025-02-12"
   ```

---

### Clear Checked Items from Shopping List

1. **View checked items**:
   ```bash
   node ./scripts/tandoor.js get-shopping-list "true"
   ```
2. **Remove each checked item** by ID:
   ```bash
   node ./scripts/tandoor.js remove-shopping-item <item_id>
   ```

---

## Troubleshooting

**"Food not found" or "Unit not found"**  
Search for the correct name in Tandoor first:
```bash
node ./scripts/tandoor.js get-foods "chicken"
node ./scripts/tandoor.js get-units "gram"
```

**"Meal type not found"**  
Run `get-meal-types` to see exact names (case-insensitive match).

## [Additional Markdown]

### references/API.md

# Tandoor API Quick Reference

Base URL: `${TANDOOR_URL}/api/`  
Auth: `Authorization: Bearer ${TANDOOR_API_TOKEN}`

## Endpoints

| Endpoint | Methods | Description |
|----------|---------|-------------|
| `/api/recipe/` | GET, POST | List/create recipes |
| `/api/recipe/{id}/` | GET, PATCH, DELETE | Recipe details |
| `/api/meal-plan/` | GET, POST | List/create meal plans |
| `/api/meal-plan/{id}/` | GET, PATCH, DELETE | Meal plan entry |
| `/api/meal-type/` | GET | Available meal types |
| `/api/keyword/` | GET | Recipe keywords |
| `/api/food/` | GET | Available foods |
| `/api/unit/` | GET | Available units |
| `/api/shopping-list-entry/` | GET, POST | Shopping list |
| `/api/shopping-list-entry/{id}/` | GET, PATCH, DELETE | Shopping item |

## Common Query Parameters

### `/api/recipe/`
- `query` - Search by name (fuzzy match)
- `keywords_or` - Filter by keyword ID (repeatable)
- `foods_or` - Filter by food ID (repeatable)
- `rating` - Minimum rating (0-5)
- `page_size` - Results per page (default: 10)

### `/api/meal-plan/`
- `from_date` - Start date filter (YYYY-MM-DD)
- `to_date` - End date filter (YYYY-MM-DD)
- `meal_type` - Meal type ID

### `/api/shopping-list-entry/`
- `checked` - Filter: "true", "false", "both", "recent"

### `/api/keyword/`, `/api/food/`
- `query` - Search by name
- `root` - Get first-level children (0 for root)
- `tree` - Get all children in tree

## Request Body Formats

### Create Recipe
```json
{
  "name": "string",
  "description": "string (optional)",
  "servings": number,
  "steps": [{
    "instruction": "string",
    "ingredients": [{
      "food": {"name": "string"},
      "unit": {"name": "string"},
      "amount": "string"
    }]
  }]
}
```

### Create Meal Plan
```json
{
  "recipe": {"id": number, "name": "string", "keywords": []},
  "meal_type": {"id": number, "name": "string"},
  "from_date": "YYYY-MM-DDTHH:MM:SS",
  "servings": "string",
  "title": "string (optional)",
  "note": "string (optional)"
}
```

### Add Shopping Item
```json
{
  "food": {"id": number, "name": "string"},
  "unit": {"id": number, "name": "string"},
  "amount": "string",
  "note": "string (optional)"
}
```

## Notes

- `from_date` in meal plans must include time: `YYYY-MM-DDTHH:MM:SS`
- `servings` in meal plans must be a string, not number
- Shopping list items require both food and unit IDs (lookup first)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "itsnikhil",
  "slug": "tandoor-recipes",
  "displayName": "Tandoor Recipe",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770570191874,
    "commit": "https://github.com/openclaw/skills/commit/d7d4cc1de786f558f4938608b4117084d46676cb"
  },
  "history": []
}
```

### scripts/api.d.ts

```typescript
import { z } from 'zod';
export interface ApiRequestOptions {
    method?: 'GET' | 'POST' | 'PATCH' | 'DELETE';
    body?: unknown;
    headers?: Record<string, string>;
}
export declare class TandoorApiError extends Error {
    statusCode: number;
    statusText: string;
    responseBody: string;
    constructor(statusCode: number, statusText: string, responseBody: string);
}
/**
 * Make a validated API request to Tandoor
 */
export declare function apiRequest<T>(endpoint: string, schema: z.ZodType<T>, options?: ApiRequestOptions): Promise<T>;
/**
 * Make an unvalidated API request (for mutations that don't need response validation)
 */
export declare function apiRequestRaw(endpoint: string, options?: ApiRequestOptions): Promise<unknown>;
//# sourceMappingURL=api.d.ts.map
```

### scripts/api.js

```javascript
export class TandoorApiError extends Error {
    statusCode;
    statusText;
    responseBody;
    constructor(statusCode, statusText, responseBody) {
        super(`HTTP ${statusCode} ${statusText}: ${responseBody}`);
        this.statusCode = statusCode;
        this.statusText = statusText;
        this.responseBody = responseBody;
        this.name = 'TandoorApiError';
    }
}
function getConfig() {
    const url = process.env.TANDOOR_URL;
    const token = process.env.TANDOOR_API_TOKEN;
    const additionalHeadersRaw = process.env.TANDOOR_ADDITIONAL_HEADERS;
    if (!url) {
        throw new Error('TANDOOR_URL environment variable is not set');
    }
    if (!token) {
        throw new Error('TANDOOR_API_TOKEN environment variable is not set');
    }
    let additionalHeaders;
    if (additionalHeadersRaw) {
        try {
            additionalHeaders = JSON.parse(additionalHeadersRaw);
        }
        catch {
            throw new Error('TANDOOR_ADDITIONAL_HEADERS must be valid JSON');
        }
    }
    return { url, token, additionalHeaders };
}
/**
 * Make a validated API request to Tandoor
 */
export async function apiRequest(endpoint, schema, options = {}) {
    const { url: TANDOOR_URL, token: TANDOOR_API_TOKEN, additionalHeaders: envHeaders } = getConfig();
    const { method = 'GET', body, headers: optionHeaders } = options;
    const url = new URL(endpoint, TANDOOR_URL);
    const headers = {
        'Authorization': `Bearer ${TANDOOR_API_TOKEN}`,
        'Accept': 'application/json',
        ...envHeaders,
        ...optionHeaders,
    };
    if (body) {
        headers['Content-Type'] = 'application/json';
    }
    const response = await fetch(url.toString(), {
        method,
        headers,
        body: body ? JSON.stringify(body) : undefined,
    });
    if (!response.ok) {
        const text = await response.text();
        throw new TandoorApiError(response.status, response.statusText, text);
    }
    // Handle empty responses (DELETE)
    if (response.status === 204 || response.headers.get('content-length') === '0') {
        return schema.parse(null);
    }
    const data = await response.json();
    return schema.parse(data);
}
/**
 * Make an unvalidated API request (for mutations that don't need response validation)
 */
export async function apiRequestRaw(endpoint, options = {}) {
    const { url: TANDOOR_URL, token: TANDOOR_API_TOKEN, additionalHeaders: envHeaders } = getConfig();
    const { method = 'GET', body, headers: optionHeaders } = options;
    const url = new URL(endpoint, TANDOOR_URL);
    const headers = {
        'Authorization': `Bearer ${TANDOOR_API_TOKEN}`,
        'Accept': 'application/json',
        ...envHeaders,
        ...optionHeaders,
    };
    if (body) {
        headers['Content-Type'] = 'application/json';
    }
    const response = await fetch(url.toString(), {
        method,
        headers,
        body: body ? JSON.stringify(body) : undefined,
    });
    if (!response.ok) {
        const text = await response.text();
        throw new TandoorApiError(response.status, response.statusText, text);
    }
    if (response.status === 204) {
        return null;
    }
    return response.json();
}
//# sourceMappingURL=api.js.map
```

### scripts/package.json

```json
{
  "name": "tandoor-recipes-skill",
  "version": "1.0.0",
  "description": "Tandoor Recipe Manager CLI for OpenClaw Agent Skill",
  "type": "module",
  "main": "build/tandoor.js",
  "bin": {
    "tandoor": "./build/tandoor.js"
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsx --env-file=src/.env src/tandoor.ts",
    "clean": "rm -rf build"
  },
  "dependencies": {
    "zod": "^3.23.8"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "typescript": "^5.3.3",
    "tsx": "^4.7.0"
  }
}
```

### scripts/schemas.d.ts

```typescript
import { z } from 'zod';
export declare const FoodSchema: z.ZodObject<{
    id: z.ZodNumber;
    name: z.ZodString;
    description: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    id: number;
    name: string;
    description?: string | undefined;
}, {
    id: number;
    name: string;
    description?: string | undefined;
}>;
export type Food = z.infer<typeof FoodSchema>;
export declare const UnitSchema: z.ZodObject<{
    id: z.ZodNumber;
    name: z.ZodString;
    description: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    id: number;
    name: string;
    description?: string | undefined;
}, {
    id: number;
    name: string;
    description?: string | undefined;
}>;
export type Unit = z.infer<typeof UnitSchema>;
export declare const KeywordSchema: z.ZodObject<{
    id: z.ZodNumber;
    name: z.ZodOptional<z.ZodString>;
    label: z.ZodOptional<z.ZodString>;
    description: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    id: number;
    name?: string | undefined;
    description?: string | undefined;
    label?: string | undefined;
}, {
    id: number;
    name?: string | undefined;
    description?: string | undefined;
    label?: string | undefined;
}>;
export type Keyword = z.infer<typeof KeywordSchema>;
export declare const MealTypeSchema: z.ZodObject<{
    id: z.ZodNumber;
    name: z.ZodString;
}, "strip", z.ZodTypeAny, {
    id: number;
    name: string;
}, {
    id: number;
    name: string;
}>;
export type MealType = z.infer<typeof MealTypeSchema>;
export declare const IngredientSchema: z.ZodObject<{
    id: z.ZodOptional<z.ZodNumber>;
    food: z.ZodOptional<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        name: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
    }, "strip", z.ZodTypeAny, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }>>;
    unit: z.ZodOptional<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        name: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
    }, "strip", z.ZodTypeAny, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }>>;
    amount: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
    note: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    amount: string | number;
    id?: number | undefined;
    food?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    unit?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    note?: string | undefined;
}, {
    amount: string | number;
    id?: number | undefined;
    food?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    unit?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    note?: string | undefined;
}>;
export type Ingredient = z.infer<typeof IngredientSchema>;
export declare const StepSchema: z.ZodObject<{
    id: z.ZodOptional<z.ZodNumber>;
    instruction: z.ZodString;
    ingredients: z.ZodOptional<z.ZodArray<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        food: z.ZodOptional<z.ZodObject<{
            id: z.ZodOptional<z.ZodNumber>;
            name: z.ZodOptional<z.ZodString>;
            description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
        }, "strip", z.ZodTypeAny, {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        }, {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        }>>;
        unit: z.ZodOptional<z.ZodObject<{
            id: z.ZodOptional<z.ZodNumber>;
            name: z.ZodOptional<z.ZodString>;
            description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
        }, "strip", z.ZodTypeAny, {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        }, {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        }>>;
        amount: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
        note: z.ZodOptional<z.ZodString>;
    }, "strip", z.ZodTypeAny, {
        amount: string | number;
        id?: number | undefined;
        food?: {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        } | undefined;
        unit?: {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        } | undefined;
        note?: string | undefined;
    }, {
        amount: string | number;
        id?: number | undefined;
        food?: {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        } | undefined;
        unit?: {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        } | undefined;
        note?: string | undefined;
    }>, "many">>;
    order: z.ZodOptional<z.ZodNumber>;
}, "strip", z.ZodTypeAny, {
    instruction: string;
    id?: number | undefined;
    ingredients?: {
        amount: string | number;
        id?: number | undefined;
        food?: {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        } | undefined;
        unit?: {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        } | undefined;
        note?: string | undefined;
    }[] | undefined;
    order?: number | undefined;
}, {
    instruction: string;
    id?: number | undefined;
    ingredients?: {
        amount: string | number;
        id?: number | undefined;
        food?: {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        } | undefined;
        unit?: {
            id?: number | undefined;
            name?: string | undefined;
            description?: string | undefined;
        } | undefined;
        note?: string | undefined;
    }[] | undefined;
    order?: number | undefined;
}>;
export type Step = z.infer<typeof StepSchema>;
export declare const RecipeSchema: z.ZodObject<{
    id: z.ZodNumber;
    name: z.ZodString;
    description: z.ZodOptional<z.ZodString>;
    servings: z.ZodOptional<z.ZodNumber>;
    rating: z.ZodOptional<z.ZodNullable<z.ZodNumber>>;
    keywords: z.ZodOptional<z.ZodArray<z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodOptional<z.ZodString>;
        label: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodString>;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name?: string | undefined;
        description?: string | undefined;
        label?: string | undefined;
    }, {
        id: number;
        name?: string | undefined;
        description?: string | undefined;
        label?: string | undefined;
    }>, "many">>;
    steps: z.ZodOptional<z.ZodArray<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        instruction: z.ZodString;
        ingredients: z.ZodOptional<z.ZodArray<z.ZodObject<{
            id: z.ZodOptional<z.ZodNumber>;
            food: z.ZodOptional<z.ZodObject<{
                id: z.ZodOptional<z.ZodNumber>;
                name: z.ZodOptional<z.ZodString>;
                description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
            }, "strip", z.ZodTypeAny, {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            }, {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            }>>;
            unit: z.ZodOptional<z.ZodObject<{
                id: z.ZodOptional<z.ZodNumber>;
                name: z.ZodOptional<z.ZodString>;
                description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
            }, "strip", z.ZodTypeAny, {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            }, {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            }>>;
            amount: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
            note: z.ZodOptional<z.ZodString>;
        }, "strip", z.ZodTypeAny, {
            amount: string | number;
            id?: number | undefined;
            food?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            unit?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            note?: string | undefined;
        }, {
            amount: string | number;
            id?: number | undefined;
            food?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            unit?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            note?: string | undefined;
        }>, "many">>;
        order: z.ZodOptional<z.ZodNumber>;
    }, "strip", z.ZodTypeAny, {
        instruction: string;
        id?: number | undefined;
        ingredients?: {
            amount: string | number;
            id?: number | undefined;
            food?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            unit?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            note?: string | undefined;
        }[] | undefined;
        order?: number | undefined;
    }, {
        instruction: string;
        id?: number | undefined;
        ingredients?: {
            amount: string | number;
            id?: number | undefined;
            food?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            unit?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            note?: string | undefined;
        }[] | undefined;
        order?: number | undefined;
    }>, "many">>;
}, "strip", z.ZodTypeAny, {
    id: number;
    name: string;
    description?: string | undefined;
    servings?: number | undefined;
    rating?: number | null | undefined;
    keywords?: {
        id: number;
        name?: string | undefined;
        description?: string | undefined;
        label?: string | undefined;
    }[] | undefined;
    steps?: {
        instruction: string;
        id?: number | undefined;
        ingredients?: {
            amount: string | number;
            id?: number | undefined;
            food?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            unit?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            note?: string | undefined;
        }[] | undefined;
        order?: number | undefined;
    }[] | undefined;
}, {
    id: number;
    name: string;
    description?: string | undefined;
    servings?: number | undefined;
    rating?: number | null | undefined;
    keywords?: {
        id: number;
        name?: string | undefined;
        description?: string | undefined;
        label?: string | undefined;
    }[] | undefined;
    steps?: {
        instruction: string;
        id?: number | undefined;
        ingredients?: {
            amount: string | number;
            id?: number | undefined;
            food?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            unit?: {
                id?: number | undefined;
                name?: string | undefined;
                description?: string | undefined;
            } | undefined;
            note?: string | undefined;
        }[] | undefined;
        order?: number | undefined;
    }[] | undefined;
}>;
export type Recipe = z.infer<typeof RecipeSchema>;
export declare const RecipeListResponseSchema: z.ZodObject<{
    count: z.ZodNumber;
    next: z.ZodNullable<z.ZodString>;
    previous: z.ZodNullable<z.ZodString>;
    results: z.ZodArray<z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
        description: z.ZodOptional<z.ZodString>;
        servings: z.ZodOptional<z.ZodNumber>;
        rating: z.ZodOptional<z.ZodNullable<z.ZodNumber>>;
        keywords: z.ZodOptional<z.ZodArray<z.ZodObject<{
            id: z.ZodNumber;
            name: z.ZodOptional<z.ZodString>;
            label: z.ZodOptional<z.ZodString>;
            description: z.ZodOptional<z.ZodString>;
        }, "strip", z.ZodTypeAny, {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }, {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }>, "many">>;
        steps: z.ZodOptional<z.ZodArray<z.ZodObject<{
            id: z.ZodOptional<z.ZodNumber>;
            instruction: z.ZodString;
            ingredients: z.ZodOptional<z.ZodArray<z.ZodObject<{
                id: z.ZodOptional<z.ZodNumber>;
                food: z.ZodOptional<z.ZodObject<{
                    id: z.ZodOptional<z.ZodNumber>;
                    name: z.ZodOptional<z.ZodString>;
                    description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
                }, "strip", z.ZodTypeAny, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }>>;
                unit: z.ZodOptional<z.ZodObject<{
                    id: z.ZodOptional<z.ZodNumber>;
                    name: z.ZodOptional<z.ZodString>;
                    description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
                }, "strip", z.ZodTypeAny, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }>>;
                amount: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
                note: z.ZodOptional<z.ZodString>;
            }, "strip", z.ZodTypeAny, {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }, {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }>, "many">>;
            order: z.ZodOptional<z.ZodNumber>;
        }, "strip", z.ZodTypeAny, {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }, {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }>, "many">>;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    }, {
        id: number;
        name: string;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    }>, "many">;
}, "strip", z.ZodTypeAny, {
    count: number;
    next: string | null;
    previous: string | null;
    results: {
        id: number;
        name: string;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    }[];
}, {
    count: number;
    next: string | null;
    previous: string | null;
    results: {
        id: number;
        name: string;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    }[];
}>;
export type RecipeListResponse = z.infer<typeof RecipeListResponseSchema>;
export declare const MealPlanSchema: z.ZodObject<{
    id: z.ZodNumber;
    title: z.ZodOptional<z.ZodString>;
    recipe: z.ZodOptional<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        name: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
        servings: z.ZodOptional<z.ZodOptional<z.ZodNumber>>;
        rating: z.ZodOptional<z.ZodOptional<z.ZodNullable<z.ZodNumber>>>;
        keywords: z.ZodOptional<z.ZodOptional<z.ZodArray<z.ZodObject<{
            id: z.ZodNumber;
            name: z.ZodOptional<z.ZodString>;
            label: z.ZodOptional<z.ZodString>;
            description: z.ZodOptional<z.ZodString>;
        }, "strip", z.ZodTypeAny, {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }, {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }>, "many">>>;
        steps: z.ZodOptional<z.ZodOptional<z.ZodArray<z.ZodObject<{
            id: z.ZodOptional<z.ZodNumber>;
            instruction: z.ZodString;
            ingredients: z.ZodOptional<z.ZodArray<z.ZodObject<{
                id: z.ZodOptional<z.ZodNumber>;
                food: z.ZodOptional<z.ZodObject<{
                    id: z.ZodOptional<z.ZodNumber>;
                    name: z.ZodOptional<z.ZodString>;
                    description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
                }, "strip", z.ZodTypeAny, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }>>;
                unit: z.ZodOptional<z.ZodObject<{
                    id: z.ZodOptional<z.ZodNumber>;
                    name: z.ZodOptional<z.ZodString>;
                    description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
                }, "strip", z.ZodTypeAny, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }>>;
                amount: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
                note: z.ZodOptional<z.ZodString>;
            }, "strip", z.ZodTypeAny, {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }, {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }>, "many">>;
            order: z.ZodOptional<z.ZodNumber>;
        }, "strip", z.ZodTypeAny, {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }, {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }>, "many">>>;
    }, "strip", z.ZodTypeAny, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    }, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    }>>;
    meal_type: z.ZodOptional<z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
    }, {
        id: number;
        name: string;
    }>>;
    from_date: z.ZodString;
    to_date: z.ZodOptional<z.ZodString>;
    servings: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
    note: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    id: number;
    servings: string | number;
    from_date: string;
    note?: string | undefined;
    title?: string | undefined;
    recipe?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    } | undefined;
    meal_type?: {
        id: number;
        name: string;
    } | undefined;
    to_date?: string | undefined;
}, {
    id: number;
    servings: string | number;
    from_date: string;
    note?: string | undefined;
    title?: string | undefined;
    recipe?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    } | undefined;
    meal_type?: {
        id: number;
        name: string;
    } | undefined;
    to_date?: string | undefined;
}>;
export type MealPlan = z.infer<typeof MealPlanSchema>;
export declare const MealPlanListResponseSchema: z.ZodArray<z.ZodObject<{
    id: z.ZodNumber;
    title: z.ZodOptional<z.ZodString>;
    recipe: z.ZodOptional<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        name: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
        servings: z.ZodOptional<z.ZodOptional<z.ZodNumber>>;
        rating: z.ZodOptional<z.ZodOptional<z.ZodNullable<z.ZodNumber>>>;
        keywords: z.ZodOptional<z.ZodOptional<z.ZodArray<z.ZodObject<{
            id: z.ZodNumber;
            name: z.ZodOptional<z.ZodString>;
            label: z.ZodOptional<z.ZodString>;
            description: z.ZodOptional<z.ZodString>;
        }, "strip", z.ZodTypeAny, {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }, {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }>, "many">>>;
        steps: z.ZodOptional<z.ZodOptional<z.ZodArray<z.ZodObject<{
            id: z.ZodOptional<z.ZodNumber>;
            instruction: z.ZodString;
            ingredients: z.ZodOptional<z.ZodArray<z.ZodObject<{
                id: z.ZodOptional<z.ZodNumber>;
                food: z.ZodOptional<z.ZodObject<{
                    id: z.ZodOptional<z.ZodNumber>;
                    name: z.ZodOptional<z.ZodString>;
                    description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
                }, "strip", z.ZodTypeAny, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }>>;
                unit: z.ZodOptional<z.ZodObject<{
                    id: z.ZodOptional<z.ZodNumber>;
                    name: z.ZodOptional<z.ZodString>;
                    description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
                }, "strip", z.ZodTypeAny, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }, {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                }>>;
                amount: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
                note: z.ZodOptional<z.ZodString>;
            }, "strip", z.ZodTypeAny, {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }, {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }>, "many">>;
            order: z.ZodOptional<z.ZodNumber>;
        }, "strip", z.ZodTypeAny, {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }, {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }>, "many">>>;
    }, "strip", z.ZodTypeAny, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    }, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    }>>;
    meal_type: z.ZodOptional<z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
    }, {
        id: number;
        name: string;
    }>>;
    from_date: z.ZodString;
    to_date: z.ZodOptional<z.ZodString>;
    servings: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
    note: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    id: number;
    servings: string | number;
    from_date: string;
    note?: string | undefined;
    title?: string | undefined;
    recipe?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    } | undefined;
    meal_type?: {
        id: number;
        name: string;
    } | undefined;
    to_date?: string | undefined;
}, {
    id: number;
    servings: string | number;
    from_date: string;
    note?: string | undefined;
    title?: string | undefined;
    recipe?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
        servings?: number | undefined;
        rating?: number | null | undefined;
        keywords?: {
            id: number;
            name?: string | undefined;
            description?: string | undefined;
            label?: string | undefined;
        }[] | undefined;
        steps?: {
            instruction: string;
            id?: number | undefined;
            ingredients?: {
                amount: string | number;
                id?: number | undefined;
                food?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                unit?: {
                    id?: number | undefined;
                    name?: string | undefined;
                    description?: string | undefined;
                } | undefined;
                note?: string | undefined;
            }[] | undefined;
            order?: number | undefined;
        }[] | undefined;
    } | undefined;
    meal_type?: {
        id: number;
        name: string;
    } | undefined;
    to_date?: string | undefined;
}>, "many">;
export type MealPlanListResponse = z.infer<typeof MealPlanListResponseSchema>;
export declare const ShoppingListItemSchema: z.ZodObject<{
    id: z.ZodNumber;
    food: z.ZodOptional<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        name: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
    }, "strip", z.ZodTypeAny, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }>>;
    unit: z.ZodOptional<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        name: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
    }, "strip", z.ZodTypeAny, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }>>;
    amount: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
    checked: z.ZodOptional<z.ZodBoolean>;
    note: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    id: number;
    amount: string | number;
    food?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    unit?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    note?: string | undefined;
    checked?: boolean | undefined;
}, {
    id: number;
    amount: string | number;
    food?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    unit?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    note?: string | undefined;
    checked?: boolean | undefined;
}>;
export type ShoppingListItem = z.infer<typeof ShoppingListItemSchema>;
export declare const ShoppingListResponseSchema: z.ZodArray<z.ZodObject<{
    id: z.ZodNumber;
    food: z.ZodOptional<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        name: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
    }, "strip", z.ZodTypeAny, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }>>;
    unit: z.ZodOptional<z.ZodObject<{
        id: z.ZodOptional<z.ZodNumber>;
        name: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodOptional<z.ZodString>>;
    }, "strip", z.ZodTypeAny, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }, {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    }>>;
    amount: z.ZodUnion<[z.ZodString, z.ZodNumber]>;
    checked: z.ZodOptional<z.ZodBoolean>;
    note: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    id: number;
    amount: string | number;
    food?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    unit?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    note?: string | undefined;
    checked?: boolean | undefined;
}, {
    id: number;
    amount: string | number;
    food?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    unit?: {
        id?: number | undefined;
        name?: string | undefined;
        description?: string | undefined;
    } | undefined;
    note?: string | undefined;
    checked?: boolean | undefined;
}>, "many">;
export type ShoppingListResponse = z.infer<typeof ShoppingListResponseSchema>;
export declare const PaginatedResponseSchema: <T extends z.ZodTypeAny>(itemSchema: T) => z.ZodObject<{
    count: z.ZodOptional<z.ZodNumber>;
    next: z.ZodOptional<z.ZodNullable<z.ZodString>>;
    previous: z.ZodOptional<z.ZodNullable<z.ZodString>>;
    results: z.ZodArray<T, "many">;
}, "strip", z.ZodTypeAny, {
    results: T["_output"][];
    count?: number | undefined;
    next?: string | null | undefined;
    previous?: string | null | undefined;
}, {
    results: T["_input"][];
    count?: number | undefined;
    next?: string | null | undefined;
    previous?: string | null | undefined;
}>;
export declare const FoodListResponseSchema: z.ZodObject<{
    count: z.ZodOptional<z.ZodNumber>;
    next: z.ZodOptional<z.ZodNullable<z.ZodString>>;
    previous: z.ZodOptional<z.ZodNullable<z.ZodString>>;
    results: z.ZodArray<z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
        description: z.ZodOptional<z.ZodString>;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
        description?: string | undefined;
    }, {
        id: number;
        name: string;
        description?: string | undefined;
    }>, "many">;
}, "strip", z.ZodTypeAny, {
    results: {
        id: number;
        name: string;
        description?: string | undefined;
    }[];
    count?: number | undefined;
    next?: string | null | undefined;
    previous?: string | null | undefined;
}, {
    results: {
        id: number;
        name: string;
        description?: string | undefined;
    }[];
    count?: number | undefined;
    next?: string | null | undefined;
    previous?: string | null | undefined;
}>;
export declare const UnitListResponseSchema: z.ZodObject<{
    count: z.ZodOptional<z.ZodNumber>;
    next: z.ZodOptional<z.ZodNullable<z.ZodString>>;
    previous: z.ZodOptional<z.ZodNullable<z.ZodString>>;
    results: z.ZodArray<z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
        description: z.ZodOptional<z.ZodString>;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
        description?: string | undefined;
    }, {
        id: number;
        name: string;
        description?: string | undefined;
    }>, "many">;
}, "strip", z.ZodTypeAny, {
    results: {
        id: number;
        name: string;
        description?: string | undefined;
    }[];
    count?: number | undefined;
    next?: string | null | undefined;
    previous?: string | null | undefined;
}, {
    results: {
        id: number;
        name: string;
        description?: string | undefined;
    }[];
    count?: number | undefined;
    next?: string | null | undefined;
    previous?: string | null | undefined;
}>;
export declare const KeywordListResponseSchema: z.ZodObject<{
    count: z.ZodOptional<z.ZodNumber>;
    next: z.ZodOptional<z.ZodNullable<z.ZodString>>;
    previous: z.ZodOptional<z.ZodNullable<z.ZodString>>;
    results: z.ZodArray<z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodOptional<z.ZodString>;
        label: z.ZodOptional<z.ZodString>;
        description: z.ZodOptional<z.ZodString>;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name?: string | undefined;
        description?: string | undefined;
        label?: string | undefined;
    }, {
        id: number;
        name?: string | undefined;
        description?: string | undefined;
        label?: string | undefined;
    }>, "many">;
}, "strip", z.ZodTypeAny, {
    results: {
        id: number;
        name?: string | undefined;
        description?: string | undefined;
        label?: string | undefined;
    }[];
    count?: number | undefined;
    next?: string | null | undefined;
    previous?: string | null | undefined;
}, {
    results: {
        id: number;
        name?: string | undefined;
        description?: string | undefined;
        label?: string | undefined;
    }[];
    count?: number | undefined;
    next?: string | null | undefined;
    previous?: string | null | undefined;
}>;
export declare const CreateRecipePayloadSchema: z.ZodObject<{
    name: z.ZodString;
    description: z.ZodOptional<z.ZodString>;
    servings: z.ZodOptional<z.ZodNumber>;
    steps: z.ZodArray<z.ZodObject<{
        instruction: z.ZodString;
        ingredients: z.ZodArray<z.ZodObject<{
            food: z.ZodObject<{
                name: z.ZodString;
            }, "strip", z.ZodTypeAny, {
                name: string;
            }, {
                name: string;
            }>;
            unit: z.ZodObject<{
                name: z.ZodString;
            }, "strip", z.ZodTypeAny, {
                name: string;
            }, {
                name: string;
            }>;
            amount: z.ZodString;
        }, "strip", z.ZodTypeAny, {
            food: {
                name: string;
            };
            unit: {
                name: string;
            };
            amount: string;
        }, {
            food: {
                name: string;
            };
            unit: {
                name: string;
            };
            amount: string;
        }>, "many">;
    }, "strip", z.ZodTypeAny, {
        instruction: string;
        ingredients: {
            food: {
                name: string;
            };
            unit: {
                name: string;
            };
            amount: string;
        }[];
    }, {
        instruction: string;
        ingredients: {
            food: {
                name: string;
            };
            unit: {
                name: string;
            };
            amount: string;
        }[];
    }>, "many">;
}, "strip", z.ZodTypeAny, {
    name: string;
    steps: {
        instruction: string;
        ingredients: {
            food: {
                name: string;
            };
            unit: {
                name: string;
            };
            amount: string;
        }[];
    }[];
    description?: string | undefined;
    servings?: number | undefined;
}, {
    name: string;
    steps: {
        instruction: string;
        ingredients: {
            food: {
                name: string;
            };
            unit: {
                name: string;
            };
            amount: string;
        }[];
    }[];
    description?: string | undefined;
    servings?: number | undefined;
}>;
export type CreateRecipePayload = z.infer<typeof CreateRecipePayloadSchema>;
export declare const CreateMealPlanPayloadSchema: z.ZodObject<{
    recipe: z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
        keywords: z.ZodArray<z.ZodUnknown, "many">;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
        keywords: unknown[];
    }, {
        id: number;
        name: string;
        keywords: unknown[];
    }>;
    meal_type: z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
    }, {
        id: number;
        name: string;
    }>;
    from_date: z.ZodString;
    servings: z.ZodString;
    title: z.ZodOptional<z.ZodString>;
    note: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    servings: string;
    recipe: {
        id: number;
        name: string;
        keywords: unknown[];
    };
    meal_type: {
        id: number;
        name: string;
    };
    from_date: string;
    note?: string | undefined;
    title?: string | undefined;
}, {
    servings: string;
    recipe: {
        id: number;
        name: string;
        keywords: unknown[];
    };
    meal_type: {
        id: number;
        name: string;
    };
    from_date: string;
    note?: string | undefined;
    title?: string | undefined;
}>;
export type CreateMealPlanPayload = z.infer<typeof CreateMealPlanPayloadSchema>;
export declare const AddShoppingItemPayloadSchema: z.ZodObject<{
    food: z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
    }, {
        id: number;
        name: string;
    }>;
    unit: z.ZodObject<{
        id: z.ZodNumber;
        name: z.ZodString;
    }, "strip", z.ZodTypeAny, {
        id: number;
        name: string;
    }, {
        id: number;
        name: string;
    }>;
    amount: z.ZodString;
    note: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    food: {
        id: number;
        name: string;
    };
    unit: {
        id: number;
        name: string;
    };
    amount: string;
    note?: string | undefined;
}, {
    food: {
        id: number;
        name: string;
    };
    unit: {
        id: number;
        name: string;
    };
    amount: string;
    note?: string | undefined;
}>;
export type AddShoppingItemPayload = z.infer<typeof AddShoppingItemPayloadSchema>;
export declare const UpdateShoppingItemPayloadSchema: z.ZodObject<{
    checked: z.ZodOptional<z.ZodBoolean>;
    amount: z.ZodOptional<z.ZodString>;
    unit: z.ZodOptional<z.ZodNumber>;
    note: z.ZodOptional<z.ZodString>;
}, "strip", z.ZodTypeAny, {
    unit?: number | undefined;
    amount?: string | undefined;
    note?: string | undefined;
    checked?: boolean | undefined;
}, {
    unit?: number | undefined;
    amount?: string | undefined;
    note?: string | undefined;
    checked?: boolean | undefined;
}>;
export type UpdateShoppingItemPayload = z.infer<typeof UpdateShoppingItemPayloadSchema>;
//# sourceMappingURL=schemas.d.ts.map
```

### scripts/schemas.js

```javascript
import { z } from 'zod';
// ============================================
// Base Types
// ============================================
export const FoodSchema = z.object({
    id: z.number(),
    name: z.string(),
    description: z.string().optional(),
});
export const UnitSchema = z.object({
    id: z.number(),
    name: z.string(),
    description: z.string().optional(),
});
export const KeywordSchema = z.object({
    id: z.number(),
    name: z.string().optional(),
    label: z.string().optional(),
    description: z.string().optional(),
});
export const MealTypeSchema = z.object({
    id: z.number(),
    name: z.string(),
});
// ============================================
// Recipe Types
// ============================================
export const IngredientSchema = z.object({
    id: z.number().optional(),
    food: FoodSchema.partial().optional(),
    unit: UnitSchema.partial().optional(),
    amount: z.union([z.string(), z.number()]),
    note: z.string().optional(),
});
export const StepSchema = z.object({
    id: z.number().optional(),
    instruction: z.string(),
    ingredients: z.array(IngredientSchema).optional(),
    order: z.number().optional(),
});
export const RecipeSchema = z.object({
    id: z.number(),
    name: z.string(),
    description: z.string().optional(),
    servings: z.number().optional(),
    rating: z.number().nullable().optional(),
    keywords: z.array(KeywordSchema).optional(),
    steps: z.array(StepSchema).optional(),
});
export const RecipeListResponseSchema = z.object({
    count: z.number(),
    next: z.string().nullable(),
    previous: z.string().nullable(),
    results: z.array(RecipeSchema),
});
// ============================================
// Meal Plan Types
// ============================================
export const MealPlanSchema = z.object({
    id: z.number(),
    title: z.string().optional(),
    recipe: RecipeSchema.partial().optional(),
    meal_type: MealTypeSchema.optional(),
    from_date: z.string(),
    to_date: z.string().optional(),
    servings: z.union([z.string(), z.number()]),
    note: z.string().optional(),
});
export const MealPlanListResponseSchema = z.array(MealPlanSchema);
// ============================================
// Shopping List Types
// ============================================
export const ShoppingListItemSchema = z.object({
    id: z.number(),
    food: FoodSchema.partial().optional(),
    unit: UnitSchema.partial().optional(),
    amount: z.union([z.string(), z.number()]),
    checked: z.boolean().optional(),
    note: z.string().optional(),
});
export const ShoppingListResponseSchema = z.array(ShoppingListItemSchema);
// ============================================
// Paginated List Response (generic)
// ============================================
export const PaginatedResponseSchema = (itemSchema) => z.object({
    count: z.number().optional(),
    next: z.string().nullable().optional(),
    previous: z.string().nullable().optional(),
    results: z.array(itemSchema),
});
export const FoodListResponseSchema = PaginatedResponseSchema(FoodSchema);
export const UnitListResponseSchema = PaginatedResponseSchema(UnitSchema);
export const KeywordListResponseSchema = PaginatedResponseSchema(KeywordSchema);
// ============================================
// Request Payload Types
// ============================================
export const CreateRecipePayloadSchema = z.object({
    name: z.string(),
    description: z.string().optional(),
    servings: z.number().optional(),
    steps: z.array(z.object({
        instruction: z.string(),
        ingredients: z.array(z.object({
            food: z.object({ name: z.string() }),
            unit: z.object({ name: z.string() }),
            amount: z.string(),
        })),
    })),
});
export const CreateMealPlanPayloadSchema = z.object({
    recipe: z.object({
        id: z.number(),
        name: z.string(),
        keywords: z.array(z.unknown()),
    }),
    meal_type: z.object({
        id: z.number(),
        name: z.string(),
    }),
    from_date: z.string(),
    servings: z.string(),
    title: z.string().optional(),
    note: z.string().optional(),
});
export const AddShoppingItemPayloadSchema = z.object({
    food: z.object({ id: z.number(), name: z.string() }),
    unit: z.object({ id: z.number(), name: z.string() }),
    amount: z.string(),
    note: z.string().optional(),
});
export const UpdateShoppingItemPayloadSchema = z.object({
    checked: z.boolean().optional(),
    amount: z.string().optional(),
    unit: z.number().optional(),
    note: z.string().optional(),
});
//# sourceMappingURL=schemas.js.map
```

### scripts/tandoor.d.ts

```typescript
#!/usr/bin/env node
export {};
//# sourceMappingURL=tandoor.d.ts.map
```

### scripts/tandoor.js

```javascript
#!/usr/bin/env node
import { z } from 'zod';
import { apiRequest, apiRequestRaw } from './api.js';
import { RecipeSchema, RecipeListResponseSchema, MealTypeSchema, MealPlanListResponseSchema, ShoppingListResponseSchema, FoodListResponseSchema, UnitListResponseSchema, KeywordListResponseSchema, } from './schemas.js';
// ============================================
// Commands
// ============================================
async function searchRecipes(query, limit = 10) {
    const data = await apiRequest(`/api/recipe/?query=${encodeURIComponent(query)}&page_size=${limit}`, RecipeListResponseSchema);
    console.log(`Found ${data.count} recipes:`);
    data.results.forEach(r => {
        console.log(`  ID: ${r.id} - ${r.name}`);
    });
}
async function getRecipe(recipeId) {
    const recipe = await apiRequest(`/api/recipe/${recipeId}/`, RecipeSchema);
    console.log(JSON.stringify(recipe, null, 2));
    return recipe;
}
async function getMealTypes() {
    const types = await apiRequest('/api/meal-type/', z.array(MealTypeSchema));
    console.log('Meal Types:');
    types.forEach(t => console.log(`  ID: ${t.id} - ${t.name}`));
    return types;
}
async function getMealTypeId(name) {
    const types = await apiRequest('/api/meal-type/', z.array(MealTypeSchema));
    const found = types.find(t => t.name.toLowerCase() === name.toLowerCase());
    return found?.id ?? null;
}
async function addToMealPlan(recipeId, mealType, date, servings = 1) {
    // Get meal type ID
    const mealTypeId = await getMealTypeId(mealType);
    if (!mealTypeId) {
        throw new Error(`Meal type "${mealType}" not found`);
    }
    // Get recipe details
    const recipe = await apiRequest(`/api/recipe/${recipeId}/`, RecipeSchema);
    const payload = {
        recipe: { id: recipeId, name: recipe.name, keywords: recipe.keywords ?? [] },
        meal_type: { id: mealTypeId, name: mealType },
        from_date: `${date}T00:00:00`,
        servings: String(servings),
    };
    await apiRequestRaw('/api/meal-plan/', { method: 'POST', body: payload });
    console.log(`Added "${recipe.name}" to ${mealType} on ${date}`);
}
async function getMealPlans(fromDate, toDate) {
    let url = `/api/meal-plan/?from_date=${fromDate}`;
    if (toDate)
        url += `&to_date=${toDate}`;
    const plans = await apiRequest(url, MealPlanListResponseSchema);
    console.log('Meal Plans:');
    plans.forEach(p => {
        const date = p.from_date.split('T')[0];
        console.log(`  ${date} - ${p.meal_type?.name ?? 'Unknown'}: ${p.recipe?.name ?? 'Unknown'}`);
    });
}
async function getShoppingList(checked = 'false') {
    const items = await apiRequest(`/api/shopping-list-entry/?checked=${checked}`, ShoppingListResponseSchema);
    console.log('Shopping List:');
    items.forEach(i => {
        const check = i.checked ? '[✓]' : '[ ]';
        console.log(`  ${check} ${i.amount} ${i.unit?.name ?? 'x'} ${i.food?.name ?? 'Unknown'}`);
    });
}
async function lookupFoodId(name) {
    const data = await apiRequest(`/api/food/?query=${encodeURIComponent(name)}`, FoodListResponseSchema);
    return data.results[0] ?? null;
}
async function lookupUnitId(name) {
    const data = await apiRequest(`/api/unit/?query=${encodeURIComponent(name)}`, UnitListResponseSchema);
    return data.results[0] ?? null;
}
async function addShoppingItem(foodName, amount, unitName, note) {
    const food = await lookupFoodId(foodName);
    if (!food)
        throw new Error(`Food "${foodName}" not found`);
    const unit = await lookupUnitId(unitName);
    if (!unit)
        throw new Error(`Unit "${unitName}" not found`);
    const payload = {
        food: { id: food.id, name: food.name },
        unit: { id: unit.id, name: unit.name },
        amount,
        note,
    };
    await apiRequestRaw('/api/shopping-list-entry/', { method: 'POST', body: payload });
    console.log(`Added: ${amount} ${unit.name} ${food.name}`);
}
async function checkShoppingItem(itemId) {
    await apiRequestRaw(`/api/shopping-list-entry/${itemId}/`, {
        method: 'PATCH',
        body: { checked: true },
    });
    console.log(`Checked off item ${itemId}`);
}
async function removeShoppingItem(itemId) {
    await apiRequestRaw(`/api/shopping-list-entry/${itemId}/`, { method: 'DELETE' });
    console.log(`Removed item ${itemId}`);
}
async function createRecipe(name, ingredientsBlock, instructionsBlock, servings = 4) {
    const ingredients = ingredientsBlock
        .split('\n')
        .map(line => line.trim())
        .filter(line => line.length > 0)
        .map(line => ({
        food: { name: line },
        unit: { name: 'unit' },
        amount: '1',
    }));
    const payload = {
        name,
        servings,
        steps: [{ instruction: instructionsBlock, ingredients }],
    };
    const result = await apiRequestRaw('/api/recipe/', { method: 'POST', body: payload });
    console.log(`Created recipe "${name}" with ID: ${result.id}`);
}
async function getKeywords(query) {
    const url = query ? `/api/keyword/?query=${encodeURIComponent(query)}` : '/api/keyword/';
    const data = await apiRequest(url, KeywordListResponseSchema);
    data.results.forEach(k => console.log(`  ID: ${k.id} - ${k.name ?? k.label ?? 'Unknown'}`));
}
async function getFoods(query) {
    const url = query ? `/api/food/?query=${encodeURIComponent(query)}` : '/api/food/';
    const data = await apiRequest(url, FoodListResponseSchema);
    data.results.forEach(f => console.log(`  ID: ${f.id} - ${f.name}`));
}
async function getUnits(query) {
    const url = query ? `/api/unit/?query=${encodeURIComponent(query)}` : '/api/unit/';
    const data = await apiRequest(url, UnitListResponseSchema);
    data.results.forEach(u => console.log(`  ID: ${u.id} - ${u.name}`));
}
// ============================================
// CLI
// ============================================
function showHelp() {
    console.log(`
Tandoor Recipe Manager CLI

Usage: node tandoor.js <command> [args...]

Commands:
  search-recipes <query> [limit]           Search recipes
  get-recipe <id>                          Get recipe details
  create-recipe <name> <ingredients> <instructions> [servings]
  
  get-meal-types                           List meal types
  add-to-meal-plan <recipe_id> <meal_type> <YYYY-MM-DD> [servings]
  get-meal-plans <from_date> [to_date]     Get meal plans
  
  get-shopping-list [checked]              Get shopping list
  add-shopping-item <food> <amount> <unit> [note]
  check-shopping-item <item_id>            Check off item
  remove-shopping-item <item_id>           Remove item
  
  get-keywords [query]                     List keywords
  get-foods [query]                        List foods
  get-units [query]                        List units

Environment:
  TANDOOR_URL          Tandoor instance URL
  TANDOOR_API_TOKEN    API authentication token
`);
}
async function main() {
    const [, , command, ...args] = process.argv;
    if (!command || command === 'help' || command === '--help') {
        showHelp();
        return;
    }
    try {
        switch (command) {
            case 'search-recipes':
                await searchRecipes(args[0], args[1] ? parseInt(args[1]) : undefined);
                break;
            case 'get-recipe':
                await getRecipe(parseInt(args[0]));
                break;
            case 'create-recipe':
                await createRecipe(args[0], args[1], args[2], args[3] ? parseInt(args[3]) : undefined);
                break;
            case 'get-meal-types':
                await getMealTypes();
                break;
            case 'add-to-meal-plan':
                await addToMealPlan(parseInt(args[0]), args[1], args[2], args[3] ? parseInt(args[3]) : undefined);
                break;
            case 'get-meal-plans':
                await getMealPlans(args[0], args[1]);
                break;
            case 'get-shopping-list':
                await getShoppingList(args[0]);
                break;
            case 'add-shopping-item':
                await addShoppingItem(args[0], args[1], args[2], args[3]);
                break;
            case 'check-shopping-item':
                await checkShoppingItem(parseInt(args[0]));
                break;
            case 'remove-shopping-item':
                await removeShoppingItem(parseInt(args[0]));
                break;
            case 'get-keywords':
                await getKeywords(args[0]);
                break;
            case 'get-foods':
                await getFoods(args[0]);
                break;
            case 'get-units':
                await getUnits(args[0]);
                break;
            default:
                console.error(`Unknown command: ${command}`);
                console.error('Run with --help for usage');
                process.exit(1);
        }
    }
    catch (err) {
        console.error(`Error: ${err instanceof Error ? err.message : String(err)}`);
        process.exit(1);
    }
}
main();
//# sourceMappingURL=tandoor.js.map
```

