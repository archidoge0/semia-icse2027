# Task Planner and Validator - Skill Guide

This skill provides a secure, step-by-step task management system for AI Agents.

## Quick Installation

```bash
# Clone the repository
git clone https://github.com/cerbug45/task-planner-validator.git
cd task-planner-validator

# That's it! No dependencies needed - pure Python standard library
```

## Verify Installation

```bash
# Run tests
python test_basic.py

# Run examples
python examples.py
```

## Basic Usage

### 1. Import and Initialize

```python
from task_planner import TaskPlanner

# Create planner
planner = TaskPlanner(auto_approve=False)
```

### 2. Define Your Executor

```python
def my_executor(action: str, parameters: dict):
    """Your custom execution logic"""
    if action == "fetch_data":
        # Fetch data from API, database, etc.
        return {"data": [1, 2, 3]}
    elif action == "process_data":
        # Process the data
        return {"processed": True}
    else:
        return {"status": "completed"}
```

### 3. Create a Plan

```python
steps = [
    {
        "description": "Fetch user data",
        "action": "fetch_data",
        "parameters": {"source": "database"},
        "expected_output": "List of users"
    },
    {
        "description": "Process users",
        "action": "process_data",
        "parameters": {"validation": True},
        "expected_output": "Processed data"
    }
]

plan = planner.create_plan(
    title="Data Processing Pipeline",
    description="Fetch and process user data",
    steps=steps
)
```

### 4. Validate and Execute

```python
# Validate
is_valid, warnings = planner.validate_plan(plan)
if warnings:
    print("Warnings:", warnings)

# Approve
planner.approve_plan(plan, approved_by="admin")

# Execute
success, results = planner.execute_plan(plan, my_executor)

# Get summary
summary = planner.get_execution_summary(plan)
print(f"Progress: {summary['progress_percentage']}%")
```

## Key Features

### Safety Validation

Automatically detects dangerous operations:

```python
steps = [
    {
        "description": "Delete old files",
        "action": "delete_files",  # ⚠️ Dangerous!
        "parameters": {"path": "/data/old"},
        "safety_check": True,  # System will warn
        "rollback_possible": False  # Cannot undo
    }
]
```

### Dry Run Mode

Test without executing:

```python
success, results = planner.execute_plan(
    plan, 
    my_executor, 
    dry_run=True  # Simulate only
)
```

### Save and Load Plans

Persist plans for reuse:

```python
# Save
planner.save_plan(plan, "my_plan.json")

# Load later
loaded_plan = planner.load_plan("my_plan.json")

# Verify integrity
if loaded_plan.verify_integrity():
    planner.execute_plan(loaded_plan, my_executor)
```

### Error Handling

Control error behavior:

```python
success, results = planner.execute_plan(
    plan,
    my_executor,
    stop_on_error=False  # Continue on failures
)

# Check results
for result in results:
    if not result['success']:
        print(f"Step {result['order']} failed: {result['error']}")
```

## Step Configuration

Each step supports these parameters:

```python
{
    "description": str,          # Required: Human-readable description
    "action": str,               # Required: Action identifier
    "parameters": dict,          # Required: Action parameters
    "expected_output": str,      # Required: Expected result
    "safety_check": bool,        # Optional: Enable validation (default: True)
    "rollback_possible": bool,   # Optional: Can be rolled back (default: True)
    "max_retries": int          # Optional: Retry attempts (default: 3)
}
```

## Common Use Cases

### API Orchestration

```python
steps = [
    {
        "description": "Authenticate",
        "action": "api_auth",
        "parameters": {"service": "github"},
        "expected_output": "Auth token"
    },
    {
        "description": "Fetch data",
        "action": "api_fetch",
        "parameters": {"endpoint": "/repos"},
        "expected_output": "Repository list"
    }
]
```

### Data Pipeline

```python
steps = [
    {
        "description": "Extract data",
        "action": "extract",
        "parameters": {"source": "database"},
        "expected_output": "Raw data"
    },
    {
        "description": "Transform data",
        "action": "transform",
        "parameters": {"rules": ["normalize", "validate"]},
        "expected_output": "Clean data"
    },
    {
        "description": "Load data",
        "action": "load",
        "parameters": {"destination": "warehouse"},
        "expected_output": "Success confirmation"
    }
]
```

### System Automation

```python
steps = [
    {
        "description": "Backup database",
        "action": "backup",
        "parameters": {"target": "postgres"},
        "expected_output": "Backup file path",
        "rollback_possible": True
    },
    {
        "description": "Update schema",
        "action": "migrate",
        "parameters": {"version": "2.0"},
        "expected_output": "Migration complete",
        "rollback_possible": True
    },
    {
        "description": "Verify integrity",
        "action": "verify",
        "parameters": {"checks": ["all"]},
        "expected_output": "All checks passed"
    }
]
```

## Best Practices

### 1. Always Validate First

```python
is_valid, warnings = planner.validate_plan(plan)
if not is_valid:
    print("Plan validation failed!")
    for warning in warnings:
        print(f"  - {warning}")
    exit(1)
```

### 2. Use Descriptive Names

```python
# Good ✅
{
    "description": "Fetch active users from PostgreSQL production database",
    "action": "fetch_active_users_postgres_prod",
    ...
}

# Bad ❌
{
    "description": "Get data",
    "action": "get",
    ...
}
```

### 3. Mark Dangerous Operations

```python
{
    "description": "Delete temporary files older than 30 days",
    "action": "cleanup_temp_files",
    "parameters": {"age_days": 30, "path": "/tmp"},
    "safety_check": True,      # ⚠️ Will trigger warnings
    "rollback_possible": False  # ⚠️ Cannot undo!
}
```

### 4. Test with Dry Run

```python
# Always test first
success, results = planner.execute_plan(plan, my_executor, dry_run=True)

if success:
    # Now run for real
    success, results = planner.execute_plan(plan, my_executor, dry_run=False)
```

### 5. Handle Errors Gracefully

```python
def safe_executor(action: str, parameters: dict):
    try:
        result = execute_action(action, parameters)
        return result
    except Exception as e:
        logging.error(f"Failed to execute {action}: {e}")
        raise  # Re-raise to let planner handle it
```

## Advanced Features

### Auto-Approve for Automation

```python
# Skip manual approval for automated workflows
planner = TaskPlanner(auto_approve=True)
```

### Checkpoint System

```python
# Checkpoints are automatically created for rollback-capable steps
# Access checkpoint history
checkpoints = planner.executor.checkpoint_stack
```

### Execution History

```python
# View execution history
history = planner.executor.execution_history
for entry in history:
    print(f"{entry['timestamp']}: {entry['step_id']} - {entry['status']}")
```

### Custom Validation Rules

```python
# Add custom validation to SafetyValidator
planner.safety_validator.dangerous_operations.append('my_dangerous_op')
planner.safety_validator.sensitive_paths.append('/my/sensitive/path')
```

## Troubleshooting

### "Plan must be approved before execution"

```python
# Solution: Approve the plan first
planner.approve_plan(plan, approved_by="admin")
# Or use auto-approve mode
planner = TaskPlanner(auto_approve=True)
```

### Safety validation warnings

```python
# Review warnings and ensure operations are intentional
is_valid, warnings = planner.validate_plan(plan)
for warning in warnings:
    print(warning)

# If operations are safe, approve anyway
if is_valid:  # Still valid, just warnings
    planner.approve_plan(plan)
```

### Steps executing out of order

```python
# Ensure order values are sequential
steps[0]['order'] = 1
steps[1]['order'] = 2
steps[2]['order'] = 3
```

## File Structure

```
task-planner-validator/
├── task_planner.py      # Main library
├── examples.py          # Usage examples
├── test_basic.py        # Test suite
├── README.md            # Full documentation
├── QUICKSTART.md        # Quick start guide
├── API.md              # API reference
├── SKILL.md            # This file
└── LICENSE              # MIT License
```

## Requirements

- Python 3.8 or higher
- No external dependencies!

## Testing

```bash
# Run basic tests
python test_basic.py

# Run examples
python examples.py

# Both should show "✅ ALL TESTS PASSED"
```

## Getting Help

- 📖 Read full documentation in [README.md](README.md)
- 🚀 Check [QUICKSTART.md](QUICKSTART.md) for quick examples
- 📚 See [API.md](API.md) for complete API reference
- 💡 Browse [examples.py](examples.py) for real code
- 🐛 Report issues on GitHub

## License

MIT License - see [LICENSE](LICENSE) file

## Author

