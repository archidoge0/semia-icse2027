---
name: omnifocus
description: "Manage OmniFocus tasks via JavaScript for Automation (JXA) scripts. Use when the user asks Clawdbot to interact with OmniFocus, including - (1) Adding tasks to inbox, (2) Listing or searching tasks (inbox, available, flagged, overdue, due soon), (3) Completing tasks, (4) Updating task properties (notes, due dates, flags), (5) Getting OmniFocus statistics, (6) Reporting on task status, or (7) Acting on tasks in OmniFocus based on user queries."
---

# OmniFocus Task Management

Automate OmniFocus task management via JavaScript for Automation (JXA) scripts.

## Quick Start

All scripts are located in the `scripts/` directory and use JXA. Run with:

```bash
osascript -l JavaScript scripts/<script-name>.js [args]
```

**Key Scripts:**
- `add_task.js` - Add task to inbox
- `list_tasks.js` - List tasks with filters
- `search_tasks.js` - Search tasks by keyword
- `complete_task.js` - Complete a task by name
- `update_task.js` - Update task properties
- `get_stats.js` - Get OmniFocus statistics

## Core Operations

### Adding Tasks

```bash
osascript -l JavaScript scripts/add_task.js "Task name" ["Note"] ["YYYY-MM-DD"]
```

**Examples:**
```bash
osascript -l JavaScript scripts/add_task.js "Buy groceries"
osascript -l JavaScript scripts/add_task.js "Review doc" "Check sections 1-3"
osascript -l JavaScript scripts/add_task.js "Submit report" "Q1" "2026-01-31"
```

**Returns:** Task ID

### Listing Tasks

```bash
osascript -l JavaScript scripts/list_tasks.js [filter] [limit]
```

**Filters:**
- `inbox` - Inbox tasks
- `available` - Available (unblocked) tasks (default)
- `flagged` - Flagged tasks
- `due-soon` - Due within 3 days
- `overdue` - Past due
- `all` - All incomplete tasks

**Returns:** JSON array with task details (name, id, note, dueDate, flagged, project, tags)

### Searching Tasks

```bash
osascript -l JavaScript scripts/search_tasks.js "keyword" [limit]
```

Searches task names and notes. Case-insensitive.

**Returns:** JSON array of matching tasks

### Completing Tasks

```bash
osascript -l JavaScript scripts/complete_task.js "Task name"
```

Searches inbox first, then all tasks. Completes first match.

### Updating Tasks

```bash
osascript -l JavaScript scripts/update_task.js "Task name" [--note "text"] [--due "YYYY-MM-DD"] [--flag true/false]
```

**Examples:**
```bash
osascript -l JavaScript scripts/update_task.js "Review" --note "Added notes"
osascript -l JavaScript scripts/update_task.js "Submit" --due "2026-02-01"
osascript -l JavaScript scripts/update_task.js "Important" --flag true
```

### Getting Statistics

```bash
osascript -l JavaScript scripts/get_stats.js
```

**Returns:** JSON with counts:
- total, incomplete, inbox
- flagged, overdue, dueSoon
- available, blocked

## Usage Guidelines

### When Responding to User Queries

1. **List tasks** before acting on them to confirm targets
2. **Parse JSON output** for structured processing
3. **Present results** in user-friendly format (not raw JSON)
4. **Confirm operations** before completing or modifying tasks
5. **Handle errors gracefully** (task not found, etc.)

### Common Patterns

**Daily Review:**
```bash
# Statistics overview
osascript -l JavaScript scripts/get_stats.js

# What needs attention
osascript -l JavaScript scripts/list_tasks.js overdue
osascript -l JavaScript scripts/list_tasks.js due-soon
```

**Task Queries:**
```bash
# "What's in my inbox?"
osascript -l JavaScript scripts/list_tasks.js inbox

# "What are my next actions?"
osascript -l JavaScript scripts/list_tasks.js available 10

# "Show my flagged tasks"
osascript -l JavaScript scripts/list_tasks.js flagged
```

