---
name: instantdb
description: Real-time database integration with InstantDB. Use this skill when working with InstantDB apps to perform admin operations (create/update/delete entities, link/unlink relationships, query data) and subscribe to real-time data changes. Triggers include mentions of InstantDB, real-time updates, database sync, entity operations, or when OpenClaw needs to send action updates visible to humans in real-time.
---

# InstantDB Integration

## Overview

Node.js integration for InstantDB enabling OpenClaw to perform admin operations and monitor real-time data changes via WebSocket subscriptions.

## Setup

Install dependencies:

```bash
npm install
```

Set environment variables:

```bash
export INSTANTDB_APP_ID="your-app-id"
export INSTANTDB_ADMIN_TOKEN="your-admin-token"
```

## Core Capabilities

### 1. Query Data

Fetch data using InstantDB's query syntax:

```javascript
const { InstantDBClient } = require('./scripts/instantdb.js');

const client = new InstantDBClient(appId, adminToken);
const result = await client.query({
  tasks: {
    $: {
      where: { status: 'active' }
    }
  }
});
```

CLI:
```bash
./scripts/instantdb.js query '{"tasks": {}}'
```

### 2. Create Entities

Add new entities to a namespace:

```javascript
const { entityId, result } = await client.createEntity('tasks', {
  title: 'Process data',
  status: 'pending',
  priority: 'high'
});
```

CLI:
```bash
./scripts/instantdb.js create tasks '{"title": "Process data", "status": "pending"}'
```

Optional entity ID:
```bash
./scripts/instantdb.js create tasks '{"title": "Task"}' custom-entity-id
```

### 3. Update Entities

Modify existing entity attributes:

```javascript
await client.updateEntity(entityId, 'tasks', {
  status: 'completed'
});
```

CLI:
```bash
./scripts/instantdb.js update <entity-id> tasks '{"status": "completed"}'
```

### 4. Delete Entities

Remove entities:

```javascript
await client.deleteEntity(entityId, 'tasks');
```

CLI:
```bash
./scripts/instantdb.js delete <entity-id> tasks
```

### 5. Link Entities

Create relationships between entities:

```javascript
await client.linkEntities(taskId, assigneeId, 'assignees');
```

CLI:
```bash
./scripts/instantdb.js link <parent-id> <child-id> assignees
```

### 6. Unlink Entities

Remove relationships:

```javascript
await client.unlinkEntities(taskId, assigneeId, 'assignees');
```

CLI:
```bash
./scripts/instantdb.js unlink <parent-id> <child-id> assignees
```

### 7. Real-time Subscriptions

Monitor data changes via WebSocket:

```javascript
const subscriptionId = client.subscribe(
  { tasks: { $: { where: { status: 'active' } } } },
  (data) => {
    console.log('Data updated:', data);
  },
  (error) => {
    console.error('Subscription error:', error);
  }
);

// Later: client.unsubscribe(subscriptionId);
```

CLI (listens for specified duration):
```bash
./scripts/instantdb.js subscribe '{"tasks": {}}' 60  # Listen for 60 seconds
```

### 8. Transactions

Execute multiple operations atomically using the tx builder:

```javascript
const { tx, id } = require('@instantdb/admin');

await client.transact([
  tx.tasks[id()].update({ title: 'Task 1' }),
  tx.tasks[id()].update({ title: 'Task 2' })
]);
```

CLI:
```bash
./scripts/instantdb.js transact '[{"op": "update", "id": "...", "data": {...}}]'
```

## OpenClaw Usage Patterns

### Action Status Updates

Send real-time progress to human observers:

```javascript
const { id } = require('@instantdb/admin');

// Create status entity
const actionId = id();
await client.createEntity('actions', {
  type: 'file_processing',
  status: 'started',
  progress: 0,
  timestamp: Date.now()
}, actionId);

// Update progress
await client.updateEntity(actionId, 'actions', {
  progress: 50,
  status: 'processing'
});

// Mark complete
await client.updateEntity(actionId, 'actions', {
  progress: 100,
  status: 'completed'
});
```

### Multi-step Workflow Tracking

Track complex operations:

