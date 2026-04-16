# Task-Todo Agent Skill

## Overview

A task management agent skill that provides persistent task storage and management using SQLite database. This skill enables AI agents to create, read, update, delete, and query tasks with status tracking and priority management.

## Capabilities

- **Task Creation**: Add new tasks with title, description, status, and priority
- **Task Retrieval**: Get single tasks or list all tasks
- **Task Filtering**: Filter tasks by status or priority
- **Task Updates**: Modify any task field (title, description, status, priority)
- **Task Deletion**: Remove tasks from the database
- **Persistent Storage**: All tasks stored in SQLite database with automatic timestamps

## Usage

### Command Line Interface

```bash
# Add task
python task_skill.py add "Task title" "Description" --status pending --priority high

# List all tasks
python task_skill.py list

# Filter by status
python task_skill.py list --status in_progress

# Filter by priority
python task_skill.py list --priority urgent

# Get task details
python task_skill.py get 1

# Update task
python task_skill.py update 1 --status completed --priority low

# Delete task
python task_skill.py delete 1
```

## Data Model

### Task Fields

| Field | Type | Description | Required | Default |
|-------|------|-------------|----------|---------|
| id | INTEGER | Auto-generated task ID | Auto | - |
| title | TEXT | Task title | Yes | - |
| description | TEXT | Task description | No | "" |
| status | TEXT | Task status | Yes | "pending" |
| priority | TEXT | Task priority | Yes | "medium" |
| created_at | TIMESTAMP | Creation timestamp | Auto | Current time |
| updated_at | TIMESTAMP | Last update timestamp | Auto | Current time |

### Status Values

- `pending` - Task is pending and not started
- `in_progress` - Task is currently being worked on
- `completed` - Task is finished
- `blocked` - Task is blocked and cannot proceed

### Priority Values

- `low` - Low priority task
- `medium` - Medium priority task (default)
- `high` - High priority task
- `urgent` - Urgent task requiring immediate attention

## Response Format

All agent methods return a dictionary with a `success` field:

### Successful Add
```python
{
    "success": True,
    "task_id": 1,
    "message": "Task created with ID: 1"
}
```

### Successful List
```python
{
    "success": True,
    "tasks": [
        {
            "id": 1,
            "title": "Task title",
            "description": "Task description",
            "status": "pending",
            "priority": "medium",
            "created_at": "2026-02-11T10:30:00",
            "updated_at": "2026-02-11T10:30:00"
        }
    ],
    "count": 1
}
```

### Successful Get
```python
{
    "success": True,
    "task": {
        "id": 1,
        "title": "Task title",
        "description": "Task description",
        "status": "pending",
        "priority": "medium",
        "created_at": "2026-02-11T10:30:00",
        "updated_at": "2026-02-11T10:30:00"
    }
}
```

### Failed Operation
```python
{
    "success": False,
    "message": "Task 1 not found"
}
```

## Database

- **Database File**: `tasks.db` (created automatically in current directory)
- **Database Type**: SQLite3
- **Schema Constraints**: Status and priority values are validated at database level
- **Timestamps**: Automatically managed by the database

## Dependencies

None - uses Python's built-in `sqlite3` module.

## Use Cases

1. **Task Tracking**: Track personal or project tasks with status and priority
2. **TODO Management**: Maintain a persistent TODO list
3. **Workflow Automation**: Integrate task management into automated workflows
4. **Project Management**: Simple project task tracking
5. **Agent Memory**: Provide AI agents with persistent task storage

## Notes

- The database connection is persistent across operations
- Always call `agent.close()` when finished to properly close the database
- Use context manager pattern for automatic cleanup:
  ```python
  with TaskAgent() as agent:
      agent.add_task("Task", "Description")
  ```
- Task IDs are auto-incrementing integers starting from 1
- All timestamps are in ISO 8601 format

## [Additional Markdown]

### README.md

# Task-Todo Agent Skill

A Python-based task management agent with SQLite database integration. Manage your tasks with statuses, priorities, and full CRUD operations via command-line interface.

## Features

- ✅ **CRUD Operations**: Create, read, update, and delete tasks
- 📊 **Status Tracking**: Track tasks with statuses: `pending`, `in_progress`, `completed`, `blocked`
- 🎯 **Priority Levels**: Organize by priority: `low`, `medium`, `high`, `urgent`
- 💾 **SQLite Database**: Persistent storage with automatic timestamps
- 🖥️ **CLI Interface**: Easy-to-use command-line interface
- 🔍 **Filtering**: List tasks by status or priority

## Installation

No external dependencies required! Uses Python's built-in `sqlite3` module.

```bash
cd task-todo
python task_skill.py
```

## Usage

### Add a Task

```bash
python task_skill.py add "Task title" ["Optional description"] [--status STATUS] [--priority PRIORITY]
```

