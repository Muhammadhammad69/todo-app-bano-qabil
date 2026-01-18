# Data Model: Tag Management

## Entity Definitions

### Task Entity
- **id**: String (UUID) - Unique identifier for each task
- **title**: String - Required text title of the task
- **description**: String - Optional detailed description of the task
- **completed**: Boolean - Indicates completion status (default: False)
- **priority**: String - Priority level ("high", "medium", "low"; default: "medium")
- **tags**: List<String> - List of category labels/keywords associated with the task

### Tag Entity
- **name**: String - Name of the tag (validated to allow only letters, numbers, spaces, hyphens, underscores)
- **validation**: Tag names must conform to the pattern [a-zA-Z0-9 _-] (alphanumeric characters, spaces, hyphens, underscores)
- **uniqueness**: Within a single task, tags must be unique (no duplicates allowed)

## Relationships

### Task → Tags
- One-to-Many: A single task can have zero or more tags
- Bidirectional: Tasks contain references to their tags
- Cardinality: 0..* tags per task
- Constraint: Tags are stored as a list within each task object

## Validation Rules

### Tag Name Validation
- Must contain only letters, numbers, spaces, hyphens, and underscores
- Must not be empty when trimmed of whitespace
- Must not exceed reasonable length (implementation-defined)
- Must be unique within the context of a single task

### Task-Level Constraints
- A task cannot have duplicate tags (same tag name appearing multiple times)
- Empty tags (containing only whitespace) should be filtered out
- Tags should be normalized (trimmed of leading/trailing whitespace)

## State Transitions

### Adding Tags to Task
1. Validate new tags against naming rules
2. Check for duplicates within the existing task tags
3. Append valid, unique tags to the task's tags list
4. Persist updated task to storage

### Removing Tags from Task
1. Verify that specified tags exist on the task
2. Remove specified tags from the task's tags list
3. Maintain other tags unchanged
4. Persist updated task to storage

## Storage Format

### JSON Representation
```json
{
  "id": "unique-task-id",
  "title": "Task Title",
  "description": "Task Description",
  "completed": false,
  "priority": "medium",
  "tags": ["work", "urgent", "follow-up"]
}
```

### Persistence
- Tags are persisted as part of the task object in todos.json
- No separate tag storage required
- Backward compatible with existing data structure