```javascript
const { tx, id } = require('@instantdb/admin');

const workflowId = id();
const steps = ['Extract', 'Transform', 'Validate', 'Load', 'Verify'];

// Initialize workflow with linked steps
const txs = [
  tx.workflows[workflowId].update({
    name: 'Data Pipeline',
    status: 'running',
    currentStep: 1,
    totalSteps: steps.length
  })
];

const stepIds = steps.map((name, i) => {
  const stepId = id();
  txs.push(
    tx.steps[stepId].update({
      name,
      order: i + 1,
      status: 'pending'
    }),
    tx.workflows[workflowId].link({ steps: stepId })
  );
  return stepId;
});

await client.transact(txs);

// Update as steps complete
for (let i = 0; i < stepIds.length; i++) {
  await client.updateEntity(stepIds[i], 'steps', { 
    status: 'completed' 
  });
  await client.updateEntity(workflowId, 'workflows', { 
    currentStep: i + 2 
  });
}
```

### Human Monitoring Pattern

Humans subscribe to watch OpenClaw's actions:

```javascript
// Human's frontend code
import { init } from '@instantdb/react';

const db = init({ appId });

function ActionMonitor() {
  const { data } = db.useQuery({
    actions: {
      $: {
        where: { status: { in: ['started', 'processing'] } }
      }
    }
  });
  
  return data?.actions?.map(action => (
    <div key={action.id}>
      {action.type}: {action.progress}%
    </div>
  ));
}
```

### Streaming Progress Updates

For long-running operations, stream updates:

```javascript
const { id } = require('@instantdb/admin');

async function processLargeDataset(items) {
  const progressId = id();
  
  await client.createEntity('progress', {
    total: items.length,
    completed: 0,
    status: 'running'
  }, progressId);

  for (let i = 0; i < items.length; i++) {
    // Process item...
    await processItem(items[i]);
    
    // Update every 10 items
    if (i % 10 === 0) {
      await client.updateEntity(progressId, 'progress', {
        completed: i + 1,
        percentage: Math.round(((i + 1) / items.length) * 100)
      });
    }
  }

  await client.updateEntity(progressId, 'progress', {
    completed: items.length,
    percentage: 100,
    status: 'completed'
  });
}
```

## Transaction Patterns

See `references/transactions.md` for detailed transaction patterns including:
- Batch operations
- Relationship management
- Conditional updates
- State machines
- Cascade operations

## Error Handling

All operations return promises that reject on failure:

```javascript
try {
  const result = await client.createEntity('tasks', data);
} catch (error) {
  console.error('Operation failed:', error.message);
}
```

## Query Syntax

See `references/query_syntax.md` for comprehensive query examples including:
- Where clauses and operators
- Relationship traversal
- Sorting and pagination
- Multi-level nesting

## References

- InstantDB documentation: https://www.instantdb.com/docs
- Admin SDK: https://www.instantdb.com/docs/admin
- Query reference: See `references/query_syntax.md`
- Transaction patterns: See `references/transactions.md`


## [Additional Markdown]

### README.md

---
name: instantdb
description: Real-time database integration with InstantDB. Use this skill when working with InstantDB apps to perform admin operations (create/update/delete entities, link/unlink relationships, query data) and subscribe to real-time data changes. Triggers include mentions of InstantDB, real-time updates, database sync, entity operations, or when OpenClaw needs to send action updates visible to humans in real-time.
---

# InstantDB Integration

## Overview

Node.js integration for InstantDB enabling OpenClaw to perform admin operations and monitor real-time data changes via WebSocket subscriptions.

## Setup

Install dependencies:

```bash
npm install
```

Set environment variables:

```bash
export INSTANTDB_APP_ID="your-app-id"
export INSTANTDB_ADMIN_TOKEN="your-admin-token"
```

## Core Capabilities

### 1. Query Data

Fetch data using InstantDB's query syntax:

```javascript
const { InstantDBClient } = require('./scripts/instantdb.js');

const client = new InstantDBClient(appId, adminToken);
const result = await client.query({
  tasks: {
    $: {
      where: { status: 'active' }
    }
  }
});
```

CLI:
```bash
./scripts/instantdb.js query '{"tasks": {}}'
```

### 2. Create Entities

Add new entities to a namespace:

```javascript
const { entityId, result } = await client.createEntity('tasks', {
  title: 'Process data',
  status: 'pending',
  priority: 'high'
});
```

