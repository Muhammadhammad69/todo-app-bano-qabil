# Quickstart Guide: Tag Management

## Overview
This guide explains how to implement and use the tag management functionality in the console-based todo application.

## New Features Added
1. Add tags to existing tasks
2. Remove specific tags from existing tasks

## Implementation Steps

### 1. Add Tag Management Functions
- `add_tags_to_task(task_id, new_tags)` - Adds one or more tags to an existing task
- `remove_tags_from_task(task_id, tags_to_remove)` - Removes specific tags from an existing task

### 2. Update Menu System
- Add "Add tags to task" option (option 11)
- Add "Remove tags from task" option (option 12)

### 3. Tag Validation
- Reuse existing `validate_tags()` function
- Prevent duplicate tags on the same task
- Validate tag names according to requirements

## How to Use

### Adding Tags to Existing Tasks
1. Run the application
2. Select option 11: "Add tags to task"
3. Choose a task from the list
4. Enter tags separated by commas
5. Tags will be validated and added to the task

### Removing Tags from Existing Tasks
1. Run the application
2. Select option 12: "Remove tags from task"
3. Choose a task from the list
4. Select which tags to remove
5. Remaining tags will be preserved

## Validation Rules
- Tag names can contain: letters, numbers, spaces, hyphens, and underscores
- No duplicate tags allowed on the same task
- Empty tags are ignored
- Tags are case-sensitive

## Data Persistence
- Tags are stored as part of the task object in todos.json
- All tag operations are immediately persisted to the JSON file
- Backward compatible with existing data structure