**Task Management:**
```bash
# "Add a task to call John"
osascript -l JavaScript scripts/add_task.js "Call John"

# "Find tasks about the project"
osascript -l JavaScript scripts/search_tasks.js "project"

# "Mark 'Buy milk' as complete"
osascript -l JavaScript scripts/complete_task.js "Buy milk"

# "Flag the review task"
osascript -l JavaScript scripts/update_task.js "Review" --flag true
```

### Output Handling

Scripts return JSON for structured data. When presenting to users:

1. Parse the JSON
2. Format results clearly
3. Summarize counts and key information
4. Highlight urgent items (overdue, due soon)

**Example response format:**
```
Found 3 overdue tasks:
• Submit Q1 report (due Jan 20)
• Review contract (due Jan 23)
• Call vendor (due Jan 24)

And 5 tasks due in the next 3 days:
• [list tasks]

Would you like me to flag or update any of these?
```

### Error Handling

Common errors:
- **Task not found** - Double-check name or search first
- **No tasks** - Empty result, report clearly
- **Invalid date** - Use YYYY-MM-DD format
- **OmniFocus not running** - Scripts require OmniFocus

### Multi-Step Operations

**Find then act:**
```bash
# 1. Search for task
RESULTS=$(osascript -l JavaScript scripts/search_tasks.js "meeting")

# 2. Parse and identify target task name

# 3. Complete the task
osascript -l JavaScript scripts/complete_task.js "Team meeting notes"
```

## Technical Reference

For detailed API information and advanced usage, see:
- **JXA API Reference:** `references/jxa-api.md` - Object model and methods
- **Automation Guide:** `references/automation-guide.md` - Detailed script documentation and workflows

Read these files when:
- Building complex queries
- Understanding OmniFocus data model
- Implementing custom workflows
- Debugging scripts

## Requirements

- macOS
- OmniFocus installed and running
- Scripts have execute permissions (chmod +x)

## Notes

- Scripts use JXA (JavaScript for Automation), not AppleScript
- Task matching is case-sensitive for exact names, case-insensitive for searches
- Date format: YYYY-MM-DD (ISO 8601)
- All operations are performed on the default OmniFocus document
- Scripts are read-only safe except for add, complete, and update operations

## [Additional Markdown]

### references/automation-guide.md

# OmniFocus Automation Guide

## Automation Methods

OmniFocus supports multiple automation approaches:

### 1. JavaScript for Automation (JXA) - Recommended

**Pros:**
- Native JavaScript syntax
- Direct access to OmniFocus data model
- No compilation needed
- Can be run from command line via `osascript -l JavaScript`
- Returns structured data easily (JSON)

**Cons:**
- macOS only
- Requires OmniFocus to be installed

**Usage:**
```bash
osascript -l JavaScript script.js arg1 arg2
```

### 2. AppleScript

**Pros:**
- Well-documented
- Mature and stable
- Widely supported

**Cons:**
- Less familiar syntax
- More verbose
- Harder to parse output

**Not used in this skill** (JXA is preferred)

### 3. Omni Automation (Plugin-based)

**Pros:**
- Cross-platform (iOS/macOS)
- Can be installed as plugins
- Rich UI integration

**Cons:**
- More complex setup
- Requires plugin packaging
- Not suitable for command-line automation

**Not used in this skill** (designed for command-line use)

### 4. SQLite Database Access

**Pros:**
- Direct database access
- Can read without running OmniFocus
- Very fast for queries

**Cons:**
- **Read-only** (modifying database directly can corrupt it)
- Database format may change
- Requires finding database location
- Complex schema

**Use case:** Reading tasks only, when OmniFocus isn't running

**Database location:**
```
~/Library/Group Containers/34YW5XSRB7.com.omnigroup.OmniFocus/Library/Caches/com.omnigroup.OmniFocus3.MacRelease/OmniFocusDatabase2
```

## Script Architecture

All scripts in this skill use JXA and follow this pattern:

```javascript
#!/usr/bin/env osascript -l JavaScript

function run(args) {
    const of = Application('OmniFocus');
    const doc = of.defaultDocument;
    
    // Parse arguments
    // Perform operations
    // Return results (usually JSON)
    
    return JSON.stringify(result, null, 2);
}
```