CLI:
```bash
./scripts/instantdb.js create tasks '{"title": "Process data", "status": "pending"}'
```

Optional entity ID:
```bash
./scripts/instantdb.js create tasks '{"title": "Task"}' custom-entity-id
```

### 3. Update Entities

Modify existing entity attributes:

```javascript
await client.updateEntity(entityId, 'tasks', {
  status: 'completed'
});
```

CLI:
```bash
./scripts/instantdb.js update <entity-id> tasks '{"status": "completed"}'
```

### 4. Delete Entities

Remove entities:

```javascript
await client.deleteEntity(entityId, 'tasks');
```

CLI:
```bash
./scripts/instantdb.js delete <entity-id> tasks
```

### 5. Link Entities

Create relationships between entities:

```javascript
await client.linkEntities(taskId, assigneeId, 'assignees');
```

CLI:
```bash
./scripts/instantdb.js link <parent-id> <child-id> assignees
```

### 6. Unlink Entities

Remove relationships:

```javascript
await client.unlinkEntities(taskId, assigneeId, 'assignees');
```

CLI:
```bash
./scripts/instantdb.js unlink <parent-id> <child-id> assignees
```

### 7. Real-time Subscriptions

Monitor data changes via WebSocket:

```javascript
const subscriptionId = client.subscribe(
  { tasks: { $: { where: { status: 'active' } } } },
  (data) => {
    console.log('Data updated:', data);
  },
  (error) => {
    console.error('Subscription error:', error);
  }
);

// Later: client.unsubscribe(subscriptionId);
```

CLI (listens for specified duration):
```bash
./scripts/instantdb.js subscribe '{"tasks": {}}' 60  # Listen for 60 seconds
```

### 8. Transactions

Execute multiple operations atomically using the tx builder:

```javascript
const { tx, id } = require('@instantdb/admin');

await client.transact([
  tx.tasks[id()].update({ title: 'Task 1' }),
  tx.tasks[id()].update({ title: 'Task 2' })
]);
```

CLI:
```bash
./scripts/instantdb.js transact '[{"op": "update", "id": "...", "data": {...}}]'
```

## OpenClaw Usage Patterns

### Action Status Updates

Send real-time progress to human observers:

```javascript
const { id } = require('@instantdb/admin');

// Create status entity
const actionId = id();
await client.createEntity('actions', {
  type: 'file_processing',
  status: 'started',
  progress: 0,
  timestamp: Date.now()
}, actionId);

// Update progress
await client.updateEntity(actionId, 'actions', {
  progress: 50,
  status: 'processing'
});

// Mark complete
await client.updateEntity(actionId, 'actions', {
  progress: 100,
  status: 'completed'
});
```

### Multi-step Workflow Tracking

Track complex operations:

```javascript
const { tx, id } = require('@instantdb/admin');

const workflowId = id();
const steps = ['Extract', 'Transform', 'Validate', 'Load', 'Verify'];

// Initialize workflow with linked steps
const txs = [
  tx.workflows[workflowId].update({
    name: 'Data Pipeline',
    status: 'running',
    currentStep: 1,
    totalSteps: steps.length
  })
];

const stepIds = steps.map((name, i) => {
  const stepId = id();
  txs.push(
    tx.steps[stepId].update({
      name,
      order: i + 1,
      status: 'pending'
    }),
    tx.workflows[workflowId].link({ steps: stepId })
  );
  return stepId;
});

await client.transact(txs);

// Update as steps complete
for (let i = 0; i < stepIds.length; i++) {
  await client.updateEntity(stepIds[i], 'steps', { 
    status: 'completed' 
  });
  await client.updateEntity(workflowId, 'workflows', { 
    currentStep: i + 2 
  });
}
```

### Human Monitoring Pattern

Humans subscribe to watch OpenClaw's actions:

```javascript
// Human's frontend code
import { init } from '@instantdb/react';

const db = init({ appId });

function ActionMonitor() {
  const { data } = db.useQuery({
    actions: {
      $: {
        where: { status: { in: ['started', 'processing'] } }
      }
    }
  });
  
  return data?.actions?.map(action => (
    <div key={action.id}>
      {action.type}: {action.progress}%
    </div>
  ));
}
```

### Streaming Progress Updates