Examples:
```bash
# Simple task
python task_skill.py add "Write documentation"

# Task with description
python task_skill.py add "Write documentation" "Create comprehensive README"

# Task with priority
python task_skill.py add "Fix critical bug" "System crashes on startup" --priority urgent --status in_progress
```

### List Tasks

```bash
# List all tasks
python task_skill.py list

# Filter by status
python task_skill.py list --status pending
python task_skill.py list --status in_progress

# Filter by priority
python task_skill.py list --priority urgent
python task_skill.py list --priority high
```

### Get Task Details

```bash
python task_skill.py get <task_id>
```

Example:
```bash
python task_skill.py get 1
```

### Update a Task

```bash
python task_skill.py update <task_id> [--title TITLE] [--description DESC] [--status STATUS] [--priority PRIORITY]
```

Examples:
```bash
# Update status
python task_skill.py update 1 --status completed

# Update priority
python task_skill.py update 2 --priority high

# Update multiple fields
python task_skill.py update 3 --title "New title" --status in_progress --priority urgent
```

### Delete a Task

```bash
python task_skill.py delete <task_id>
```

Example:
```bash
python task_skill.py delete 5
```

## Field Options

### Status
- `pending` - Task is pending (default)
- `in_progress` - Task is currently being worked on
- `completed` - Task is finished
- `blocked` - Task is blocked/cannot proceed

### Priority
- `low` - Low priority task
- `medium` - Medium priority task (default)
- `high` - High priority task
- `urgent` - Urgent task requiring immediate attention

## Database Schema

Tasks are stored with the following fields:

| Field | Type | Description |
|-------|------|-------------|
| id | INTEGER | Auto-incrementing primary key |
| title | TEXT | Task title (required) |
| description | TEXT | Task description |
| status | TEXT | Task status (constrained) |
| priority | TEXT | Task priority (constrained) |
| created_at | TIMESTAMP | Automatic creation timestamp |
| updated_at | TIMESTAMP | Automatic update timestamp |

## Programmatic Usage

You can also use the TaskAgent class in your Python code:

```python
from task_skill import TaskAgent

# Initialize agent
agent = TaskAgent()

# Add a task
result = agent.add_task(
    title="Implement new feature",
    description="Add user authentication",
    status="pending",
    priority="high"
)
print(f"Created task ID: {result['task_id']}")

# List all tasks
result = agent.list_tasks()
for task in result['tasks']:
    print(f"{task['id']}: {task['title']} [{task['status']}]")

# Update a task
agent.update_task(1, status="in_progress")

# Get specific task
result = agent.get_task(1)
if result['success']:
    print(result['task'])

# Delete a task
agent.delete_task(5)

# Close connection when done
agent.close()
```

## Database Location

By default, the database is stored as `tasks.db` in the current directory. The database file is created automatically on first use.

## Examples

### Typical Workflow

```bash
# Add some tasks
python task_skill.py add "Review pull requests" --priority high
python task_skill.py add "Update documentation" --priority medium
python task_skill.py add "Fix bug #123" "Memory leak in auth module" --priority urgent

# List all pending tasks
python task_skill.py list --status pending

# Start working on a task
python task_skill.py update 1 --status in_progress

# Complete a task
python task_skill.py update 1 --status completed

# List high priority tasks
python task_skill.py list --priority high

# View task details
python task_skill.py get 3

# Delete completed tasks
python task_skill.py delete 1
```

## License

MIT License - feel free to use and modify as needed!


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "makkzone",
  "slug": "task-todo",
  "displayName": "Task ToDo",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770864301320,
    "commit": "https://github.com/openclaw/skills/commit/a1468540be22d59647c1b2955f96e51de55f53fb"
  },
  "history": []
}
```

### database.py

```python
import sqlite3
from datetime import datetime
from typing import List, Dict, Optional
import os