## Available Scripts

### add_task.js
Add a new task to inbox.

**Usage:**
```bash
osascript -l JavaScript add_task.js "Task name" ["Note text"] ["Due date YYYY-MM-DD"]
```

**Examples:**
```bash
osascript -l JavaScript add_task.js "Buy groceries"
osascript -l JavaScript add_task.js "Review document" "Check for errors"
osascript -l JavaScript add_task.js "Submit report" "Q1 analysis" "2026-01-31"
```

### list_tasks.js
List tasks with various filters.

**Usage:**
```bash
osascript -l JavaScript list_tasks.js [filter] [limit]
```

**Filters:**
- `inbox` - Tasks in inbox
- `available` - Available (unblocked) tasks
- `flagged` - Flagged tasks
- `due-soon` - Due within 3 days
- `overdue` - Past due date
- `all` - All incomplete tasks

**Examples:**
```bash
osascript -l JavaScript list_tasks.js available 10
osascript -l JavaScript list_tasks.js overdue
osascript -l JavaScript list_tasks.js inbox
```

**Output:** JSON array of tasks with properties:
- name
- id
- note
- dueDate (ISO string or null)
- flagged
- project
- tags

### search_tasks.js
Search tasks by keyword in name or note.

**Usage:**
```bash
osascript -l JavaScript search_tasks.js "search term" [limit]
```

**Examples:**
```bash
osascript -l JavaScript search_tasks.js "meeting"
osascript -l JavaScript search_tasks.js "client" 5
```

### complete_task.js
Mark a task as complete by name.

**Usage:**
```bash
osascript -l JavaScript complete_task.js "Task name"
```

**Examples:**
```bash
osascript -l JavaScript complete_task.js "Buy groceries"
```

**Note:** Searches inbox first, then all tasks. Completes the first match.

### update_task.js
Update task properties.

**Usage:**
```bash
osascript -l JavaScript update_task.js "Task name" [--note "text"] [--due "YYYY-MM-DD"] [--flag true/false]
```

**Examples:**
```bash
osascript -l JavaScript update_task.js "Review code" --note "Check PR #123"
osascript -l JavaScript update_task.js "Submit report" --due "2026-02-01"
osascript -l JavaScript update_task.js "Important task" --flag true
osascript -l JavaScript update_task.js "Task" --note "Updated" --due "2026-01-31" --flag true
```

### get_stats.js
Get OmniFocus statistics.

**Usage:**
```bash
osascript -l JavaScript get_stats.js
```

**Output:** JSON object with counts:
- total - All tasks
- incomplete - Incomplete tasks
- inbox - Tasks in inbox
- flagged - Flagged tasks
- overdue - Overdue tasks
- dueSoon - Due within 3 days
- available - Available (unblocked) tasks
- blocked - Blocked tasks

## Common Workflows

### Daily Review
```bash
# Get statistics
osascript -l JavaScript get_stats.js

# Check overdue tasks
osascript -l JavaScript list_tasks.js overdue

# Check what's due soon
osascript -l JavaScript list_tasks.js due-soon 10

# Review inbox
osascript -l JavaScript list_tasks.js inbox
```

### Task Management
```bash
# Add a task
osascript -l JavaScript add_task.js "New task" "With note" "2026-01-31"

# Search for tasks
osascript -l JavaScript search_tasks.js "project"

# Complete a task
osascript -l JavaScript complete_task.js "Completed task"

# Update task details
osascript -l JavaScript update_task.js "Task name" --flag true --due "2026-02-01"
```

### Focused Work Lists
```bash
# Get available tasks (next actions)
osascript -l JavaScript list_tasks.js available 10

# Get flagged tasks (priorities)
osascript -l JavaScript list_tasks.js flagged
```

## Error Handling

Scripts handle common errors:
- Missing required arguments
- Task not found
- Invalid date formats
- OmniFocus not running

Check script output for error messages.

## Integration Tips