For long-running operations, stream updates:

```javascript
const { id } = require('@instantdb/admin');

async function processLargeDataset(items) {
  const progressId = id();
  
  await client.createEntity('progress', {
    total: items.length,
    completed: 0,
    status: 'running'
  }, progressId);

  for (let i = 0; i < items.length; i++) {
    // Process item...
    await processItem(items[i]);
    
    // Update every 10 items
    if (i % 10 === 0) {
      await client.updateEntity(progressId, 'progress', {
        completed: i + 1,
        percentage: Math.round(((i + 1) / items.length) * 100)
      });
    }
  }

  await client.updateEntity(progressId, 'progress', {
    completed: items.length,
    percentage: 100,
    status: 'completed'
  });
}
```

## Transaction Patterns

See `references/transactions.md` for detailed transaction patterns including:
- Batch operations
- Relationship management
- Conditional updates
- State machines
- Cascade operations

## Error Handling

All operations return promises that reject on failure:

```javascript
try {
  const result = await client.createEntity('tasks', data);
} catch (error) {
  console.error('Operation failed:', error.message);
}
```

## Query Syntax

See `references/query_syntax.md` for comprehensive query examples including:
- Where clauses and operators
- Relationship traversal
- Sorting and pagination
- Multi-level nesting

## References

- InstantDB documentation: https://www.instantdb.com/docs
- Admin SDK: https://www.instantdb.com/docs/admin
- Query reference: See `references/query_syntax.md`
- Transaction patterns: See `references/transactions.md`


### references/query_syntax.md

# InstantDB Query Syntax Reference

## Basic Query Structure

```javascript
{
  namespace: {
    $: {
      // Query options
    },
    // Nested relationships
  }
}
```

## Query Options

### Where Clauses

Filter entities by attribute values:

```javascript
{
  tasks: {
    $: {
      where: {
        status: 'active',
        priority: { in: ['high', 'urgent'] },
        createdAt: { gt: Date.now() - 86400000 }
      }
    }
  }
}
```

Operators:
- Equality: `attr: value`
- In set: `attr: { in: [val1, val2] }`
- Greater than: `attr: { gt: value }`
- Less than: `attr: { lt: value }`
- Greater/equal: `attr: { gte: value }`
- Less/equal: `attr: { lte: value }`

### Limit and Offset

Paginate results:

```javascript
{
  tasks: {
    $: {
      limit: 10,
      offset: 20
    }
  }
}
```

### Order

Sort results:

```javascript
{
  tasks: {
    $: {
      order: {
        createdAt: 'desc',
        priority: 'asc'
      }
    }
  }
}
```

## Relationships

### Forward Links

Query related entities:

```javascript
{
  tasks: {
    assignees: {
      // User entities linked as assignees
    },
    comments: {
      $: {
        where: { archived: false }
      }
    }
  }
}
```

### Reverse Links

Query entities that link to this one:

```javascript
{
  users: {
    tasks: {
      $: {
        via: 'assignees'  // Tasks where this user is an assignee
      }
    }
  }
}
```

## Complex Queries

### Multi-level Nesting

```javascript
{
  projects: {
    tasks: {
      assignees: {
        // Users assigned to tasks in projects
      },
      comments: {
        author: {
          // Authors of comments on tasks
        }
      }
    }
  }
}
```

### Multiple Namespaces

```javascript
{
  tasks: {
    $: { where: { status: 'active' } }
  },
  users: {
    $: { where: { role: 'admin' } }
  }
}
```

## Optimization

### Selective Fields

InstantDB returns all attributes by default. Structure queries to only traverse needed relationships:

```javascript
// Good: Only get what you need
{
  tasks: {
    assignees: {}  // Just assignee data
  }
}

// Avoid: Deep nesting when not needed
{
  tasks: {
    assignees: {
      teams: {
        organization: {}  // Unnecessary depth
      }
    }
  }
}
```

## Common Patterns

### Active Items

```javascript
{
  tasks: {
    $: {
      where: {
        status: { in: ['todo', 'in_progress'] },
        deletedAt: null
      }
    }
  }
}
```

### Recent Items

```javascript
{
  posts: {
    $: {
      where: {
        createdAt: { gt: Date.now() - 86400000 }  // Last 24h
      },
      order: { createdAt: 'desc' },
      limit: 20
    }
  }
}
```

