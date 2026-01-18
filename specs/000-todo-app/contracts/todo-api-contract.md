# API Contract for Console-Based Python Todo Application

## Overview
This contract defines the functional interfaces and behaviors for the console-based todo application. Since this is a CLI application, the "API" refers to the functional interfaces exposed through the command-line interface.

## Core Data Types

### Task
Represents a single todo item with the following properties:

```python
{
    "id": str,           # Unique identifier for the task
    "title": str,        # Required title of the task
    "description": str,  # Optional description of the task
    "completed": bool,   # Boolean indicating completion status
    "priority": str,     # Priority level: "high", "medium", "low"
    "tags": list        # List of category tags associated with the task
}
```

### Analytics
Calculated statistics about the task collection:

```python
{
    "total_todos": int,
    "completed_todos": int,
    "pending_todos": int,
    "completion_percentage": float
}
```

## Functional Interfaces

### Task Management Functions

#### add_task(title: str, description: str = "", priority: str = "medium", tags: list = []) -> Task
- **Purpose**: Creates a new task with the provided details
- **Parameters**:
  - title (required): Task title
  - description (optional): Task description
  - priority (optional): Priority level (default: "medium")
  - tags (optional): List of tags (default: [])
- **Returns**: Task object with assigned ID and completion status (False)
- **Side effect**: Saves updated task list to persistence

#### get_all_tasks() -> list[Task]
- **Purpose**: Retrieves all tasks in the system
- **Returns**: List of all Task objects
- **Side effect**: Loads tasks from persistence if needed

#### update_task(task_id: str, title: str = None, description: str = None) -> Task
- **Purpose**: Updates an existing task with new information
- **Parameters**:
  - task_id (required): ID of the task to update
  - title (optional): New title for the task
  - description (optional): New description for the task
- **Returns**: Updated Task object
- **Side effect**: Saves updated task list to persistence

#### delete_task(task_id: str) -> bool
- **Purpose**: Removes a task from the system
- **Parameters**:
  - task_id (required): ID of the task to delete
- **Returns**: True if deletion was successful, False otherwise
- **Side effect**: Saves updated task list to persistence

#### toggle_completion(task_id: str) -> Task
- **Purpose**: Toggles the completion status of a task
- **Parameters**:
  - task_id (required): ID of the task to update
- **Returns**: Updated Task object
- **Side effect**: Saves updated task list to persistence

### Advanced Features

#### search_tasks(keyword: str) -> list[Task]
- **Purpose**: Finds tasks containing the keyword in their title
- **Parameters**:
  - keyword (required): Search term to match against task titles
- **Returns**: List of Task objects matching the search

#### filter_tasks(status: str = None, priority: str = None) -> list[Task]
- **Purpose**: Filters tasks based on completion status and/or priority
- **Parameters**:
  - status (optional): "completed", "pending", or None
  - priority (optional): "high", "medium", "low", or None
- **Returns**: List of Task objects matching the filter criteria

#### sort_tasks(sort_by: str) -> list[Task]
- **Purpose**: Sorts tasks by specified attribute
- **Parameters**:
  - sort_by (required): "priority" or "title"
- **Returns**: List of Task objects sorted accordingly

#### get_analytics() -> Analytics
- **Purpose**: Calculates and returns task statistics
- **Returns**: Analytics object with calculated statistics

### Persistence Functions

#### load_tasks() -> list[Task]
- **Purpose**: Loads all tasks from the JSON persistence file
- **Returns**: List of Task objects from storage
- **Exception**: Handles file not found and JSON parsing errors

#### save_tasks(tasks: list[Task]) -> bool
- **Purpose**: Saves all tasks to the JSON persistence file
- **Parameters**:
  - tasks (required): List of Task objects to save
- **Returns**: True if save was successful, False otherwise
- **Exception**: Handles file write errors