### Parse JSON Output
```bash
# Using jq
osascript -l JavaScript list_tasks.js available | jq '.[].name'

# Using Python
osascript -l JavaScript get_stats.js | python3 -c "import sys, json; print(json.load(sys.stdin)['inbox'])"
```

### Use with Clawdbot
When using these scripts through Clawdbot:
1. Always use full paths to scripts
2. Parse JSON output for structured data
3. Present results in user-friendly format
4. Batch operations when possible (e.g., list then complete)

### Shell Functions
Add to your shell profile for quick access:
```bash
of-add() {
    osascript -l JavaScript ~/.../scripts/add_task.js "$@"
}

of-list() {
    osascript -l JavaScript ~/.../scripts/list_tasks.js "$@"
}

of-stats() {
    osascript -l JavaScript ~/.../scripts/get_stats.js
}
```

### references/jxa-api.md

# OmniFocus JXA (JavaScript for Automation) API Reference

## Overview

OmniFocus supports automation via JavaScript for Automation (JXA), which allows direct access to the OmniFocus data model. This reference covers key objects and methods for task management.

## Key Objects

### Application & Document

```javascript
const of = Application('OmniFocus');
const doc = of.defaultDocument;
```

### Database Object

The Database is the top-level container for all OmniFocus data.

**Properties:**
- `inbox` - Inbox tasks
- `library` - All projects and folders
- `tags` - All tags
- `flattenedTasks` - Flat array of all tasks
- `flattenedProjects` - Flat array of all projects
- `flattenedTags` - Flat array of all tags

### Task Object

**Properties:**
- `name()` / `name = value` - Task name
- `note()` / `note = value` - Task note
- `completed()` / `completed = value` - Completion status (boolean)
- `completionDate()` / `completionDate = value` - Date completed
- `dueDate()` / `dueDate = value` - Due date
- `deferDate()` / `deferDate = value` - Defer until date
- `flagged()` / `flagged = value` - Flagged status (boolean)
- `estimatedMinutes()` / `estimatedMinutes = value` - Time estimate
- `blocked()` - Whether task is blocked
- `containingProject()` - Parent project
- `tags()` - Array of assigned tags
- `id()` - Unique task identifier

**Methods:**
- `markComplete()` - Mark task as complete
- `markIncomplete()` - Mark task as incomplete

### Project Object

**Properties:**
- `name()` / `name = value` - Project name
- `note()` / `note = value` - Project note
- `status()` - Project status
- `completed()` / `completed = value` - Completion status
- `dueDate()` / `dueDate = value` - Project due date
- `containsSingletonActions()` - Whether project is a single actions list
- `sequential()` / `sequential = value` - Sequential vs parallel
- `tasks()` - Array of project tasks
- `flattenedTasks()` - All tasks including nested ones

### Tag Object

**Properties:**
- `name()` / `name = value` - Tag name
- `tasks()` - Tasks with this tag

## Common Patterns

### Query Tasks

Use `whose()` to filter tasks:

```javascript
// Get incomplete tasks
const incompleteTasks = doc.flattenedTasks.whose({completed: false})();

// Get flagged tasks
const flaggedTasks = doc.flattenedTasks.whose({flagged: true})();

// Get overdue tasks
const now = new Date();
const overdueTasks = doc.flattenedTasks.whose({
    completed: false,
    dueDate: {_lessThan: now}
})();

// Get available (unblocked) tasks
const availableTasks = doc.flattenedTasks.whose({
    completed: false,
    blocked: false
})();
```

### Create Tasks

```javascript
// Create inbox task
const task = of.InboxTask({
    name: "Task name",
    note: "Task note"
});
doc.inboxTasks.push(task);

// Set properties after creation
task.dueDate = new Date("2026-01-30");
task.flagged = true;
```

### Search by Name

```javascript
// Find task by exact name
const tasks = doc.flattenedTasks.whose({name: "Task name"})();

// Find project by name
const projects = doc.flattenedProjects.whose({name: "Project name"})();

// Manual text search
const searchTerm = "keyword";
const results = [];
const allTasks = doc.flattenedTasks();

for (let i = 0; i < allTasks.length; i++) {
    const task = allTasks[i];
    if (task.name().toLowerCase().includes(searchTerm.toLowerCase())) {
        results.push(task);
    }
}
```