### Items with Relationships

```javascript
{
  tasks: {
    $: {
      where: { hasAssignees: true }
    },
    assignees: {}
  }
}
```

## Using with InstantDB Admin SDK

```javascript
const { init } = require('@instantdb/admin');

const db = init({ 
  appId: process.env.INSTANTDB_APP_ID,
  adminToken: process.env.INSTANTDB_ADMIN_TOKEN
});

const result = await db.query({
  tasks: {
    $: {
      where: { status: 'active' },
      limit: 10
    },
    assignees: {}
  }
});

console.log(result.tasks);
```

### references/transactions.md

# InstantDB Transaction Patterns

## Transaction Structure

Use the `tx` builder for type-safe transactions:

```javascript
const { tx, id } = require('@instantdb/admin');

await db.transact([
  tx.tasks[id()].update({ title: 'New task' }),
  tx.users[userId].update({ lastSeen: Date.now() })
]);
```

## Transaction Builder API

### Update (Create or Modify)

```javascript
// Create new entity
const taskId = id();
await db.transact([
  tx.tasks[taskId].update({
    title: 'New task',
    status: 'pending'
  })
]);

// Update existing entity
await db.transact([
  tx.tasks[existingId].update({
    status: 'completed'
  })
]);
```

### Delete

```javascript
await db.transact([
  tx.tasks[taskId].delete()
]);
```

### Link

```javascript
// Create relationship
await db.transact([
  tx.tasks[taskId].link({
    assignees: userId
  })
]);

// Link multiple
await db.transact([
  tx.tasks[taskId].link({
    assignees: [user1Id, user2Id, user3Id]
  })
]);
```

### Unlink

```javascript
// Remove relationship
await db.transact([
  tx.tasks[taskId].unlink({
    assignees: userId
  })
]);
```

## Common Patterns

### Create Entity with Relationships

```javascript
const { tx, id } = require('@instantdb/admin');

const taskId = id();
const userId = id();

await db.transact([
  tx.tasks[taskId].update({ title: 'Review PR' }),
  tx.users[userId].update({ name: 'Alice' }),
  tx.tasks[taskId].link({ assignees: userId })
]);
```

### Move Entity Between States

```javascript
const { tx } = require('@instantdb/admin');

await db.transact([
  tx.tasks[taskId].update({
    status: 'completed',
    completedAt: Date.now()
  }),
  tx.boards[boardId].unlink({ activeTasks: taskId }),
  tx.boards[boardId].link({ completedTasks: taskId })
]);
```

### Batch Create

```javascript
const { tx, id } = require('@instantdb/admin');

const tasks = ['Task 1', 'Task 2', 'Task 3'];

await db.transact(
  tasks.map(title => 
    tx.tasks[id()].update({
      title,
      status: 'pending'
    })
  )
);
```

### Cascade Delete

```javascript
const { tx } = require('@instantdb/admin');

// Delete task and all its comments
const commentIds = ['comment1', 'comment2', 'comment3'];

await db.transact([
  tx.tasks[taskId].delete(),
  ...commentIds.map(commentId => tx.comments[commentId].delete())
]);
```

### Swap Relationships

```javascript
const { tx } = require('@instantdb/admin');

// Reassign task from user1 to user2
await db.transact([
  tx.tasks[taskId].unlink({ assignees: user1Id }),
  tx.tasks[taskId].link({ assignees: user2Id })
]);
```

### Conditional Update Pattern

```javascript
// Query current state
const result = await db.query({
  tasks: {
    $: { where: { id: taskId } }
  }
});

const currentStatus = result.tasks[0]?.status;

// Only update if in expected state
if (currentStatus === 'pending') {
  await db.transact([
    tx.tasks[taskId].update({
      status: 'in_progress',
      startedAt: Date.now()
    })
  ]);
}
```

## OpenClaw Workflow Pattern

Track multi-step operation progress:

