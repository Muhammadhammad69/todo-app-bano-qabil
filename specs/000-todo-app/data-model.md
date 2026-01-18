# Data Model for Console-Based Python Todo Application

## Task Entity

### Attributes
- **id** (str/int): Unique identifier for each task (UUID string or sequential integer)
- **title** (str): Required text title of the task
- **description** (str): Optional detailed description of the task
- **completed** (bool): Boolean indicating completion status (default: False)
- **priority** (str): Priority level - "high", "medium", or "low" (default: "medium")
- **tags** (list): List of category labels/keywords associated with the task (default: [])

### Validation Rules
- id: Must be unique across all tasks
- title: Required, must be non-empty string
- description: Optional, if provided must be a string
- completed: Must be boolean value
- priority: Must be one of "high", "medium", "low"
- tags: Must be a list of strings

### Example Representation
```python
{
    "id": "1",
    "title": "Complete project proposal",
    "description": "Finish the proposal document and send to team lead",
    "completed": False,
    "priority": "high",
    "tags": ["work", "urgent"]
}
```

## TaskList Entity

### Description
Collection of Task entities that supports filtering, sorting, and searching operations

### Operations
- Add task to collection
- Remove task from collection
- Find task by ID
- Filter tasks by completion status
- Filter tasks by priority
- Filter tasks by tags
- Search tasks by title
- Sort tasks by priority
- Sort tasks by title alphabetically

## Analytics Entity

### Calculated Values
- **total_todos** (int): Count of all tasks in the system
- **completed_todos** (int): Count of completed tasks
- **pending_todos** (int): Count of incomplete tasks
- **completion_percentage** (float): Percentage of completed tasks (rounded to 2 decimal places)

### Calculation Logic
- total_todos = len(task_list)
- completed_todos = sum(1 for task in task_list if task.completed)
- pending_todos = total_todos - completed_todos
- completion_percentage = (completed_todos / total_todos) * 100 if total_todos > 0 else 0