### Date Handling

```javascript
// Create date from string
const date = new Date("2026-01-30");

// Set due date
task.dueDate = date;

// Check if task has due date
if (task.dueDate()) {
    console.log("Due: " + task.dueDate().toISOString());
}

// Clear due date
task.dueDate = null;
```

### Iterate Tasks

```javascript
// Simple iteration
const tasks = doc.inboxTasks();
for (let i = 0; i < tasks.length; i++) {
    console.log(tasks[i].name());
}

// With filtering
doc.flattenedTasks.whose({completed: false})().forEach(task => {
    console.log(task.name());
});
```

## Return Values

JXA methods return values differently:
- Property getters: Call with `()` - e.g., `task.name()`
- Property setters: Assign directly - e.g., `task.name = "New name"`
- Arrays: Return native JavaScript arrays
- Objects: Return OmniFocus object references

## Error Handling

```javascript
try {
    // OmniFocus operations
    const task = doc.flattenedTasks.whose({name: "Task"})()[0];
    task.completed = true;
} catch (e) {
    console.log("Error: " + e.message);
}
```

## Best Practices

1. **Always check array length** before accessing elements:
   ```javascript
   const tasks = doc.inboxTasks();
   if (tasks.length > 0) {
       const task = tasks[0];
   }
   ```

2. **Use `whose()` for filtering** instead of manual loops when possible

3. **Return JSON** for script output to make it easy to parse:
   ```javascript
   return JSON.stringify(results, null, 2);
   ```

4. **Handle missing values** gracefully:
   ```javascript
   const note = task.note() || "";
   const project = task.containingProject() ? task.containingProject().name() : "Inbox";
   ```

5. **Convert dates to ISO strings** for portability:
   ```javascript
   dueDate: task.dueDate() ? task.dueDate().toISOString() : null
   ```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shenzo1",
  "slug": "omnifocus",
  "displayName": "OmniFocus",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769325098106,
    "commit": "https://github.com/clawdbot/skills/commit/7d7736297a57946894d78f5a1d97a79610ac0132"
  },
  "history": []
}
```

### scripts/add_task.js

```javascript
#!/usr/bin/env osascript -l JavaScript

// Add a task to OmniFocus inbox
// Usage: osascript -l JavaScript add_task.js "Task name" ["Note text"] ["Due date YYYY-MM-DD"]

function run(args) {
    const of = Application('OmniFocus');
    const doc = of.defaultDocument;
    
    if (args.length === 0) {
        console.log("Error: Task name required");
        return;
    }
    
    const taskName = args[0];
    const note = args.length > 1 ? args[1] : "";
    const dueDate = args.length > 2 ? args[2] : null;
    
    const task = of.InboxTask({
        name: taskName,
        note: note
    });
    
    doc.inboxTasks.push(task);
    
    // Set due date if provided
    if (dueDate) {
        try {
            const date = new Date(dueDate);
            task.dueDate = date;
        } catch (e) {
            console.log("Warning: Could not parse due date: " + dueDate);
        }
    }
    
    console.log("Task added: " + taskName);
    return task.id();
}
```

### scripts/complete_task.js

```javascript
#!/usr/bin/env osascript -l JavaScript

// Complete a task in OmniFocus by name (searches inbox and all tasks)
// Usage: osascript -l JavaScript complete_task.js "Task name"

function run(args) {
    const of = Application('OmniFocus');
    const doc = of.defaultDocument;
    
    if (args.length === 0) {
        console.log("Error: Task name required");
        return;
    }
    
    const taskName = args[0];
    
    // Search inbox first
    const inboxTasks = doc.inboxTasks();
    for (let i = 0; i < inboxTasks.length; i++) {
        if (inboxTasks[i].name() === taskName && !inboxTasks[i].completed()) {
            try {
                inboxTasks[i].markComplete();
                console.log("Task completed: " + taskName);
                return true;
            } catch (e) {
                console.log("Error: " + e.message);
                return false;
            }
        }
    }
    
    // If not found, search all tasks
    const allTasks = doc.flattenedTasks();
    for (let i = 0; i < allTasks.length; i++) {
        if (allTasks[i].name() === taskName && !allTasks[i].completed()) {
            try {
                allTasks[i].markComplete();
                console.log("Task completed: " + taskName);
                return true;
            } catch (e) {
                console.log("Error: " + e.message);
                return false;
            }
        }
    }
    
    console.log("Task not found: " + taskName);
    return false;
}
```

### scripts/get_stats.js

```javascript
#!/usr/bin/env osascript -l JavaScript