```javascript
const { tx, id } = require('@instantdb/admin');

const workflowId = id();
const steps = ['Fetch Data', 'Process', 'Validate', 'Store'];

// Initialize workflow with steps
const stepIds = steps.map(() => id());

await db.transact([
  tx.workflows[workflowId].update({
    name: 'Data Pipeline',
    status: 'running',
    totalSteps: steps.length,
    currentStep: 0,
    startedAt: Date.now()
  }),
  ...steps.map((name, i) =>
    tx.steps[stepIds[i]].update({
      name,
      order: i,
      status: 'pending'
    })
  ),
  ...stepIds.map(stepId =>
    tx.workflows[workflowId].link({ steps: stepId })
  )
]);

// Execute and update each step
for (let i = 0; i < stepIds.length; i++) {
  // Mark step as running
  await db.transact([
    tx.steps[stepIds[i]].update({
      status: 'running',
      startedAt: Date.now()
    }),
    tx.workflows[workflowId].update({
      currentStep: i + 1
    })
  ]);
  
  // ... perform work ...
  
  // Mark step as complete
  await db.transact([
    tx.steps[stepIds[i]].update({
      status: 'completed',
      completedAt: Date.now()
    })
  ]);
}

// Mark workflow complete
await db.transact([
  tx.workflows[workflowId].update({
    status: 'completed',
    completedAt: Date.now()
  })
]);
```

## Advanced Patterns

### Optimistic Updates

```javascript
// Update local state immediately, then sync
const { tx, id } = require('@instantdb/admin');

function updateTaskLocally(task) {
  // Update UI optimistically
  localState.tasks.push(task);
  
  // Sync to InstantDB
  db.transact([
    tx.tasks[task.id].update(task)
  ]).catch(error => {
    // Rollback on error
    localState.tasks = localState.tasks.filter(t => t.id !== task.id);
  });
}
```

### Bulk Operations with Progress Tracking

```javascript
const { tx, id } = require('@instantdb/admin');

async function bulkImport(items, batchSize = 50) {
  const progressId = id();
  
  await db.transact([
    tx.progress[progressId].update({
      total: items.length,
      completed: 0,
      status: 'running'
    })
  ]);

  for (let i = 0; i < items.length; i += batchSize) {
    const batch = items.slice(i, i + batchSize);
    
    await db.transact(
      batch.map(item => tx.items[id()].update(item))
    );
    
    await db.transact([
      tx.progress[progressId].update({
        completed: Math.min(i + batchSize, items.length)
      })
    ]);
  }

  await db.transact([
    tx.progress[progressId].update({
      status: 'completed'
    })
  ]);
}
```

## Error Handling

Transactions are atomic - all operations succeed or all fail:

```javascript
try {
  const result = await db.transact([
    tx.tasks[id()].update({ title: 'Task' }),
    tx.invalid[id()].update({ data: 'bad' })
  ]);
  console.log('Success:', result);
} catch (error) {
  console.error('Transaction failed:', error);
  // All operations rolled back
}
```

## Performance

- Batch operations into single transaction when possible
- Each transaction is one network round-trip
- Max recommended transaction size: ~100 operations
- For larger batches, split into multiple transactions
- Use `id()` to generate UUIDs client-side


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ubyjerome",
  "slug": "instantdb",
  "displayName": "Instant DB",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770439833419,
    "commit": "https://github.com/openclaw/skills/commit/06d3f1dfc2eb42973612dc825debdae5c57cc0d5"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "instantdb-openclaw-skill",
  "version": "1.0.0",
  "description": "InstantDB integration for OpenClaw",
  "main": "scripts/instantdb.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "dependencies": {
    "@instantdb/admin": "^0.14.0",
    "ws": "^8.18.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/instantdb.js