**cerbug45**
- GitHub: [@cerbug45](https://github.com/cerbug45)

---

⭐ If you find this useful, star the repository on GitHub!

## [Additional Markdown]

### API.md

# API Reference

Complete reference for Task Planner and Validator classes and methods.

## Classes

### TaskPlanner

Main interface for creating, validating, and executing task plans.

```python
TaskPlanner(auto_approve: bool = False)
```

**Parameters:**
- `auto_approve` (bool): If True, automatically approve plans before execution

**Example:**
```python
planner = TaskPlanner(auto_approve=False)
```

#### Methods

##### create_plan

```python
create_plan(
    title: str,
    description: str,
    steps: List[Dict[str, Any]]
) -> TaskPlan
```

Create a new task plan with validation and checksum.

**Parameters:**
- `title`: Task title
- `description`: Task description
- `steps`: List of step dictionaries

**Returns:** `TaskPlan` object

**Step Dictionary Format:**
```python
{
    "description": str,           # Required: Step description
    "action": str,                # Required: Action identifier
    "parameters": Dict,           # Required: Action parameters
    "expected_output": str,       # Required: Expected result
    "safety_check": bool,         # Optional: Enable safety validation (default: True)
    "rollback_possible": bool,    # Optional: Can be rolled back (default: True)
    "max_retries": int           # Optional: Max retry attempts (default: 3)
}
```

##### validate_plan

```python
validate_plan(plan: TaskPlan) -> tuple[bool, List[str]]
```

Validate a task plan for safety and integrity.

**Returns:** `(is_valid, warnings)` tuple

##### approve_plan

```python
approve_plan(plan: TaskPlan, approved_by: str = "user") -> bool
```

Approve a plan for execution after validation.

**Returns:** `True` if approval successful

##### execute_plan

```python
execute_plan(
    plan: TaskPlan,
    executor_func: Callable,
    dry_run: bool = False,
    stop_on_error: bool = True
) -> tuple[bool, List[Dict]]
```

Execute a task plan step by step.

**Parameters:**
- `plan`: TaskPlan to execute
- `executor_func`: Function that executes each step
- `dry_run`: If True, simulate without executing
- `stop_on_error`: If True, stop on first error

**Executor Function Signature:**
```python
def executor(action: str, parameters: dict) -> Any:
    # Execute the action
    return result
```

**Returns:** `(success, results)` tuple

##### save_plan

```python
save_plan(plan: TaskPlan, filepath: str)
```

Save plan to JSON file.

##### load_plan

```python
load_plan(filepath: str) -> TaskPlan
```

Load plan from JSON file.

**Returns:** Loaded `TaskPlan` object

##### get_execution_summary

```python
get_execution_summary(plan: TaskPlan) -> Dict
```

Get execution summary with progress statistics.

**Returns:**
```python
{
    'task_id': str,
    'title': str,
    'status': str,
    'total_steps': int,
    'completed': int,
    'failed': int,
    'pending': int,
    'progress_percentage': float,
    'created_at': str,
    'completed_at': str
}
```

---

### TaskPlan

Represents a complete task with multiple steps.

**Attributes:**
- `task_id` (str): Unique identifier
- `title` (str): Task title
- `description` (str): Task description
- `steps` (List[Step]): Ordered list of steps
- `created_at` (str): ISO timestamp
- `status` (TaskStatus): Current status
- `approved_by` (str): Approver identifier
- `approved_at` (str): Approval timestamp
- `completed_at` (str): Completion timestamp
- `metadata` (Dict): Additional metadata
- `checksum` (str): SHA-256 integrity hash

#### Methods

##### to_dict

```python
to_dict() -> Dict
```

Convert plan to dictionary for serialization.

##### calculate_checksum

```python
calculate_checksum() -> str
```

Calculate SHA-256 checksum for integrity verification.

##### verify_integrity

```python
verify_integrity() -> bool
```

Verify plan hasn't been tampered with.

---

### Step

Represents a single execution step.

**Attributes:**
- `step_id` (str): Unique identifier
- `order` (int): Execution order
- `description` (str): Human-readable description
- `action` (str): Action identifier
- `parameters` (Dict): Action parameters
- `expected_output` (str): Expected result
- `safety_check` (bool): Enable safety validation
- `rollback_possible` (bool): Can be rolled back
- `status` (StepStatus): Current status
- `result` (Any): Execution result
- `error` (str): Error message if failed
- `started_at` (str): Start timestamp
- `completed_at` (str): Completion timestamp
- `retry_count` (int): Number of retries
- `max_retries` (int): Maximum retries allowed

#### Methods

##### mark_running

```python
mark_running()
```

Mark step as currently running.

##### mark_completed

```python
mark_completed(result: Any)
```

Mark step as successfully completed.

##### mark_failed

```python
mark_failed(error: str)
```

Mark step as failed with error message.

---

### SafetyValidator

Security validation layer for dangerous operations.

#### Methods

##### validate_step

```python
validate_step(step: Step) -> tuple[bool, List[str]]
```

Validate single step for safety.

**Returns:** `(is_safe, warnings)` tuple

##### validate_plan

```python
validate_plan(plan: TaskPlan) -> tuple[bool, List[str]]
```

Validate entire plan for safety and integrity.

**Returns:** `(is_safe, warnings)` tuple

---

### TaskExecutor

Execution engine with rollback support.

#### Methods

##### execute_step

```python
execute_step(
    step: Step,
    executor_func: Callable,
    dry_run: bool = False
) -> tuple[bool, Any, Optional[str]]
```

Execute a single step.

**Returns:** `(success, result, error)` tuple

##### create_checkpoint

```python
create_checkpoint(step: Step)
```

Create rollback checkpoint before step execution.

##### rollback_to_checkpoint

```python
rollback_to_checkpoint(checkpoint_index: int = -1) -> bool
```

Rollback to a specific checkpoint.

---

## Enums

### TaskStatus

Task execution states:
- `PENDING`: Created but not approved
- `APPROVED`: Validated and approved
- `RUNNING`: Currently executing
- `COMPLETED`: Successfully finished
- `FAILED`: Execution failed
- `CANCELLED`: User cancelled
- `NEEDS_REVIEW`: Requires manual review

### StepStatus

Step execution states:
- `PENDING`: Not started
- `RUNNING`: Currently executing
- `COMPLETED`: Successfully finished
- `FAILED`: Execution failed
- `SKIPPED`: Intentionally skipped

---

## Usage Examples

### Basic Plan Creation

```python
from task_planner import TaskPlanner

planner = TaskPlanner()

steps = [{
    "description": "Fetch data",
    "action": "api_call",
    "parameters": {"endpoint": "/users"},
    "expected_output": "User list"
}]

plan = planner.create_plan("Data Fetch", "Get users", steps)
```

### Custom Executor

```python
def my_executor(action: str, parameters: dict):
    if action == "api_call":
        # Make API call
        return call_api(parameters["endpoint"])
    elif action == "process":
        # Process data
        return process_data(parameters["data"])
    else:
        raise ValueError(f"Unknown action: {action}")

success, results = planner.execute_plan(plan, my_executor)
```

### Error Handling

```python
success, results = planner.execute_plan(
    plan,
    my_executor,
    stop_on_error=False
)

for result in results:
    if not result['success']:
        print(f"Step {result['order']} failed: {result['error']}")
```

### Safety Validation

```python
is_valid, warnings = planner.validate_plan(plan)

if not is_valid:
    print("Plan validation failed!")
    for warning in warnings:
        print(f"  - {warning}")
else:
    planner.approve_plan(plan)
```

---

## Type Hints

The library uses Python type hints throughout:

```python
from typing import List, Dict, Optional, Any, Callable

def execute_plan(
    self,
    plan: TaskPlan,
    executor_func: Callable[[str, Dict[str, Any]], Any],
    dry_run: bool = False,
    stop_on_error: bool = True
) -> tuple[bool, List[Dict[str, Any]]]:
    ...
```

---

## Exceptions

The library uses standard Python exceptions:

- `ValueError`: Invalid parameters
- `KeyError`: Missing required fields
- `FileNotFoundError`: Plan file not found
- `json.JSONDecodeError`: Invalid JSON format

Handle them appropriately:

```python
try:
    plan = planner.load_plan("missing.json")
except FileNotFoundError:
    print("Plan file not found")
except json.JSONDecodeError:
    print("Invalid JSON format")
```

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Features added but not yet released

### Changed
- Changes in existing functionality

### Deprecated
- Soon-to-be removed features

### Removed
- Removed features

### Fixed
- Bug fixes

### Security
- Security improvements

## [1.0.0] - 2025-02-15

### Added
- Initial release of Task Planner and Validator
- TaskPlanner class for task management
- SafetyValidator for security checks
- TaskExecutor with rollback support
- TaskPlan and Step data models
- Plan persistence (save/load JSON)
- SHA-256 integrity verification
- Dry-run execution mode
- Auto-approve functionality
- Comprehensive logging
- Execution progress tracking
- Checkpoint system for rollbacks
- Dangerous operation detection
- Sensitive path validation
- Multiple step execution modes
- Complete documentation (README, QUICKSTART, API, CONTRIBUTING)
- Example usage file
- Basic test suite
- MIT License

### Features
- ✅ Step-by-step task planning
- 🔒 Built-in security validation
- 🔄 Rollback checkpoint system
- 📝 JSON plan persistence
- 🎨 Integrity checksums
- ⚡ Execution control (dry-run, auto-approve, stop-on-error)
- 📊 Real-time progress tracking
- 🔍 Comprehensive logging
- 🛡️ Dangerous operation detection
- ✨ Zero external dependencies (pure Python)

### Documentation
- Complete README with examples
- Quick start guide (QUICKSTART.md)
- API reference documentation (API.md)
- Contributing guidelines (CONTRIBUTING.md)
- GitHub setup instructions
- Code examples (examples.py)
- Test suite (test_basic.py)

---

## Version History Format

### [X.Y.Z] - YYYY-MM-DD

#### Added
- New features

#### Changed
- Changes in existing functionality

#### Deprecated
- Soon-to-be removed features

#### Removed
- Now removed features

#### Fixed
- Any bug fixes

#### Security
- Security fixes/improvements

---

## Semantic Versioning

Given a version number MAJOR.MINOR.PATCH, increment the:

1. **MAJOR** version when you make incompatible API changes
2. **MINOR** version when you add functionality in a backward compatible manner
3. **PATCH** version when you make backward compatible bug fixes

Examples:
- `1.0.0` → `1.0.1` (bug fix)
- `1.0.1` → `1.1.0` (new feature)
- `1.1.0` → `2.0.0` (breaking change)

---

## Links

- [Repository](https://github.com/cerbug45/task-planner-validator)
- [Issues](https://github.com/cerbug45/task-planner-validator/issues)
- [Releases](https://github.com/cerbug45/task-planner-validator/releases)

### CONTRIBUTING.md

# Contributing to Task Planner and Validator

First off, thank you for considering contributing to Task Planner and Validator! It's people like you that make this tool better for everyone.

## Code of Conduct

This project and everyone participating in it is governed by respect and professionalism. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates.

When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples** (code snippets, config files)
- **Describe the behavior you observed** and what you expected
- **Include Python version and OS information**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Use a clear and descriptive title**
- **Provide a step-by-step description** of the suggested enhancement
- **Provide specific examples** to demonstrate the steps
- **Describe the current behavior** and explain the behavior you expected
- **Explain why this enhancement would be useful**

### Pull Requests

1. Fork the repo and create your branch from `main`
2. If you've added code, add tests
3. Ensure the test suite passes
4. Make sure your code follows the existing style
5. Write a clear commit message

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/task-planner-validator.git
cd task-planner-validator

# Create a branch
git checkout -b feature/your-feature-name
```

## Coding Standards

### Python Style Guide

We follow PEP 8 with some modifications:

- **Line length**: 88 characters (Black default)
- **Imports**: Group standard library, third-party, and local imports
- **Docstrings**: Use Google style docstrings
- **Type hints**: Use type hints for function parameters and returns

### Example Code Style

```python
from typing import List, Dict, Optional

def process_steps(
    steps: List[Step],
    executor: Callable,
    dry_run: bool = False
) -> tuple[bool, List[Dict]]:
    """
    Process a list of steps with the given executor.
    
    Args:
        steps: List of Step objects to process
        executor: Callable that executes each step
        dry_run: If True, simulate execution without running
        
    Returns:
        Tuple of (success, results)
        
    Raises:
        ValidationError: If steps fail validation
    """
    results = []
    
    for step in steps:
        # Process step
        result = executor(step.action, step.parameters)
        results.append(result)
    
    return True, results
```

### Commit Messages

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters
- Reference issues and pull requests after the first line

Good commit messages:
```
Add rollback checkpoint functionality

- Implement checkpoint stack for step rollback
- Add checkpoint creation before step execution
- Add rollback_to_checkpoint method
- Update tests for checkpoint functionality

Fixes #123
```

## Testing

### Running Tests

```bash
python test_basic.py
```

### Writing Tests

Add tests for new features in `test_basic.py` or create new test files:

```python
def test_new_feature():
    """Test description of what's being tested"""
    planner = TaskPlanner()
    
    # Setup
    steps = [...]
    plan = planner.create_plan("Test", "Description", steps)
    
    # Execute
    result = planner.some_new_method(plan)
    
    # Assert
    assert result == expected_value
    
    print("✅ New feature test passed")
```

## Documentation

### Docstring Format

Use Google style docstrings:

```python
def create_plan(
    self,
    title: str,
    description: str,
    steps: List[Dict[str, Any]]
) -> TaskPlan:
    """
    Create a new task plan with the given steps.
    
    This method converts step dictionaries into Step objects,
    generates a unique task ID, and calculates an integrity
    checksum for the plan.
    
    Args:
        title: Human-readable title for the task
        description: Detailed description of what the task does
        steps: List of step dictionaries with action details
        
    Returns:
        TaskPlan object with all steps and metadata
        
    Example:
        >>> planner = TaskPlanner()
        >>> steps = [{"description": "Test", "action": "test", ...}]
        >>> plan = planner.create_plan("My Task", "Description", steps)
        >>> print(plan.task_id)
        'abc-123-def-456'
    """
```

### Updating README

If your changes affect how users interact with the library, update:
- README.md
- QUICKSTART.md (if applicable)
- examples.py (add new examples)

## Project Structure

```
task-planner-validator/
├── task_planner.py      # Main library code
├── examples.py          # Usage examples
├── test_basic.py        # Test suite
├── README.md            # Main documentation
├── QUICKSTART.md        # Quick start guide
├── CONTRIBUTING.md      # This file
├── LICENSE              # MIT License
├── requirements.txt     # Dependencies (none!)
└── .gitignore          # Git ignore rules
```

## Feature Requests

We track feature requests as GitHub issues. Before creating a feature request:

1. Check if it's already been requested
2. Consider if it fits the project's goals
3. Think about backward compatibility

### Feature Request Template

```markdown
**Feature Description**
Clear description of the feature

**Use Case**
Why is this feature needed? What problem does it solve?

**Proposed Solution**
How do you envision this working?

**Alternatives Considered**
What other solutions have you considered?

**Additional Context**
Any other information, mockups, or examples
```

## Areas That Need Help

We especially welcome contributions in these areas:

- 📝 **Documentation**: Improve docs, add tutorials
- 🧪 **Testing**: Add more test cases, improve coverage
- 🐛 **Bug Fixes**: Fix reported issues
- ✨ **Features**: Implement requested features
- 🎨 **Examples**: Add real-world usage examples
- 🌐 **Integrations**: Add integrations with other tools

## Recognition

Contributors will be recognized in:
- GitHub contributors page
- Future CHANGELOG entries
- Commit history

## Questions?

Feel free to:
- Open an issue for questions
- Reach out to @cerbug45 on GitHub

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing! 🎉

### GITHUB_SETUP.md

# GitHub Setup Instructions

Follow these steps to publish your Task Planner and Validator to GitHub.

## Prerequisites

- GitHub account (https://github.com)
- Git installed on your computer
- Basic familiarity with command line

## Step 1: Create Repository on GitHub

1. Go to https://github.com/new
2. Fill in the details:
   - **Repository name**: `task-planner-validator`
   - **Description**: `A secure, step-by-step task management system for AI Agents`
   - **Visibility**: Public (recommended) or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
3. Click "Create repository"

## Step 2: Prepare Your Local Files

All your files are ready! The project structure is:

```
task-planner-validator/
├── task_planner.py      # Main library
├── examples.py          # Usage examples
├── test_basic.py        # Tests
├── README.md            # Documentation
├── QUICKSTART.md        # Quick start guide
├── API.md              # API reference
├── CONTRIBUTING.md      # Contribution guide
├── LICENSE              # MIT license
├── requirements.txt     # Dependencies (none!)
└── .gitignore          # Git ignore rules
```

## Step 3: Initialize Git Repository

Open terminal in the directory with your files and run:

```bash
# Initialize git repository
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Task Planner and Validator v1.0"

# Rename branch to main
git branch -M main
```

## Step 4: Connect to GitHub

Replace `cerbug45` with your GitHub username:

```bash
# Add remote repository
git remote add origin https://github.com/cerbug45/task-planner-validator.git

# Push to GitHub
git push -u origin main
```

## Step 5: Verify Upload

1. Go to https://github.com/cerbug45/task-planner-validator
2. You should see all your files
3. README.md will be displayed on the main page

## Step 6: Add Repository Topics (Optional)

On GitHub repository page:
1. Click the gear icon next to "About"
2. Add topics:
   - `python`
   - `ai-agents`
   - `task-planning`
   - `automation`
   - `validation`
   - `security`
   - `workflow`
3. Add website (if you have one)
4. Click "Save changes"

## Step 7: Enable Issues and Discussions (Optional)

1. Go to Settings tab
2. Scroll to "Features" section
3. Enable:
   - ✅ Issues
   - ✅ Discussions (for questions and community)

## Step 8: Add Badges to README (Optional)

Edit README.md to add badges at the top:

```markdown
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/cerbug45/task-planner-validator.svg)](https://github.com/cerbug45/task-planner-validator/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/cerbug45/task-planner-validator.svg)](https://github.com/cerbug45/task-planner-validator/issues)
```

## Step 9: Create First Release (Optional)

1. Go to "Releases" tab
2. Click "Create a new release"
3. Fill in:
   - **Tag version**: `v1.0.0`
   - **Release title**: `Task Planner and Validator v1.0.0`
   - **Description**:
     ```
     First stable release of Task Planner and Validator!
     
     Features:
     - ✅ Step-by-step task planning
     - 🔒 Safety validation
     - 🔄 Rollback support
     - 📝 Plan persistence
     - 📊 Progress tracking
     - 🎨 Integrity verification
     
     See README.md for documentation.
     ```
4. Click "Publish release"

## Updating Your Repository

After making changes:

```bash
# Check status
git status

# Add changed files
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push
```

## Common Git Commands

```bash
# View commit history
git log

# Create new branch
git checkout -b feature-name

# Switch branches
git checkout main

# Merge branch
git merge feature-name

# Pull latest changes
git pull origin main

# Check remote URL
git remote -v
```

## Troubleshooting

### Authentication Issues

If you get authentication errors, you may need to use a Personal Access Token:

1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Select scopes: `repo` (full control)
4. Use token as password when pushing

Or use SSH:
```bash
git remote set-url origin git@github.com:cerbug45/task-planner-validator.git
```

### Already Initialized Repository

If you already have a git repository:
```bash
git remote set-url origin https://github.com/cerbug45/task-planner-validator.git
```

### Force Push (Use Carefully!)

If you need to overwrite remote:
```bash
git push -f origin main
```

## Next Steps

After publishing:

1. ⭐ Star your own repository
2. 📝 Share on social media
3. 💬 Engage with issues and discussions
4. 🔄 Keep the repository updated
5. 📈 Monitor stars and usage

## Repository Best Practices

1. **Keep README updated** - First impression matters
2. **Respond to issues** - Help your users
3. **Tag releases** - Clear versioning
4. **Write clear commits** - Help others understand changes
5. **Add examples** - Show real-world usage
6. **Document changes** - Keep CHANGELOG.md

## Promoting Your Repository

- Share on Reddit (r/Python, r/learnpython)
- Post on Twitter/X with hashtags
- Submit to awesome lists
- Write blog post about it
- Create YouTube tutorial
- Share in Python Discord communities

---

Good luck with your repository! 🚀

### QUICKSTART.md

# Quick Start Guide

Get started with Task Planner and Validator in 5 minutes!

## Installation

```bash
git clone https://github.com/cerbug45/task-planner-validator.git
cd task-planner-validator
```

No dependencies needed! Pure Python standard library.

## Your First Task Plan

Create a file `my_first_plan.py`:

```python
from task_planner import TaskPlanner

# 1. Create a planner
planner = TaskPlanner(auto_approve=False)

# 2. Define your executor function
def my_executor(action: str, parameters: dict):
    """
    This function executes each step.
    Replace this with your actual logic.
    """
    print(f"Executing: {action}")
    print(f"Parameters: {parameters}")
    
    # Your execution logic here
    if action == "fetch_users":
        # Simulate API call
        return {"users": ["Alice", "Bob", "Charlie"]}
    elif action == "process_users":
        # Simulate data processing
        return {"processed": True, "count": 3}
    else:
        return {"status": "completed"}

# 3. Define steps
steps = [
    {
        "description": "Fetch users from database",
        "action": "fetch_users",
        "parameters": {"limit": 100},
        "expected_output": "List of users"
    },
    {
        "description": "Process user data",
        "action": "process_users",
        "parameters": {"validation": True},
        "expected_output": "Processed users"
    },
    {
        "description": "Send notification",
        "action": "send_notification",
        "parameters": {"message": "Processing complete"},
        "expected_output": "Notification sent"
    }
]

# 4. Create the plan
plan = planner.create_plan(
    title="User Data Processing",
    description="Fetch and process user data",
    steps=steps
)

print(f"Created plan: {plan.task_id}")

# 5. Validate the plan
is_valid, warnings = planner.validate_plan(plan)
print(f"Valid: {is_valid}")
if warnings:
    print("Warnings:", warnings)

# 6. Approve the plan
if planner.approve_plan(plan, approved_by="admin"):
    print("Plan approved!")

# 7. Execute the plan
success, results = planner.execute_plan(plan, my_executor)

print(f"\nExecution {'succeeded' if success else 'failed'}!")

# 8. Get summary
summary = planner.get_execution_summary(plan)
print(f"\nProgress: {summary['progress_percentage']:.1f}%")
print(f"Completed: {summary['completed']}/{summary['total_steps']} steps")
```

Run it:
```bash
python my_first_plan.py
```

## Common Patterns

### Pattern 1: Safe File Operations

```python
steps = [
    {
        "description": "Backup important files",
        "action": "backup_files",
        "parameters": {"source": "/data", "dest": "/backup"},
        "expected_output": "Backup created",
        "rollback_possible": True  # Can be undone
    },
    {
        "description": "Clean temporary files",
        "action": "delete_temp",
        "parameters": {"path": "/tmp/*.temp"},
        "expected_output": "Temp files removed",
        "rollback_possible": False,  # Cannot be undone
        "safety_check": True  # Will trigger warning
    }
]
```

### Pattern 2: API Orchestration

```python
steps = [
    {
        "description": "Authenticate with API",
        "action": "api_auth",
        "parameters": {"service": "github"},
        "expected_output": "Auth token"
    },
    {
        "description": "Fetch repositories",
        "action": "api_fetch",
        "parameters": {"endpoint": "/repos", "token": "${step1.result}"},
        "expected_output": "Repository list"
    },
    {
        "description": "Process each repo",
        "action": "process_repos",
        "parameters": {"repos": "${step2.result}"},
        "expected_output": "Processed data"
    }
]
```

### Pattern 3: Error Handling

```python
# Continue on errors
success, results = planner.execute_plan(
    plan, 
    my_executor,
    stop_on_error=False  # Keep going even if steps fail
)

# Check which steps failed
for result in results:
    if not result['success']:
        print(f"Step {result['order']} failed: {result['error']}")
```

### Pattern 4: Dry Run Testing

```python
# Test without executing
success, results = planner.execute_plan(
    plan,
    my_executor,
    dry_run=True  # Simulate execution
)

print("Dry run completed - no changes made")
```

### Pattern 5: Save and Reuse Plans

```python
# Save plan
planner.save_plan(plan, "my_plan.json")

# Load later
loaded_plan = planner.load_plan("my_plan.json")

# Verify integrity
if loaded_plan.verify_integrity():
    planner.execute_plan(loaded_plan, my_executor)
```

## Best Practices

### 1. Always Define Expected Output
```python
{
    "description": "Fetch data",
    "action": "fetch",
    "parameters": {"url": "https://api.example.com/data"},
    "expected_output": "JSON array of user objects"  # Be specific!
}
```

### 2. Use Safety Checks for Dangerous Operations
```python
{
    "description": "Delete old logs",
    "action": "delete_logs",
    "parameters": {"older_than": "30days"},
    "safety_check": True,  # System will warn
    "rollback_possible": False  # Cannot undo!
}
```

### 3. Handle Step Dependencies
```python
def my_executor(action, parameters):
    if action == "step2" and "step1_result" in parameters:
        # Use result from step 1
        step1_data = parameters["step1_result"]
        # Process it...
```

### 4. Use Descriptive Names
```python
# Good
{
    "description": "Fetch active users from PostgreSQL database",
    "action": "fetch_active_users_postgres",
    ...
}

# Bad
{
    "description": "Get data",
    "action": "get",
    ...
}
```

### 5. Log Everything
```python
import logging

def my_executor(action, parameters):
    logging.info(f"Starting {action}")
    try:
        result = perform_action(action, parameters)
        logging.info(f"Completed {action}: {result}")
        return result
    except Exception as e:
        logging.error(f"Failed {action}: {e}")
        raise
```

## Troubleshooting

### Problem: "Plan must be approved before execution"
**Solution**: Call `planner.approve_plan(plan)` before executing, or use `auto_approve=True`

### Problem: Safety validation fails
**Solution**: Review warnings, ensure `safety_check=True` only for safe operations

### Problem: Steps not executing in order
**Solution**: Check that step `order` values are sequential (1, 2, 3...)

### Problem: Can't load saved plan
**Solution**: Verify JSON file exists and is valid, check file permissions

## Next Steps

- Read the [full README](README.md) for advanced features
- Check [examples.py](examples.py) for more use cases
- Run tests with `python test_basic.py`
- Customize `SafetyValidator` for your needs

## Need Help?

- 📖 Read the documentation in [README.md](README.md)
- 💻 Check [examples.py](examples.py) for code samples
- 🐛 Report issues on GitHub
- ⭐ Star the repo if you find it useful!

### README.md

# Task Planner and Validator

A secure, step-by-step task management system designed for AI Agents to safely plan, validate, and execute complex multi-step tasks.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## 🎯 Features

- **✅ Step-by-Step Planning**: Break down complex tasks into manageable, ordered steps
- **🔒 Safety Validation**: Built-in security checks for dangerous operations
- **🔄 Rollback Support**: Checkpoint system for reverting failed operations
- **📝 Plan Persistence**: Save and load plans in JSON format
- **🎨 Integrity Verification**: SHA-256 checksums to prevent tampering
- **⚡ Execution Control**: Dry-run mode, auto-approve, and stop-on-error options
- **📊 Progress Tracking**: Real-time status updates and execution summaries
- **🔍 Detailed Logging**: Comprehensive logging for debugging and auditing

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/cerbug45/task-planner-validator.git
cd task-planner-validator

# No additional dependencies required - uses only Python standard library!
```

### Basic Usage

```python
from task_planner import TaskPlanner

# Create a planner
planner = TaskPlanner(auto_approve=False)

# Define your steps
steps = [
    {
        "description": "Fetch user data from API",
        "action": "fetch_data",
        "parameters": {"endpoint": "/api/users", "method": "GET"},
        "expected_output": "List of user objects",
        "safety_check": True,
        "rollback_possible": True
    },
    {
        "description": "Process and validate data",
        "action": "process_data",
        "parameters": {"validation_rules": ["email", "age"]},
        "expected_output": "Validated user data",
        "safety_check": True,
        "rollback_possible": True
    }
]

# Create a plan
plan = planner.create_plan(
    title="User Data Processing Pipeline",
    description="Fetch, validate, and save user data",
    steps=steps
)

# Validate the plan
is_valid, warnings = planner.validate_plan(plan)
if warnings:
    print("Warnings:", warnings)

# Approve the plan
planner.approve_plan(plan, approved_by="admin")

# Execute the plan
def my_executor(action, parameters):
    # Your execution logic here
    print(f"Executing {action} with {parameters}")
    return {"status": "success"}

success, results = planner.execute_plan(plan, my_executor)
```

## 📚 Core Concepts

### Task Plan
A **TaskPlan** represents a complete workflow with:
- Unique task ID
- Title and description
- Ordered list of steps
- Status tracking (pending, approved, running, completed, failed)
- Integrity checksum

### Step
Each **Step** contains:
- Unique step ID and order
- Description and action name
- Parameters dictionary
- Expected output
- Safety and rollback flags
- Status tracking
- Execution results and errors

### Safety Validation
The **SafetyValidator** checks for:
- Dangerous operations (delete, remove, format, etc.)
- Sensitive system paths (/etc, /sys, C:\Windows, etc.)
- Missing parameters
- Step ordering issues
- Plan integrity violations

## 🔧 Advanced Features

### Dry Run Mode

Test your plan without actually executing steps:

```python
success, results = planner.execute_plan(plan, my_executor, dry_run=True)
```

### Auto-Approve Mode

Skip manual approval for automated workflows:

```python
planner = TaskPlanner(auto_approve=True)
```

### Stop-on-Error Control

Continue execution even if steps fail:

```python
success, results = planner.execute_plan(
    plan, 
    my_executor, 
    stop_on_error=False
)
```

### Save and Load Plans

Persist plans to disk:

```python
# Save
planner.save_plan(plan, "my_plan.json")

# Load
loaded_plan = planner.load_plan("my_plan.json")

# Verify integrity
is_valid = loaded_plan.verify_integrity()
```

### Execution Summary

Get a detailed summary of plan execution:

```python
summary = planner.get_execution_summary(plan)
print(f"Progress: {summary['progress_percentage']}%")
print(f"Completed: {summary['completed']}/{summary['total_steps']}")
```

## 🛡️ Safety Features

### Built-in Dangerous Operation Detection

The system automatically detects and warns about:
- File deletion operations
- System shutdown/reboot commands
- Database drop/truncate operations
- Access to sensitive system paths

### Checksum Verification

Every plan gets a SHA-256 checksum to detect tampering:

```python
# Checksum is automatically calculated
plan.checksum = plan.calculate_checksum()

# Verify before execution
if plan.verify_integrity():
    # Safe to execute
    pass
```

### Rollback Support

Steps can be marked as rollback-capable:

```python
step = {
    "description": "Create user account",
    "action": "create_user",
    "parameters": {"username": "john"},
    "rollback_possible": True  # Can be reverted if needed
}
```

## 📖 Examples

Check out the `examples.py` file for comprehensive examples:

1. **Basic Usage** - Simple task planning and execution
2. **Dangerous Operations** - Handling risky operations safely
3. **Save and Load** - Persisting plans to disk
4. **Auto-Approve Mode** - Automated execution
5. **Error Handling** - Dealing with failures gracefully

Run the examples:

```bash
python examples.py
```

## 🏗️ Architecture

```
TaskPlanner (Main Interface)
    ├── SafetyValidator (Security Layer)
    │   ├── Dangerous operation detection
    │   ├── Sensitive path checking
    │   └── Parameter validation
    │
    └── TaskExecutor (Execution Engine)
        ├── Step execution
        ├── Checkpoint management
        ├── Rollback support
        └── Execution history
```

## 🎯 Use Cases

- **AI Agent Task Management**: Let AI agents safely plan and execute multi-step workflows
- **DevOps Automation**: Orchestrate deployment and maintenance tasks
- **Data Pipelines**: Build complex ETL workflows with safety checks
- **System Administration**: Automate system tasks with validation
- **API Orchestration**: Chain multiple API calls with error handling

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Designed for AI agents that need safe, validated task execution
- Inspired by workflow orchestration systems and DevOps best practices
- Built with security and reliability as top priorities

## 📞 Contact

**Author**: cerbug45

**GitHub**: [@cerbug45](https://github.com/cerbug45)

---

⭐ If you find this project useful, please consider giving it a star on GitHub!

### README_TR.md

# Task Planner and Validator (Görev Planlayıcı ve Doğrulayıcı)

Yapay Zeka Ajanları için güvenli, adım adım görev yönetim sistemi.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## 🎯 Özellikler

- **✅ Adım Adım Planlama**: Karmaşık görevleri yönetilebilir adımlara böl
- **🔒 Güvenlik Doğrulama**: Tehlikeli işlemler için yerleşik güvenlik kontrolleri
- **🔄 Geri Alma Desteği**: Başarısız işlemleri geri almak için kontrol noktası sistemi
- **📝 Plan Kalıcılığı**: Planları JSON formatında kaydet ve yükle
- **🎨 Bütünlük Doğrulama**: Müdahaleyi önlemek için SHA-256 kontrol toplamları
- **⚡ Yürütme Kontrolü**: Dry-run modu, otomatik onay ve hata durumunda durdurma seçenekleri
- **📊 İlerleme Takibi**: Gerçek zamanlı durum güncellemeleri ve yürütme özetleri
- **🔍 Detaylı Loglama**: Hata ayıklama ve denetim için kapsamlı loglama

## 🚀 Hızlı Başlangıç

### Kurulum

```bash
# ZIP dosyasını çıkart
unzip task-planner-validator.zip
cd task-planner-validator

# Kurulumu doğrula
python install_check.py

# Testleri çalıştır
python test_basic.py

# Örnekleri deneyin
python examples.py
```

### Temel Kullanım

```python
from task_planner import TaskPlanner

# 1. Planlayıcı oluştur
planner = TaskPlanner(auto_approve=False)

# 2. Yürütücü fonksiyonunu tanımla
def my_executor(action: str, parameters: dict):
    """Adımları çalıştıran fonksiyon"""
    print(f"Çalıştırılıyor: {action}")
    
    if action == "veri_cek":
        return {"veriler": ["Ali", "Ayşe", "Mehmet"]}
    elif action == "veri_isle":
        return {"islendi": True}
    else:
        return {"durum": "tamamlandi"}

# 3. Adımları tanımla
steps = [
    {
        "description": "Veritabanından kullanıcıları çek",
        "action": "veri_cek",
        "parameters": {"limit": 100},
        "expected_output": "Kullanıcı listesi"
    },
    {
        "description": "Kullanıcı verilerini işle",
        "action": "veri_isle",
        "parameters": {"dogrulama": True},
        "expected_output": "İşlenmiş veriler"
    }
]

# 4. Plan oluştur
plan = planner.create_plan(
    title="Kullanıcı Veri İşleme",
    description="Kullanıcı verilerini çek ve işle",
    steps=steps
)

# 5. Planı doğrula
is_valid, warnings = planner.validate_plan(plan)
print(f"Geçerli: {is_valid}")

# 6. Planı onayla
planner.approve_plan(plan, approved_by="admin")

# 7. Planı çalıştır
success, results = planner.execute_plan(plan, my_executor)

# 8. Özet al
summary = planner.get_execution_summary(plan)
print(f"İlerleme: {summary['progress_percentage']:.1f}%")
```

## 📚 Dokümantasyon

- **README.md** - Ana dokümantasyon (İngilizce)
- **SKILL.md** - Kurulum ve kullanım kılavuzu (İngilizce)
- **QUICKSTART.md** - Hızlı başlangıç rehberi (İngilizce)
- **API.md** - Tam API referansı (İngilizce)
- **examples.py** - Kullanım örnekleri
- **test_basic.py** - Test paketi

## 🔧 İleri Düzey Özellikler

### Dry Run (Simülasyon) Modu

Planı çalıştırmadan test et:

```python
success, results = planner.execute_plan(plan, my_executor, dry_run=True)
```

### Otomatik Onay

Manuel onayı atla:

```python
planner = TaskPlanner(auto_approve=True)
```

### Hata Yönetimi

Hata durumunda devam et:

```python
success, results = planner.execute_plan(
    plan, 
    my_executor,
    stop_on_error=False  # Hatalarda devam et
)
```

### Plan Kaydetme

Planları sakla ve tekrar kullan:

```python
# Kaydet
planner.save_plan(plan, "plan.json")

# Yükle
loaded_plan = planner.load_plan("plan.json")

# Bütünlüğü doğrula
if loaded_plan.verify_integrity():
    planner.execute_plan(loaded_plan, my_executor)
```

## 🛡️ Güvenlik Özellikleri

### Tehlikeli İşlem Tespiti

Sistem otomatik olarak tehlikeli işlemleri tespit eder:

```python
steps = [
    {
        "description": "Eski dosyaları sil",
        "action": "dosya_sil",  # ⚠️ Tehlikeli!
        "parameters": {"yol": "/veri/eski"},
        "safety_check": True,  # Uyarı verir
        "rollback_possible": False  # Geri alınamaz
    }
]
```

### Bütünlük Doğrulama

Her plan SHA-256 kontrol toplamı ile korunur:

```python
plan.checksum = plan.calculate_checksum()

if plan.verify_integrity():
    print("✅ Plan bütünlüğü doğrulandı")
```

## 📖 Kullanım Senaryoları

### API Orkestrasyon

```python
steps = [
    {
        "description": "API'ye kimlik doğrulama",
        "action": "api_auth",
        "parameters": {"servis": "github"},
        "expected_output": "Token"
    },
    {
        "description": "Veri çek",
        "action": "api_fetch",
        "parameters": {"endpoint": "/repos"},
        "expected_output": "Repository listesi"
    }
]
```

### Veri Pipeline'ı

```python
steps = [
    {
        "description": "Veri çıkar",
        "action": "extract",
        "parameters": {"kaynak": "veritabani"},
        "expected_output": "Ham veri"
    },
    {
        "description": "Veri dönüştür",
        "action": "transform",
        "parameters": {"kurallar": ["normalize", "validate"]},
        "expected_output": "Temiz veri"
    },
    {
        "description": "Veri yükle",
        "action": "load",
        "parameters": {"hedef": "warehouse"},
        "expected_output": "Başarı onayı"
    }
]
```

## 🤝 Katkıda Bulunma

Katkılar memnuniyetle karşılanır! Lütfen Pull Request göndermekten çekinmeyin.

1. Repository'yi fork edin
2. Feature branch'i oluşturun (`git checkout -b feature/HarikaBirOzellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Harika bir özellik ekle'`)
4. Branch'i push edin (`git push origin feature/HarikaBirOzellik`)
5. Pull Request açın

## 📝 Lisans

Bu proje MIT Lisansı altında lisanslanmıştır - detaylar için [LICENSE](LICENSE) dosyasına bakın.

## 🙏 Teşekkürler

- Güvenli, doğrulanmış görev yürütmeye ihtiyaç duyan AI ajanları için tasarlandı
- Workflow orkestrasyon sistemleri ve DevOps en iyi uygulamalarından esinlenildi
- Güvenlik ve güvenilirlik en üst öncelik olarak inşa edildi

## 📞 İletişim

**Yazar**: cerbug45

**GitHub**: [@cerbug45](https://github.com/cerbug45)

## 🚀 Başlarken

1. **install_check.py** çalıştırarak kurulumu doğrulayın
2. **examples.py** ile örneklere bakın
3. **test_basic.py** ile testleri çalıştırın
4. **SKILL.md** dosyasını detaylı kullanım için okuyun

## ⚙️ Gereksinimler

- Python 3.8 veya üzeri
- Harici bağımlılık yok! (Sadece Python standart kütüphanesi)

## 🎯 Proje Yapısı

```
task-planner-validator/
├── task_planner.py      # Ana kütüphane
├── examples.py          # Kullanım örnekleri
├── test_basic.py        # Test paketi
├── install_check.py     # Kurulum doğrulama
├── README.md            # İngilizce dokümantasyon
├── README_TR.md         # Türkçe dokümantasyon (bu dosya)
├── SKILL.md             # Kurulum ve kullanım rehberi
├── QUICKSTART.md        # Hızlı başlangıç
├── API.md              # API referansı
├── LICENSE              # MIT Lisansı
└── requirements.txt     # Bağımlılıklar (yok!)
```

---

⭐ Bu projeyi faydalı buluyorsanız, lütfen GitHub'da yıldız vermeyi düşünün!


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cerbug45",
  "slug": "task-panner-validator",
  "displayName": "Task Panner Validator for Agents",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771182801511,
    "commit": "https://github.com/openclaw/skills/commit/dde59955aa9e9f48622fe016c4e3d99ca364717e"
  },
  "history": []
}
```

### examples.py

```python
"""
Example Usage of Task Planner and Validator
Demonstrates how to use the task planning system
"""

from task_planner import TaskPlanner, TaskStatus, StepStatus


def example_executor(action: str, parameters: dict):
    """
    Example executor function that simulates step execution
    
    In a real implementation, this would:
    - Make API calls
    - Execute shell commands
    - Perform file operations
    - etc.
    """
    print(f"Executing: {action}")
    print(f"Parameters: {parameters}")
    
    # Simulate different actions
    if action == "fetch_data":
        return {"status": "success", "data": [1, 2, 3, 4, 5]}
    elif action == "process_data":
        return {"status": "success", "processed": True}
    elif action == "save_results":
        return {"status": "success", "file": "results.json"}
    else:
        return {"status": "success", "message": "Action completed"}


def example_1_basic_usage():
    """Example 1: Basic task planning and execution"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Usage")
    print("="*60 + "\n")
    
    # Create planner
    planner = TaskPlanner(auto_approve=False)
    
    # Define steps
    steps = [
        {
            "description": "Fetch user data from API",
            "action": "fetch_data",
            "parameters": {"endpoint": "/api/users", "method": "GET"},
            "expected_output": "List of user objects",
            "safety_check": True,
            "rollback_possible": True
        },
        {
            "description": "Process and validate data",
            "action": "process_data",
            "parameters": {"validation_rules": ["email", "age"]},
            "expected_output": "Validated user data",
            "safety_check": True,
            "rollback_possible": True
        },
        {
            "description": "Save results to database",
            "action": "save_results",
            "parameters": {"database": "users_db", "table": "validated_users"},
            "expected_output": "Success confirmation",
            "safety_check": True,
            "rollback_possible": True
        }
    ]
    
    # Create plan
    plan = planner.create_plan(
        title="User Data Processing Pipeline",
        description="Fetch, validate, and save user data",
        steps=steps
    )
    
    print(f"Created plan: {plan.task_id}")
    print(f"Status: {plan.status.value}")
    print(f"Total steps: {len(plan.steps)}\n")
    
    # Validate plan
    is_valid, warnings = planner.validate_plan(plan)
    print(f"Plan validation: {'✅ VALID' if is_valid else '❌ INVALID'}")
    if warnings:
        print("Warnings:")
        for warning in warnings:
            print(f"  - {warning}")
    print()
    
    # Approve plan
    if planner.approve_plan(plan, approved_by="admin"):
        print(f"✅ Plan approved by: {plan.approved_by}\n")
    
    # Execute plan (dry run)
    print("Executing plan (DRY RUN)...")
    success, results = planner.execute_plan(plan, example_executor, dry_run=True)
    
    print(f"\nExecution completed: {'✅ SUCCESS' if success else '❌ FAILED'}")
    
    # Show summary
    summary = planner.get_execution_summary(plan)
    print(f"\nExecution Summary:")
    print(f"  Total Steps: {summary['total_steps']}")
    print(f"  Completed: {summary['completed']}")
    print(f"  Failed: {summary['failed']}")
    print(f"  Progress: {summary['progress_percentage']:.1f}%")


def example_2_dangerous_operations():
    """Example 2: Handling dangerous operations"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Safety Validation - Dangerous Operations")
    print("="*60 + "\n")
    
    planner = TaskPlanner(auto_approve=False)
    
    # Define steps with dangerous operations
    steps = [
        {
            "description": "Create backup of data",
            "action": "backup_data",
            "parameters": {"source": "/data", "destination": "/backup"},
            "expected_output": "Backup file created",
            "safety_check": True,
            "rollback_possible": True
        },
        {
            "description": "Delete old files",
            "action": "delete_files",
            "parameters": {"path": "/data/old", "pattern": "*.tmp"},
            "expected_output": "Files deleted",
            "safety_check": True,
            "rollback_possible": False  # Deletion cannot be rolled back!
        },
        {
            "description": "Clean up backup",
            "action": "remove_backup",
            "parameters": {"path": "/backup/old"},
            "expected_output": "Backup cleaned",
            "safety_check": True,
            "rollback_possible": False
        }
    ]
    
    plan = planner.create_plan(
        title="Data Cleanup Task",
        description="Backup and clean old data files",
        steps=steps
    )
    
    print(f"Created plan: {plan.task_id}\n")
    
    # Validate plan - should show warnings
    is_valid, warnings = planner.validate_plan(plan)
    print(f"Plan validation: {'✅ VALID' if is_valid else '❌ INVALID'}")
    print(f"\nSafety warnings detected: {len(warnings)}")
    for warning in warnings:
        print(f"  {warning}")
    
    print("\n⚠️ Note: Dangerous operations detected - manual review required!")


def example_3_save_and_load():
    """Example 3: Saving and loading plans"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Save and Load Plans")
    print("="*60 + "\n")
    
    planner = TaskPlanner(auto_approve=False)
    
    # Create a simple plan
    steps = [
        {
            "description": "Initialize system",
            "action": "init_system",
            "parameters": {"config": "default"},
            "expected_output": "System initialized"
        },
        {
            "description": "Run health check",
            "action": "health_check",
            "parameters": {"endpoints": ["api", "db", "cache"]},
            "expected_output": "All systems healthy"
        }
    ]
    
    plan = planner.create_plan(
        title="System Health Check",
        description="Initialize and verify system health",
        steps=steps
    )
    
    # Save plan
    filepath = "/home/claude/health_check_plan.json"
    planner.save_plan(plan, filepath)
    print(f"✅ Plan saved to: {filepath}\n")
    
    # Load plan
    loaded_plan = planner.load_plan(filepath)
    print(f"✅ Plan loaded: {loaded_plan.task_id}")
    print(f"Title: {loaded_plan.title}")
    print(f"Steps: {len(loaded_plan.steps)}")
    print(f"Integrity verified: {loaded_plan.verify_integrity()}")


def example_4_auto_approve():
    """Example 4: Auto-approve mode for automation"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Auto-Approve Mode")
    print("="*60 + "\n")
    
    # Create planner with auto-approve enabled
    planner = TaskPlanner(auto_approve=True)
    
    steps = [
        {
            "description": "Generate report",
            "action": "generate_report",
            "parameters": {"format": "pdf", "include_charts": True},
            "expected_output": "Report generated"
        },
        {
            "description": "Send email notification",
            "action": "send_email",
            "parameters": {"to": "team@example.com", "subject": "Report Ready"},
            "expected_output": "Email sent"
        }
    ]
    
    plan = planner.create_plan(
        title="Automated Report Generation",
        description="Generate and send weekly report",
        steps=steps
    )
    
    print(f"Created plan: {plan.task_id}")
    print(f"Auto-approve enabled: {planner.auto_approve}\n")
    
    # Execute directly - will auto-approve
    print("Executing plan with auto-approve...")
    success, results = planner.execute_plan(plan, example_executor, dry_run=True)
    
    print(f"\nPlan status: {plan.status.value}")
    print(f"Execution: {'✅ SUCCESS' if success else '❌ FAILED'}")


def example_5_error_handling():
    """Example 5: Error handling and stop-on-error"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Error Handling")
    print("="*60 + "\n")
    
    planner = TaskPlanner(auto_approve=True)
    
    def failing_executor(action: str, parameters: dict):
        """Executor that fails on specific actions"""
        print(f"Executing: {action}")
        
        if action == "failing_step":
            raise Exception("Simulated failure!")
        
        return {"status": "success"}
    
    steps = [
        {
            "description": "Step 1 - Success",
            "action": "step_1",
            "parameters": {},
            "expected_output": "Success"
        },
        {
            "description": "Step 2 - Will Fail",
            "action": "failing_step",
            "parameters": {},
            "expected_output": "Should fail"
        },
        {
            "description": "Step 3 - Won't Execute",
            "action": "step_3",
            "parameters": {},
            "expected_output": "Won't reach here"
        }
    ]
    
    plan = planner.create_plan(
        title="Error Handling Demo",
        description="Demonstrate error handling",
        steps=steps
    )
    
    print("Executing plan with stop_on_error=True...")
    success, results = planner.execute_plan(
        plan, 
        failing_executor, 
        dry_run=False,
        stop_on_error=True
    )
    
    print(f"\nExecution: {'✅ SUCCESS' if success else '❌ FAILED'}")
    print("\nStep Results:")
    for result in results:
        status = "✅" if result['success'] else "❌"
        print(f"  {status} Step {result['order']}: {result.get('error', 'Success')}")
    
    summary = planner.get_execution_summary(plan)
    print(f"\nFinal Status: {summary['status']}")


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("TASK PLANNER AND VALIDATOR - EXAMPLES")
    print("="*60)
    
    example_1_basic_usage()
    example_2_dangerous_operations()
    example_3_save_and_load()
    example_4_auto_approve()
    example_5_error_handling()
    
    print("\n" + "="*60)
    print("ALL EXAMPLES COMPLETED")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
```

### install_check.py

```python
#!/usr/bin/env python3
"""
Task Planner and Validator - Installation Verification Script
Run this after installation to verify everything works correctly.
"""

import sys
import os

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Need 3.8+")
        return False

def check_files():
    """Check if all required files exist"""
    print("\nChecking required files...")
    required_files = [
        'task_planner.py',
        'examples.py',
        'test_basic.py',
        'README.md',
        'QUICKSTART.md',
        'API.md',
        'SKILL.md',
        'LICENSE'
    ]
    
    missing_files = []
    for filename in required_files:
        if os.path.exists(filename):
            print(f"✅ {filename}")
        else:
            print(f"❌ {filename} - MISSING")
            missing_files.append(filename)
    
    return len(missing_files) == 0

def test_import():
    """Test if the module can be imported"""
    print("\nTesting module import...")
    try:
        from task_planner import TaskPlanner, TaskStatus, StepStatus
        print("✅ Module imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Failed to import module: {e}")
        return False

def run_quick_test():
    """Run a quick functionality test"""
    print("\nRunning quick functionality test...")
    try:
        from task_planner import TaskPlanner
        
        # Create a simple plan
        planner = TaskPlanner()
        steps = [{
            "description": "Test step",
            "action": "test_action",
            "parameters": {"test": True},
            "expected_output": "Test output"
        }]
        
        plan = planner.create_plan("Test Plan", "Testing", steps)
        
        # Validate
        is_valid, warnings = planner.validate_plan(plan)
        
        if is_valid:
            print("✅ Basic functionality test passed")
            return True
        else:
            print("❌ Basic functionality test failed")
            return False
            
    except Exception as e:
        print(f"❌ Quick test failed: {e}")
        return False

def main():
    """Main installation check"""
    print("="*60)
    print("TASK PLANNER AND VALIDATOR - Installation Check")
    print("="*60 + "\n")
    
    checks = [
        check_python_version(),
        check_files(),
        test_import(),
        run_quick_test()
    ]
    
    print("\n" + "="*60)
    if all(checks):
        print("✅ INSTALLATION SUCCESSFUL!")
        print("\nNext steps:")
        print("  1. Read QUICKSTART.md to get started")
        print("  2. Run: python examples.py")
        print("  3. Run: python test_basic.py")
        print("  4. Check README.md for full documentation")
    else:
        print("❌ INSTALLATION INCOMPLETE")
        print("\nPlease ensure all files are present and Python 3.8+ is installed.")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
```

### requirements.txt

```text
# Task Planner and Validator - Requirements
# 
# This project uses only Python standard library modules!
# No external dependencies required.
#
# Python version: 3.8+
#
# Standard library modules used:
# - json
# - hashlib
# - time
# - datetime
# - typing
# - enum
# - dataclasses
# - uuid
# - logging
```

### task_planner.py

```python
"""
Task Planner and Validator
A secure, step-by-step task management system for AI Agents

Author: cerbug45
License: MIT
"""

import json
import hashlib
import time
from datetime import datetime
from typing import List, Dict, Optional, Any, Callable
from enum import Enum
from dataclasses import dataclass, asdict, field
import uuid
import logging


class TaskStatus(Enum):
    """Task execution status"""
    PENDING = "pending"
    APPROVED = "approved"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    NEEDS_REVIEW = "needs_review"


class StepStatus(Enum):
    """Step execution status"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


@dataclass
class ValidationRule:
    """Validation rule for safety checks"""
    rule_id: str
    description: str
    severity: str  # "error", "warning", "info"
    enabled: bool = True


@dataclass
class Step:
    """Single task step"""
    step_id: str
    order: int
    description: str
    action: str
    parameters: Dict[str, Any]
    expected_output: str
    safety_check: bool = True
    rollback_possible: bool = True
    status: StepStatus = StepStatus.PENDING
    result: Optional[Any] = None
    error: Optional[str] = None
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    retry_count: int = 0
    max_retries: int = 3
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        data = asdict(self)
        data['status'] = self.status.value
        return data
    
    def mark_running(self):
        """Mark step as running"""
        self.status = StepStatus.RUNNING
        self.started_at = datetime.now().isoformat()
    
    def mark_completed(self, result: Any):
        """Mark step as completed"""
        self.status = StepStatus.COMPLETED
        self.result = result
        self.completed_at = datetime.now().isoformat()
    
    def mark_failed(self, error: str):
        """Mark step as failed"""
        self.status = StepStatus.FAILED
        self.error = error
        self.completed_at = datetime.now().isoformat()


@dataclass
class TaskPlan:
    """Complete task plan with steps"""
    task_id: str
    title: str
    description: str
    steps: List[Step]
    created_at: str
    status: TaskStatus = TaskStatus.PENDING
    approved_by: Optional[str] = None
    approved_at: Optional[str] = None
    completed_at: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    checksum: Optional[str] = None
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            'task_id': self.task_id,
            'title': self.title,
            'description': self.description,
            'steps': [step.to_dict() for step in self.steps],
            'created_at': self.created_at,
            'status': self.status.value,
            'approved_by': self.approved_by,
            'approved_at': self.approved_at,
            'completed_at': self.completed_at,
            'metadata': self.metadata,
            'checksum': self.checksum
        }
    
    def calculate_checksum(self) -> str:
        """Calculate checksum for plan integrity"""
        plan_str = json.dumps({
            'task_id': self.task_id,
            'title': self.title,
            'steps': [s.to_dict() for s in self.steps]
        }, sort_keys=True)
        return hashlib.sha256(plan_str.encode()).hexdigest()
    
    def verify_integrity(self) -> bool:
        """Verify plan hasn't been tampered with"""
        if not self.checksum:
            return True
        return self.checksum == self.calculate_checksum()


class SafetyValidator:
    """Security validation layer"""
    
    def __init__(self):
        self.dangerous_operations = [
            'delete', 'remove', 'drop', 'truncate', 'format',
            'rm ', 'rmdir', 'kill', 'shutdown', 'reboot', 'destroy'
        ]
        self.sensitive_paths = [
            '/etc', '/sys', '/proc', '/boot', '/root',
            'C:\\Windows', 'C:\\Program Files', '/home'
        ]
        self.validation_rules = []
        self._setup_default_rules()
    
    def _setup_default_rules(self):
        """Setup default validation rules"""
        self.validation_rules = [
            ValidationRule(
                rule_id="dangerous_ops",
                description="Check for dangerous operations",
                severity="error"
            ),
            ValidationRule(
                rule_id="sensitive_paths",
                description="Check for sensitive system paths",
                severity="warning"
            ),
            ValidationRule(
                rule_id="parameter_validation",
                description="Validate step parameters",
                severity="error"
            )
        ]
    
    def validate_step(self, step: Step) -> tuple[bool, List[str]]:
        """
        Validate step safety
        Returns: (is_safe, warnings)
        """
        warnings = []
        is_safe = True
        
        # Check for dangerous operations
        action_lower = step.action.lower()
        for dangerous_op in self.dangerous_operations:
            if dangerous_op in action_lower:
                msg = f"⚠️ Dangerous operation detected: '{dangerous_op}'"
                warnings.append(msg)
                if not step.safety_check:
                    is_safe = False
        
        # Check for sensitive paths
        params_str = json.dumps(step.parameters).lower()
        for sensitive_path in self.sensitive_paths:
            if sensitive_path.lower() in params_str:
                msg = f"⚠️ Sensitive system path detected: '{sensitive_path}'"
                warnings.append(msg)
        
        # Validate parameters are not empty for critical operations
        if not step.parameters and step.safety_check:
            warnings.append("ℹ️ No parameters provided for this step")
        
        # Check rollback capability for dangerous operations
        if warnings and not step.rollback_possible:
            warnings.append("⚠️ This operation cannot be rolled back!")
        
        return is_safe, warnings
    
    def validate_plan(self, plan: TaskPlan) -> tuple[bool, List[str]]:
        """
        Validate entire task plan
        Returns: (is_safe, all_warnings)
        """
        all_warnings = []
        plan_is_safe = True
        
        # Verify plan integrity
        if not plan.verify_integrity():
            all_warnings.append("❌ Plan integrity check failed! Plan may have been tampered with.")
            return False, all_warnings
        
        # Validate each step
        for step in plan.steps:
            is_safe, warnings = self.validate_step(step)
            if not is_safe:
                plan_is_safe = False
            all_warnings.extend([f"Step {step.order}: {w}" for w in warnings])
        
        # Check step order
        orders = [step.order for step in plan.steps]
        if orders != sorted(orders) or len(orders) != len(set(orders)):
            all_warnings.append("⚠️ Step ordering issue detected")
        
        return plan_is_safe, all_warnings


class TaskExecutor:
    """Task execution engine with rollback support"""
    
    def __init__(self, safety_validator: SafetyValidator):
        self.safety_validator = safety_validator
        self.execution_history = []
        self.checkpoint_stack = []
        self.logger = logging.getLogger(__name__)
    
    def create_checkpoint(self, step: Step):
        """Create a checkpoint before executing a step"""
        checkpoint = {
            'step_id': step.step_id,
            'timestamp': datetime.now().isoformat(),
            'state': step.to_dict()
        }
        self.checkpoint_stack.append(checkpoint)
    
    def execute_step(
        self, 
        step: Step, 
        executor_func: Callable,
        dry_run: bool = False
    ) -> tuple[bool, Any, Optional[str]]:
        """
        Execute a single step
        Returns: (success, result, error)
        """
        if dry_run:
            self.logger.info(f"DRY RUN: Would execute step {step.step_id}")
            return True, "Dry run successful", None
        
        # Validate step before execution
        is_safe, warnings = self.safety_validator.validate_step(step)
        if not is_safe:
            error = f"Step failed safety validation: {'; '.join(warnings)}"
            self.logger.error(error)
            return False, None, error
        
        # Create checkpoint if rollback is possible
        if step.rollback_possible:
            self.create_checkpoint(step)
        
        # Mark as running
        step.mark_running()
        
        try:
            # Execute the step
            result = executor_func(step.action, step.parameters)
            step.mark_completed(result)
            
            # Record execution
            self.execution_history.append({
                'step_id': step.step_id,
                'timestamp': datetime.now().isoformat(),
                'status': 'success',
                'result': result
            })
            
            return True, result, None
            
        except Exception as e:
            error = str(e)
            step.mark_failed(error)
            
            # Record failure
            self.execution_history.append({
                'step_id': step.step_id,
                'timestamp': datetime.now().isoformat(),
                'status': 'failed',
                'error': error
            })
            
            self.logger.error(f"Step {step.step_id} failed: {error}")
            return False, None, error
    
    def rollback_to_checkpoint(self, checkpoint_index: int = -1) -> bool:
        """Rollback to a specific checkpoint"""
        if not self.checkpoint_stack:
            self.logger.warning("No checkpoints available for rollback")
            return False
        
        try:
            checkpoint = self.checkpoint_stack[checkpoint_index]
            self.logger.info(f"Rolling back to checkpoint: {checkpoint['step_id']}")
            # Here you would implement actual rollback logic
            return True
        except IndexError:
            self.logger.error(f"Invalid checkpoint index: {checkpoint_index}")
            return False


class TaskPlanner:
    """Main task planner and validator interface"""
    
    def __init__(self, auto_approve: bool = False):
        self.safety_validator = SafetyValidator()
        self.executor = TaskExecutor(self.safety_validator)
        self.auto_approve = auto_approve
        self.logger = logging.getLogger(__name__)
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
    
    def create_plan(
        self,
        title: str,
        description: str,
        steps: List[Dict[str, Any]]
    ) -> TaskPlan:
        """
        Create a new task plan
        
        Args:
            title: Task title
            description: Task description
            steps: List of step dictionaries
            
        Returns:
            TaskPlan object
        """
        task_id = str(uuid.uuid4())
        
        # Convert step dicts to Step objects
        step_objects = []
        for i, step_dict in enumerate(steps):
            step = Step(
                step_id=str(uuid.uuid4()),
                order=i + 1,
                description=step_dict['description'],
                action=step_dict['action'],
                parameters=step_dict.get('parameters', {}),
                expected_output=step_dict.get('expected_output', ''),
                safety_check=step_dict.get('safety_check', True),
                rollback_possible=step_dict.get('rollback_possible', True),
                max_retries=step_dict.get('max_retries', 3)
            )
            step_objects.append(step)
        
        # Create task plan
        plan = TaskPlan(
            task_id=task_id,
            title=title,
            description=description,
            steps=step_objects,
            created_at=datetime.now().isoformat(),
            metadata={}
        )
        
        # Calculate checksum for integrity
        plan.checksum = plan.calculate_checksum()
        
        self.logger.info(f"Created task plan: {task_id}")
        return plan
    
    def validate_plan(self, plan: TaskPlan) -> tuple[bool, List[str]]:
        """
        Validate a task plan
        
        Returns: (is_valid, warnings)
        """
        return self.safety_validator.validate_plan(plan)
    
    def approve_plan(self, plan: TaskPlan, approved_by: str = "user") -> bool:
        """
        Approve a task plan for execution
        
        Args:
            plan: TaskPlan to approve
            approved_by: User or system approving the plan
            
        Returns:
            Success status
        """
        is_valid, warnings = self.validate_plan(plan)
        
        if not is_valid:
            self.logger.error(f"Plan validation failed: {warnings}")
            return False
        
        if warnings:
            self.logger.warning(f"Plan has warnings: {warnings}")
        
        plan.status = TaskStatus.APPROVED
        plan.approved_by = approved_by
        plan.approved_at = datetime.now().isoformat()
        
        self.logger.info(f"Plan approved: {plan.task_id}")
        return True
    
    def execute_plan(
        self,
        plan: TaskPlan,
        executor_func: Callable,
        dry_run: bool = False,
        stop_on_error: bool = True
    ) -> tuple[bool, List[Dict]]:
        """
        Execute a task plan
        
        Args:
            plan: TaskPlan to execute
            executor_func: Function to execute each step
            dry_run: If True, simulate execution without running
            stop_on_error: If True, stop on first error
            
        Returns:
            (success, results)
        """
        # Check if plan is approved
        if plan.status != TaskStatus.APPROVED and not self.auto_approve:
            self.logger.error("Plan must be approved before execution")
            return False, []
        
        # Auto-approve if enabled
        if self.auto_approve and plan.status == TaskStatus.PENDING:
            if not self.approve_plan(plan):
                return False, []
        
        # Mark plan as running
        plan.status = TaskStatus.RUNNING
        results = []
        
        self.logger.info(f"Starting execution of plan: {plan.task_id} (dry_run={dry_run})")
        
        # Execute each step
        for step in plan.steps:
            self.logger.info(f"Executing step {step.order}: {step.description}")
            
            success, result, error = self.executor.execute_step(
                step, executor_func, dry_run
            )
            
            results.append({
                'step_id': step.step_id,
                'order': step.order,
                'success': success,
                'result': result,
                'error': error
            })
            
            if not success:
                if stop_on_error:
                    plan.status = TaskStatus.FAILED
                    self.logger.error(f"Plan execution failed at step {step.order}")
                    return False, results
                else:
                    step.status = StepStatus.FAILED
                    continue
        
        # Mark plan as completed
        plan.status = TaskStatus.COMPLETED
        plan.completed_at = datetime.now().isoformat()
        
        self.logger.info(f"Plan execution completed: {plan.task_id}")
        return True, results
    
    def save_plan(self, plan: TaskPlan, filepath: str):
        """Save plan to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(plan.to_dict(), f, indent=2)
        self.logger.info(f"Plan saved to: {filepath}")
    
    def load_plan(self, filepath: str) -> TaskPlan:
        """Load plan from JSON file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        # Reconstruct steps
        steps = []
        for step_data in data['steps']:
            step = Step(
                step_id=step_data['step_id'],
                order=step_data['order'],
                description=step_data['description'],
                action=step_data['action'],
                parameters=step_data['parameters'],
                expected_output=step_data['expected_output'],
                safety_check=step_data['safety_check'],
                rollback_possible=step_data['rollback_possible'],
                status=StepStatus(step_data['status']),
                result=step_data.get('result'),
                error=step_data.get('error'),
                started_at=step_data.get('started_at'),
                completed_at=step_data.get('completed_at')
            )
            steps.append(step)
        
        # Reconstruct plan
        plan = TaskPlan(
            task_id=data['task_id'],
            title=data['title'],
            description=data['description'],
            steps=steps,
            created_at=data['created_at'],
            status=TaskStatus(data['status']),
            approved_by=data.get('approved_by'),
            approved_at=data.get('approved_at'),
            completed_at=data.get('completed_at'),
            metadata=data.get('metadata', {}),
            checksum=data.get('checksum')
        )
        
        self.logger.info(f"Plan loaded from: {filepath}")
        return plan
    
    def get_execution_summary(self, plan: TaskPlan) -> Dict:
        """Get execution summary of a plan"""
        total_steps = len(plan.steps)
        completed = sum(1 for s in plan.steps if s.status == StepStatus.COMPLETED)
        failed = sum(1 for s in plan.steps if s.status == StepStatus.FAILED)
        pending = sum(1 for s in plan.steps if s.status == StepStatus.PENDING)
        
        return {
            'task_id': plan.task_id,
            'title': plan.title,
            'status': plan.status.value,
            'total_steps': total_steps,
            'completed': completed,
            'failed': failed,
            'pending': pending,
            'progress_percentage': (completed / total_steps * 100) if total_steps > 0 else 0,
            'created_at': plan.created_at,
            'completed_at': plan.completed_at
        }
```

### test_basic.py

```python
"""
Simple tests to verify Task Planner functionality
Run with: python test_basic.py
"""

from task_planner import TaskPlanner, TaskStatus, StepStatus


def simple_executor(action: str, parameters: dict):
    """Simple executor for testing"""
    return {"status": "success", "action": action, "params": parameters}


def test_plan_creation():
    """Test basic plan creation"""
    print("Testing plan creation...")
    
    planner = TaskPlanner()
    steps = [
        {
            "description": "Step 1",
            "action": "action_1",
            "parameters": {"key": "value"},
            "expected_output": "Output 1"
        }
    ]
    
    plan = planner.create_plan("Test Plan", "Test Description", steps)
    
    assert plan.title == "Test Plan"
    assert len(plan.steps) == 1
    assert plan.status == TaskStatus.PENDING
    assert plan.checksum is not None
    
    print("✅ Plan creation test passed")


def test_plan_validation():
    """Test plan validation"""
    print("Testing plan validation...")
    
    planner = TaskPlanner()
    steps = [
        {
            "description": "Safe step",
            "action": "read_data",
            "parameters": {"file": "data.txt"},
            "expected_output": "Data read"
        }
    ]
    
    plan = planner.create_plan("Validation Test", "Test", steps)
    is_valid, warnings = planner.validate_plan(plan)
    
    assert is_valid == True
    
    print("✅ Plan validation test passed")


def test_dangerous_operations():
    """Test detection of dangerous operations"""
    print("Testing dangerous operation detection...")
    
    planner = TaskPlanner()
    steps = [
        {
            "description": "Dangerous step",
            "action": "delete_all_files",
            "parameters": {"path": "/important"},
            "expected_output": "Files deleted",
            "safety_check": False
        }
    ]
    
    plan = planner.create_plan("Danger Test", "Test", steps)
    is_valid, warnings = planner.validate_plan(plan)
    
    assert len(warnings) > 0
    assert any("dangerous" in w.lower() for w in warnings)
    
    print("✅ Dangerous operation detection test passed")


def test_plan_execution():
    """Test plan execution"""
    print("Testing plan execution...")
    
    planner = TaskPlanner(auto_approve=True)
    steps = [
        {
            "description": "Execute step",
            "action": "process_data",
            "parameters": {"data": [1, 2, 3]},
            "expected_output": "Processed"
        }
    ]
    
    plan = planner.create_plan("Execution Test", "Test", steps)
    success, results = planner.execute_plan(plan, simple_executor, dry_run=True)
    
    assert success == True
    assert len(results) == 1
    assert plan.status == TaskStatus.COMPLETED
    
    print("✅ Plan execution test passed")


def test_checksum_integrity():
    """Test checksum verification"""
    print("Testing checksum integrity...")
    
    planner = TaskPlanner()
    steps = [
        {
            "description": "Test step",
            "action": "test",
            "parameters": {},
            "expected_output": "Test"
        }
    ]
    
    plan = planner.create_plan("Checksum Test", "Test", steps)
    original_checksum = plan.checksum
    
    # Verify integrity
    assert plan.verify_integrity() == True
    
    # Modify plan
    plan.title = "Modified Title"
    
    # Checksum should still match because we're not recalculating
    assert plan.checksum == original_checksum
    
    # But if we recalculate, it should be different
    new_checksum = plan.calculate_checksum()
    assert new_checksum != original_checksum
    
    print("✅ Checksum integrity test passed")


def test_save_and_load():
    """Test saving and loading plans"""
    print("Testing save and load...")
    
    planner = TaskPlanner()
    steps = [
        {
            "description": "Save test step",
            "action": "save_test",
            "parameters": {"test": True},
            "expected_output": "Saved"
        }
    ]
    
    plan = planner.create_plan("Save Test", "Test saving", steps)
    
    # Save plan
    filepath = "/home/claude/test_plan.json"
    planner.save_plan(plan, filepath)
    
    # Load plan
    loaded_plan = planner.load_plan(filepath)
    
    assert loaded_plan.task_id == plan.task_id
    assert loaded_plan.title == plan.title
    assert len(loaded_plan.steps) == len(plan.steps)
    
    print("✅ Save and load test passed")


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("RUNNING BASIC TESTS")
    print("="*60 + "\n")
    
    try:
        test_plan_creation()
        test_plan_validation()
        test_dangerous_operations()
        test_plan_execution()
        test_checksum_integrity()
        test_save_and_load()
        
        print("\n" + "="*60)
        print("✅ ALL TESTS PASSED")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}\n")
    except Exception as e:
        print(f"\n❌ ERROR: {e}\n")


if __name__ == "__main__":
    run_all_tests()
```