// Get OmniFocus statistics
// Usage: osascript -l JavaScript get_stats.js

function run(args) {
    const of = Application('OmniFocus');
    const doc = of.defaultDocument;
    
    const allTasks = doc.flattenedTasks();
    const inboxTasks = doc.inboxTasks();
    
    const now = new Date();
    const threeDaysFromNow = new Date();
    threeDaysFromNow.setDate(threeDaysFromNow.getDate() + 3);
    
    let incomplete = 0;
    let flagged = 0;
    let overdue = 0;
    let dueSoon = 0;
    let available = 0;
    let blocked = 0;
    
    for (let i = 0; i < allTasks.length; i++) {
        const task = allTasks[i];
        const isComplete = task.completed();
        
        if (!isComplete) {
            incomplete++;
            
            if (task.flagged()) {
                flagged++;
            }
            
            const dueDate = task.dueDate();
            if (dueDate) {
                if (dueDate < now) {
                    overdue++;
                } else if (dueDate >= now && dueDate < threeDaysFromNow) {
                    dueSoon++;
                }
            }
            
            if (task.blocked && task.blocked()) {
                blocked++;
            } else {
                available++;
            }
        }
    }
    
    const stats = {
        total: allTasks.length,
        incomplete: incomplete,
        inbox: inboxTasks.length,
        flagged: flagged,
        overdue: overdue,
        dueSoon: dueSoon,
        available: available,
        blocked: blocked
    };
    
    return JSON.stringify(stats, null, 2);
}
```

### scripts/list_tasks.js

```javascript
#!/usr/bin/env osascript -l JavaScript

// List tasks from OmniFocus
// Usage: osascript -l JavaScript list_tasks.js [filter] [limit]
// Filters: inbox, available, flagged, due-soon, overdue, all
// Default: available tasks (limit 20)

function run(args) {
    const of = Application('OmniFocus');
    const doc = of.defaultDocument;
    
    const filter = args.length > 0 ? args[0] : "available";
    const limit = args.length > 1 ? parseInt(args[1]) : 20;
    
    const results = [];
    const now = new Date();
    const threeDaysFromNow = new Date();
    threeDaysFromNow.setDate(threeDaysFromNow.getDate() + 3);
    
    if (filter === "inbox") {
        const inboxTasks = doc.inboxTasks();
        const count = Math.min(inboxTasks.length, limit);
        
        for (let i = 0; i < count; i++) {
            results.push(formatTask(inboxTasks[i]));
        }
    } else {
        const allTasks = doc.flattenedTasks();
        
        for (let i = 0; i < allTasks.length && results.length < limit; i++) {
            const task = allTasks[i];
            
            if (task.completed()) {
                continue;
            }
            
            let include = false;
            
            switch(filter) {
                case "flagged":
                    include = task.flagged();
                    break;
                case "available":
                    include = !task.blocked || !task.blocked();
                    break;
                case "due-soon":
                    const dueDate = task.dueDate();
                    include = dueDate && dueDate < threeDaysFromNow && dueDate >= now;
                    break;
                case "overdue":
                    const taskDueDate = task.dueDate();
                    include = taskDueDate && taskDueDate < now;
                    break;
                case "all":
                    include = true;
                    break;
                default:
                    console.log("Unknown filter: " + filter);
                    return;
            }
            
            if (include) {
                results.push(formatTask(task));
            }
        }
    }
    
    return JSON.stringify(results, null, 2);
}