```javascript
#!/usr/bin/env node

/**
 * InstantDB integration for OpenClaw
 * Handles admin operations and real-time subscriptions
 */

const { init, tx, id } = require('@instantdb/admin');
const { WebSocket } = require('ws');

class InstantDBClient {
  constructor(appId, adminToken) {
    this.appId = appId;
    this.adminToken = adminToken;
    this.db = init({ 
      appId, 
      adminToken 
    });
    this.subscriptions = new Map();
  }

  // ADMIN OPERATIONS

  async query(queryObj) {
    const result = await this.db.query(queryObj);
    return result;
  }

  async transact(txs) {
    const result = await this.db.transact(txs);
    return result;
  }

  async createEntity(namespace, data, entityId = null) {
    const eid = entityId || id();
    const result = await this.db.transact([
      tx[namespace][eid].update(data)
    ]);
    return { entityId: eid, result };
  }

  async updateEntity(entityId, namespace, data) {
    const result = await this.db.transact([
      tx[namespace][entityId].update(data)
    ]);
    return result;
  }

  async deleteEntity(entityId, namespace) {
    const result = await this.db.transact([
      tx[namespace][entityId].delete()
    ]);
    return result;
  }

  async linkEntities(parentId, childId, linkName) {
    const result = await this.db.transact([
      tx[linkName][parentId].link({ [linkName]: childId })
    ]);
    return result;
  }

  async unlinkEntities(parentId, childId, linkName) {
    const result = await this.db.transact([
      tx[linkName][parentId].unlink({ [linkName]: childId })
    ]);
    return result;
  }

  // REAL-TIME SUBSCRIPTIONS

  subscribe(queryObj, callback, errorCallback = null) {
    const unsubscribe = this.db.subscribeQuery(queryObj, (result) => {
      if (result.error && errorCallback) {
        errorCallback(result.error);
      } else {
        callback(result.data);
      }
    });

    const subscriptionId = Date.now().toString() + Math.random().toString(36);
    this.subscriptions.set(subscriptionId, unsubscribe);
    
    return subscriptionId;
  }

  unsubscribe(subscriptionId) {
    const unsubscribe = this.subscriptions.get(subscriptionId);
    if (unsubscribe) {
      unsubscribe();
      this.subscriptions.delete(subscriptionId);
    }
  }

  unsubscribeAll() {
    for (const unsubscribe of this.subscriptions.values()) {
      unsubscribe();
    }
    this.subscriptions.clear();
  }
}

// CLI INTERFACE

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 1) {
    console.error('Usage: instantdb.js <command> [args...]');
    console.error('Commands: query, create, update, delete, link, unlink, subscribe, transact');
    process.exit(1);
  }

  const appId = process.env.INSTANTDB_APP_ID;
  const adminToken = process.env.INSTANTDB_ADMIN_TOKEN;

  if (!appId) {
    console.error('Error: INSTANTDB_APP_ID environment variable not set');
    process.exit(1);
  }

  if (!adminToken) {
    console.error('Error: INSTANTDB_ADMIN_TOKEN environment variable not set');
    process.exit(1);
  }

  const client = new InstantDBClient(appId, adminToken);
  const command = args[0];

  try {
    switch (command) {
      case 'query': {
        const query = JSON.parse(args[1]);
        const result = await client.query(query);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'create': {
        const namespace = args[1];
        const data = JSON.parse(args[2]);
        const entityId = args[3] || null;
        const result = await client.createEntity(namespace, data, entityId);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'update': {
        const entityId = args[1];
        const namespace = args[2];
        const data = JSON.parse(args[3]);
        const result = await client.updateEntity(entityId, namespace, data);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'delete': {
        const entityId = args[1];
        const namespace = args[2];
        const result = await client.deleteEntity(entityId, namespace);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'link': {
        const parentId = args[1];
        const childId = args[2];
        const linkName = args[3];
        const result = await client.linkEntities(parentId, childId, linkName);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'unlink': {
        const parentId = args[1];
        const childId = args[2];
        const linkName = args[3];
        const result = await client.unlinkEntities(parentId, childId, linkName);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'subscribe': {
        const query = JSON.parse(args[1]);
        const duration = parseInt(args[2] || '60', 10);
        
        console.error(`Subscribing to query. Listening for ${duration}s...`);
        
        const subscriptionId = client.subscribe(
          query,
          (data) => {
            console.log(JSON.stringify({ type: 'update', data }, null, 2));
          },
          (error) => {
            console.error(JSON.stringify({ type: 'error', error }, null, 2));
          }
        );

        await new Promise(resolve => setTimeout(resolve, duration * 1000));
        
        client.unsubscribe(subscriptionId);
        console.error('Subscription ended');
        break;
      }

      case 'transact': {
        const txs = JSON.parse(args[1]);
        const result = await client.transact(txs);
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      default:
        console.error(`Unknown command: ${command}`);
        process.exit(1);
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

if (require.main === module) {
  main().catch(error => {
    console.error(error);
    process.exit(1);
  });
}

module.exports = { InstantDBClient };
```