class TaskDatabase:
    """Database handler for task-todo agent skill."""
    
    def __init__(self, db_path: str = "tasks.db"):
        """Initialize the database connection."""
        self.db_path = db_path
        self.connection = None
        self.cursor = None
        self._connect()
        self._create_table()
    
    def _connect(self):
        """Establish database connection."""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()
    
    def _create_table(self):
        """Create the tasks table if it doesn't exist."""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT NOT NULL CHECK(status IN ('pending', 'in_progress', 'completed', 'blocked')),
                priority TEXT NOT NULL CHECK(priority IN ('low', 'medium', 'high', 'urgent')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.connection.commit()
    
    def add_task(self, title: str, description: str = "", status: str = "pending", priority: str = "medium") -> int:
        """
        Add a new task to the database.
        
        Args:
            title: Task title
            description: Task description
            status: Task status (pending, in_progress, completed, blocked)
            priority: Task priority (low, medium, high, urgent)
        
        Returns:
            The ID of the newly created task
        """
        now = datetime.now().isoformat()
        self.cursor.execute("""
            INSERT INTO tasks (title, description, status, priority, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (title, description, status, priority, now, now))
        self.connection.commit()
        return self.cursor.lastrowid
    
    def get_task(self, task_id: int) -> Optional[Dict]:
        """
        Get a task by ID.
        
        Args:
            task_id: The task ID
        
        Returns:
            Task dictionary or None if not found
        """
        self.cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        row = self.cursor.fetchone()
        return dict(row) if row else None
    
    def get_all_tasks(self) -> List[Dict]:
        """
        Get all tasks from the database.
        
        Returns:
            List of task dictionaries
        """
        self.cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_tasks_by_status(self, status: str) -> List[Dict]:
        """
        Get tasks filtered by status.
        
        Args:
            status: Task status to filter by
        
        Returns:
            List of task dictionaries
        """
        self.cursor.execute("SELECT * FROM tasks WHERE status = ? ORDER BY created_at DESC", (status,))
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_tasks_by_priority(self, priority: str) -> List[Dict]:
        """
        Get tasks filtered by priority.
        
        Args:
            priority: Task priority to filter by
        
        Returns:
            List of task dictionaries
        """
        self.cursor.execute("SELECT * FROM tasks WHERE priority = ? ORDER BY created_at DESC", (priority,))
        return [dict(row) for row in self.cursor.fetchall()]
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                   description: Optional[str] = None, status: Optional[str] = None,
                   priority: Optional[str] = None) -> bool:
        """
        Update a task's fields.
        
        Args:
            task_id: The task ID to update
            title: New title (optional)
            description: New description (optional)
            status: New status (optional)
            priority: New priority (optional)
        
        Returns:
            True if task was updated, False if not found
        """
        # Build dynamic update query
        updates = []
        params = []
        
        if title is not None:
            updates.append("title = ?")
            params.append(title)
        if description is not None:
            updates.append("description = ?")
            params.append(description)
        if status is not None:
            updates.append("status = ?")
            params.append(status)
        if priority is not None:
            updates.append("priority = ?")
            params.append(priority)
        
        if not updates:
            return False
        
        updates.append("updated_at = ?")
        params.append(datetime.now().isoformat())
        params.append(task_id)
        
        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
        self.cursor.execute(query, params)
        self.connection.commit()
        return self.cursor.rowcount > 0
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the database.
        
        Args:
            task_id: The task ID to delete
        
        Returns:
            True if task was deleted, False if not found
        """
        self.cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0
    
    def close(self):
        """Close the database connection."""
        if self.connection:
            self.connection.close()
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
```

### requirements.txt

```text
# Task-Todo Agent Skill

A lightweight task management system with SQLite database integration.

## Requirements

- Python 3.6+
- No external dependencies (uses built-in sqlite3 module)
```

### task_skill.py

```python
#!/usr/bin/env python3
"""
Task-Todo Agent Skill
A command-line agent for managing tasks with SQLite database.
"""

import sys
from typing import Optional
from database import TaskDatabase


class TaskAgent:
    """Agent for managing tasks."""
    
    def __init__(self, db_path: str = "tasks.db"):
        """Initialize the task agent."""
        self.db = TaskDatabase(db_path)
    
    def add_task(self, title: str, description: str = "", status: str = "pending", 
                 priority: str = "medium") -> dict:
        """Add a new task."""
        task_id = self.db.add_task(title, description, status, priority)
        return {"success": True, "task_id": task_id, "message": f"Task created with ID: {task_id}"}
    
    def get_task(self, task_id: int) -> dict:
        """Get a specific task."""
        task = self.db.get_task(task_id)
        if task:
            return {"success": True, "task": task}
        return {"success": False, "message": f"Task {task_id} not found"}
    
    def list_tasks(self, status: Optional[str] = None, priority: Optional[str] = None) -> dict:
        """List all tasks or filter by status/priority."""
        if status:
            tasks = self.db.get_tasks_by_status(status)
        elif priority:
            tasks = self.db.get_tasks_by_priority(priority)
        else:
            tasks = self.db.get_all_tasks()
        
        return {"success": True, "tasks": tasks, "count": len(tasks)}
    
    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None, status: Optional[str] = None,
                   priority: Optional[str] = None) -> dict:
        """Update a task."""
        updated = self.db.update_task(task_id, title, description, status, priority)
        if updated:
            return {"success": True, "message": f"Task {task_id} updated"}
        return {"success": False, "message": f"Task {task_id} not found or no changes made"}
    
    def delete_task(self, task_id: int) -> dict:
        """Delete a task."""
        deleted = self.db.delete_task(task_id)
        if deleted:
            return {"success": True, "message": f"Task {task_id} deleted"}
        return {"success": False, "message": f"Task {task_id} not found"}
    
    def close(self):
        """Close the database connection."""
        self.db.close()


def print_task(task: dict):
    """Pretty print a single task."""
    print(f"\n{'='*60}")
    print(f"ID:          {task['id']}")
    print(f"Title:       {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Status:      {task['status']}")
    print(f"Priority:    {task['priority']}")
    print(f"Created:     {task['created_at']}")
    print(f"Updated:     {task['updated_at']}")
    print(f"{'='*60}\n")


def print_task_list(tasks: list):
    """Pretty print a list of tasks."""
    if not tasks:
        print("\nNo tasks found.\n")
        return
    
    print(f"\n{'ID':<6} {'Title':<30} {'Status':<15} {'Priority':<10}")
    print("-" * 70)
    for task in tasks:
        title = task['title'][:27] + "..." if len(task['title']) > 30 else task['title']
        print(f"{task['id']:<6} {title:<30} {task['status']:<15} {task['priority']:<10}")
    print()


def main():
    """Main CLI interface."""
    if len(sys.argv) < 2:
        print("""
Task-Todo Agent Skill

Usage:
  python task_skill.py add <title> [description] [--status STATUS] [--priority PRIORITY]
  python task_skill.py list [--status STATUS] [--priority PRIORITY]
  python task_skill.py get <task_id>
  python task_skill.py update <task_id> [--title TITLE] [--description DESC] [--status STATUS] [--priority PRIORITY]
  python task_skill.py delete <task_id>

Status Options:  pending, in_progress, completed, blocked
Priority Options: low, medium, high, urgent

Examples:
  python task_skill.py add "Write documentation" "Create README file" --priority high
  python task_skill.py list --status pending
  python task_skill.py update 1 --status in_progress
  python task_skill.py delete 5
        """)
        sys.exit(1)
    
    agent = TaskAgent()
    command = sys.argv[1].lower()
    
    try:
        if command == "add":
            if len(sys.argv) < 3:
                print("Error: Title is required")
                sys.exit(1)
            
            title = sys.argv[2]
            description = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else ""
            
            # Parse optional arguments
            status = "pending"
            priority = "medium"
            i = 3 if description else 3
            while i < len(sys.argv):
                if sys.argv[i] == "--status" and i + 1 < len(sys.argv):
                    status = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--priority" and i + 1 < len(sys.argv):
                    priority = sys.argv[i + 1]
                    i += 2
                else:
                    i += 1
            
            result = agent.add_task(title, description, status, priority)
            print(f"\n✓ {result['message']}\n")
        
        elif command == "list":
            status = None
            priority = None
            i = 2
            while i < len(sys.argv):
                if sys.argv[i] == "--status" and i + 1 < len(sys.argv):
                    status = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--priority" and i + 1 < len(sys.argv):
                    priority = sys.argv[i + 1]
                    i += 2
                else:
                    i += 1
            
            result = agent.list_tasks(status, priority)
            print(f"\nFound {result['count']} task(s):")
            print_task_list(result['tasks'])
        
        elif command == "get":
            if len(sys.argv) < 3:
                print("Error: Task ID is required")
                sys.exit(1)
            
            task_id = int(sys.argv[2])
            result = agent.get_task(task_id)
            
            if result['success']:
                print_task(result['task'])
            else:
                print(f"\n✗ {result['message']}\n")
        
        elif command == "update":
            if len(sys.argv) < 3:
                print("Error: Task ID is required")
                sys.exit(1)
            
            task_id = int(sys.argv[2])
            title = None
            description = None
            status = None
            priority = None
            
            i = 3
            while i < len(sys.argv):
                if sys.argv[i] == "--title" and i + 1 < len(sys.argv):
                    title = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--description" and i + 1 < len(sys.argv):
                    description = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--status" and i + 1 < len(sys.argv):
                    status = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--priority" and i + 1 < len(sys.argv):
                    priority = sys.argv[i + 1]
                    i += 2
                else:
                    i += 1
            
            result = agent.update_task(task_id, title, description, status, priority)
            if result['success']:
                print(f"\n✓ {result['message']}\n")
            else:
                print(f"\n✗ {result['message']}\n")
        
        elif command == "delete":
            if len(sys.argv) < 3:
                print("Error: Task ID is required")
                sys.exit(1)
            
            task_id = int(sys.argv[2])
            result = agent.delete_task(task_id)
            
            if result['success']:
                print(f"\n✓ {result['message']}\n")
            else:
                print(f"\n✗ {result['message']}\n")
        
        else:
            print(f"Error: Unknown command '{command}'")
            sys.exit(1)
    
    except Exception as e:
        print(f"\n✗ Error: {str(e)}\n")
        sys.exit(1)
    
    finally:
        agent.close()


if __name__ == "__main__":
    main()
```