function formatTask(task) {
    const project = task.containingProject();
    const tags = task.tags();
    
    return {
        name: task.name(),
        id: task.id(),
        note: task.note() || "",
        dueDate: task.dueDate() ? task.dueDate().toISOString() : null,
        flagged: task.flagged(),
        project: project ? project.name() : "Inbox",
        tags: tags.map(t => t.name()).join(", ")
    };
}
```

### scripts/search_tasks.js

```javascript
#!/usr/bin/env osascript -l JavaScript

// Search tasks in OmniFocus by keyword
// Usage: osascript -l JavaScript search_tasks.js "search term" [limit]

function run(args) {
    const of = Application('OmniFocus');
    const doc = of.defaultDocument;
    
    if (args.length === 0) {
        console.log("Error: Search term required");
        return;
    }
    
    const searchTerm = args[0].toLowerCase();
    const limit = args.length > 1 ? parseInt(args[1]) : 20;
    
    const allTasks = doc.flattenedTasks();
    const results = [];
    
    for (let i = 0; i < allTasks.length && results.length < limit; i++) {
        const task = allTasks[i];
        
        if (task.completed()) {
            continue;
        }
        
        const name = task.name().toLowerCase();
        const note = (task.note() || "").toLowerCase();
        
        if (name.includes(searchTerm) || note.includes(searchTerm)) {
            const project = task.containingProject();
            const tags = task.tags();
            
            results.push({
                name: task.name(),
                id: task.id(),
                note: task.note() || "",
                dueDate: task.dueDate() ? task.dueDate().toISOString() : null,
                flagged: task.flagged(),
                project: project ? project.name() : "Inbox",
                tags: tags.map(t => t.name()).join(", ")
            });
        }
    }
    
    return JSON.stringify(results, null, 2);
}
```

### scripts/update_task.js

```javascript
#!/usr/bin/env osascript -l JavaScript

// Update a task in OmniFocus
// Usage: osascript -l JavaScript update_task.js "Task name" [--note "New note"] [--due "YYYY-MM-DD"] [--flag true/false]

function run(args) {
    const of = Application('OmniFocus');
    const doc = of.defaultDocument;
    
    if (args.length === 0) {
        console.log("Error: Task name required");
        return;
    }
    
    const taskName = args[0];
    let newNote = null;
    let newDueDate = null;
    let newFlagged = null;
    
    // Parse arguments
    for (let i = 1; i < args.length; i++) {
        if (args[i] === "--note" && i + 1 < args.length) {
            newNote = args[i + 1];
            i++;
        } else if (args[i] === "--due" && i + 1 < args.length) {
            newDueDate = args[i + 1];
            i++;
        } else if (args[i] === "--flag" && i + 1 < args.length) {
            newFlagged = args[i + 1] === "true";
            i++;
        }
    }
    
    // Search for task in inbox first
    const inboxTasks = doc.inboxTasks();
    for (let i = 0; i < inboxTasks.length; i++) {
        if (inboxTasks[i].name() === taskName) {
            updateTaskProperties(inboxTasks[i], newNote, newDueDate, newFlagged);
            console.log("Task updated: " + taskName);
            return true;
        }
    }
    
    // Search all tasks
    const allTasks = doc.flattenedTasks();
    for (let i = 0; i < allTasks.length; i++) {
        if (allTasks[i].name() === taskName && !allTasks[i].completed()) {
            updateTaskProperties(allTasks[i], newNote, newDueDate, newFlagged);
            console.log("Task updated: " + taskName);
            return true;
        }
    }
    
    console.log("Task not found: " + taskName);
    return false;
}

function updateTaskProperties(task, newNote, newDueDate, newFlagged) {
    if (newNote !== null) {
        task.note = newNote;
        console.log("Updated note");
    }
    
    if (newDueDate !== null) {
        try {
            task.dueDate = new Date(newDueDate);
            console.log("Updated due date to: " + newDueDate);
        } catch (e) {
            console.log("Error: Could not parse date: " + newDueDate);
        }
    }
    
    if (newFlagged !== null) {
        task.flagged = newFlagged;
        console.log("Updated flag to: " + newFlagged);
    }
}
```

