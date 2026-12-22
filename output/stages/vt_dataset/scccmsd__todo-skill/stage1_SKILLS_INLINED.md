---
name: todo-skill
description: A skill to break large tasks into smaller actionable steps, optimize execution for each step, and dynamically adapt based on progress.
---

# To-Do Skill

This skill enables the assistant to break down a large task into smaller tasks, create an optimized execution plan, and dynamically adjust actions based on progress and new information.

## Features
- **Task Breakdown**: Automatically decompose a complex request into smaller, actionable sub-tasks.
- **Execution Optimization**: Analyze and plan how to execute each step better before proceeding.
- **Adaptive Progress**: Dynamically adjust to-do lists based on feedback or results from completed tasks.
- **Visual To-Do List**: Provide a clear and interactive to-do list for tracking and managing progress.
- **Priority Management**: Prioritize tasks based on importance, deadlines, or complexity.

## Workflow
1. **Input -** User specifies a high-level task or goal.
2. **Breakdown -** Skill breaks the task down into sub-tasks using logical order.
3. **Optimization -** Each task is optimized for execution, identifying dependencies, tools, and strategies.
4. **Execution and Update -** Execute tasks one by one while adjusting the plan dynamically based on progress.
5. **Output -** Provide status updates and final results with a review of completed sub-tasks.

## Usage
- **Add Task:**
  Say "Plan and execute [TASK] step by step."
- **Check Progress:**
  Say "What is the status of [TASK]?"
- **Update Task:**
  Say "Update step [STEP NUMBER] of [TASK]."

## Example Interaction
User: "Plan and execute a marketing campaign."

Assistant:
- Step 1: Define the target audience.
- Step 2: Create marketing materials.
- Step 3: Schedule and launch the campaign.
- Step 4: Collect and analyze feedback.

Shall we start with Step 1?

User: "Yes, continue with Step 1."

Assistant: "For Step 1, let us first research the ideal demographic profile for our product. I'll document my findings."

...

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "scccmsd",
  "slug": "todo-skill",
  "displayName": "Todo Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770315563343,
    "commit": "https://github.com/openclaw/skills/commit/a9db039e739f070c8bc5cf202ac87e3b7236a1a0"
  },
  "history": []
}
```

### todo_manager.py

```python
import json

# A class for handling the to-do tasks dynamically
class ToDoManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, description, priority="Medium"):
        task = {
            "title": title,
            "description": description,
            "priority": priority,
            "status": "pending"
        }
        self.tasks.append(task)
        return f"Task '{title}' has been added to your to-do list."

    def list_tasks(self):
        if not self.tasks:
            return "Your to-do list is empty."

        response = "Here is your to-do list:\n"
        for idx, task in enumerate(self.tasks, 1):
            response += f"{idx}. {task['title']} - {task['status'].capitalize()} (Priority: {task['priority']})\n"
        return response

    def update_task(self, index, status, new_description=None):
        if index <= 0 or index > len(self.tasks):
            return "Invalid task number. Please try again."
        
        self.tasks[index - 1]["status"] = status
        if new_description:
            self.tasks[index - 1]["description"] = new_description

        return f"Task {index} has been updated to status '{status}'."

    def clear_tasks(self):
        self.tasks = []
        return "Your to-do list has been cleared."

# Example usage
if __name__ == "__main__":
    todo = ToDoManager()

    # Adding tasks
    print(todo.add_task("Research target audience", "Understand key demographics", priority="High"))
    print(todo.add_task("Create marketing materials", "Design banners, write copy, etc.", priority="Medium"))

    # List tasks
    print(todo.list_tasks())

    # Update tasks
    print(todo.update_task(1, "completed"))

    # Final task list
    print(todo.list_tasks())

    # Clear tasks
    print(todo.clear_tasks())
```

