import json
import uuid
import re
from typing import Dict, List, Optional


# Global tasks list to store todos in memory
tasks = []


def load_tasks() -> List[Dict]:
    """Load tasks from the JSON persistence file."""
    try:
        with open('todos.json', 'r') as f:
            loaded_tasks = json.load(f)
        print(f"Loaded {len(loaded_tasks)} tasks from storage.")
        return loaded_tasks
    except FileNotFoundError:
        print("No existing tasks found. Starting with an empty list.")
        return []
    except json.JSONDecodeError:
        print("Error reading tasks file. Starting with an empty list.")
        return []


def save_tasks(tasks_to_save: List[Dict]) -> bool:
    """Save tasks to the JSON persistence file."""
    try:
        with open('todos.json', 'w') as f:
            json.dump(tasks_to_save, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving tasks: {e}")
        return False


# Define Task data structure using dictionary format
def create_task(title: str, description: str = "", priority: str = "medium", tags: List[str] = None) -> Dict:
    """
    Creates a new task with the provided details.

    Args:
        title: Required title of the task
        description: Optional description of the task
        priority: Priority level (default: "medium")
        tags: List of tags (default: [])

    Returns:
        Task object with assigned ID and completion status (False)
    """
    if tags is None:
        tags = []

    task = {
        "id": str(uuid.uuid4()),  # Unique identifier for each task
        "title": title.strip(),  # Required text title of the task
        "description": description.strip(),  # Optional detailed description of the task
        "completed": False,  # Boolean indicating completion status (default: False)
        "priority": priority.lower() if priority.lower() in ["high", "medium", "low"] else "medium",  # Priority level
        "tags": tags  # List of category labels/keywords associated with the task
    }
    return task


def generate_unique_id() -> str:
    """Generate a unique ID for tasks."""
    return str(uuid.uuid4())


def search_tasks(keyword: str) -> List[Dict]:
    """
    Finds tasks containing the keyword in their title or description.

    Args:
        keyword: Search term to match against task titles and descriptions

    Returns:
        List of Task objects matching the search
    """
    matching_tasks = []
    for task in tasks:
        if keyword.lower() in task['title'].lower() or keyword.lower() in task['description'].lower():
            matching_tasks.append(task)
    return matching_tasks


def filter_tasks(status: str = None, priority: str = None) -> List[Dict]:
    """
    Filters tasks based on completion status and/or priority.

    Args:
        status: "completed", "pending", or None
        priority: "high", "medium", "low", or None

    Returns:
        List of Task objects matching the filter criteria
    """
    filtered_tasks = []

    for task in tasks:
        # Check status filter
        if status is not None:
            if status == "completed" and not task["completed"]:
                continue
            elif status == "pending" and task["completed"]:
                continue

        # Check priority filter
        if priority is not None:
            if task["priority"] != priority:
                continue

        filtered_tasks.append(task)

    return filtered_tasks


def sort_tasks(sort_by: str) -> List[Dict]:
    """
    Sorts tasks by specified attribute.

    Args:
        sort_by: "priority" or "title"

    Returns:
        List of Task objects sorted accordingly
    """
    if sort_by == "priority":
        # Sort by priority (high > medium > low)
        priority_order = {"high": 0, "medium": 1, "low": 2}
        return sorted(tasks, key=lambda x: priority_order.get(x["priority"], 3))
    elif sort_by == "title":
        # Sort by title alphabetically
        return sorted(tasks, key=lambda x: x["title"].lower())
    else:
        return tasks


def get_analytics() -> Dict:
    """
    Calculates and returns task statistics.

    Returns:
        Analytics object with calculated statistics
    """
    total_todos = len(tasks)
    completed_todos = len([task for task in tasks if task["completed"]])
    pending_todos = total_todos - completed_todos
    completion_percentage = (completed_todos / total_todos) * 100 if total_todos > 0 else 0

    # Additional analytics
    priority_counts = {"high": 0, "medium": 0, "low": 0}
    for task in tasks:
        priority_counts[task["priority"]] += 1

    return {
        "total_todos": total_todos,
        "completed_todos": completed_todos,
        "pending_todos": pending_todos,
        "completion_percentage": completion_percentage,
        "priority_counts": priority_counts
    }


def display_menu():
    """Display the main menu with available options."""
    print("\n" + "="*50)
    print("           CONSOLE-BASED TODO APPLICATION")
    print("="*50)
    print("1.  Add a new task")
    print("2.  View all tasks")
    print("3.  Update a task")
    print("4.  Delete a task")
    print("5.  Mark task as complete/incomplete")
    print("6.  Search tasks")
    print("7.  Filter tasks")
    print("8.  Sort tasks")
    print("9.  View analytics")
    print("10. Add tags to task")
    print("11. Remove tags from task")
    print("12. Exit")
    print("-"*50)


def validate_task_title(title: str) -> bool:
    """Validate that the task title is not empty and meets length requirements."""
    if not title or not title.strip():
        return False
    if len(title.strip()) < 1:
        return False
    return True


def validate_priority(priority: str) -> bool:
    """Validate that the priority is one of the allowed values."""
    return priority.lower() in ["high", "medium", "low"]


def validate_tags(tags: List[str]) -> List[str]:
    """Validate and clean the tags list."""
    validated_tags = []
    for tag in tags:
        clean_tag = tag.strip()
        # Validate tag name: only letters, numbers, spaces, hyphens, and underscores
        if clean_tag and is_valid_tag_name(clean_tag) and clean_tag not in validated_tags:
            validated_tags.append(clean_tag)
    return validated_tags


def is_valid_tag_name(tag_name: str) -> bool:
    """
    Validate that the tag name contains only allowed characters.

    Args:
        tag_name: The tag name to validate

    Returns:
        True if the tag name is valid, False otherwise
    """
    # Tag names can contain: letters, numbers, spaces, hyphens, and underscores
    pattern = r'^[a-zA-Z0-9 _-]+$'
    return bool(re.match(pattern, tag_name))


def add_tags_to_task(task_id: str, new_tags: List[str]) -> bool:
    """
    Add tags to an existing task by ID.

    Args:
        task_id: The unique identifier of the task
        new_tags: List of tags to add to the task

    Returns:
        True if tags were successfully added, False otherwise
    """
    task = find_task_by_id(task_id)
    if not task:
        return False

    # Validate and clean the new tags
    validated_new_tags = validate_tags(new_tags)

    # Add only tags that are not already in the task
    current_tags = set(task["tags"])
    for tag in validated_new_tags:
        if tag not in current_tags:
            task["tags"].append(tag)

    return True


def remove_tags_from_task(task_id: str, tags_to_remove: List[str]) -> bool:
    """
    Remove specific tags from an existing task by ID.

    Args:
        task_id: The unique identifier of the task
        tags_to_remove: List of tags to remove from the task

    Returns:
        True if tags were successfully removed, False otherwise
    """
    task = find_task_by_id(task_id)
    if not task:
        return False

    # Remove specified tags from the task
    for tag in tags_to_remove:
        if tag in task["tags"]:
            task["tags"].remove(tag)

    return True


def find_task_by_id(task_id: str) -> Optional[Dict]:
    """
    Find a task by its ID.

    Args:
        task_id: The unique identifier of the task

    Returns:
        The task object if found, None otherwise
    """
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def get_user_input(prompt: str) -> str:
    """Get input from the user with a prompt."""
    return input(prompt).strip()


def get_int_input(prompt: str) -> int:
    """Get integer input from the user with a prompt."""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """Main application loop."""
    print("Welcome to the Console-Based Todo Application!")
    print("Loading tasks...")

    # Load existing tasks if available
    global tasks
    tasks = load_tasks()

    while True:
        display_menu()
        choice = get_int_input("Enter your choice (1-10): ")

        if choice == 1:
            # Add a new task
            title = get_user_input("Enter task title: ")
            if not validate_task_title(title):
                print("Task title cannot be empty!")
                continue

            description = get_user_input("Enter task description (optional): ")

            priority = get_user_input("Enter priority (high/medium/low) [default: medium]: ").lower()
            if not validate_priority(priority):
                priority = "medium"
                print("Invalid priority. Using default: 'medium'")

            tags_input = get_user_input("Enter tags separated by commas (optional): ")
            tags = validate_tags(tags_input.split(",")) if tags_input else []

            new_task = create_task(title, description, priority, tags)
            tasks.append(new_task)
            print(f"Task '{title}' added successfully with ID: {new_task['id'][:8]}...")

            # Save tasks after modification
            if save_tasks(tasks):
                print("Tasks saved successfully!")

        elif choice == 2:
            # View all tasks
            if not tasks:
                print("No tasks found.")
            else:
                print(f"\nAll Tasks ({len(tasks)} total):")
                print("-" * 80)
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else "○"
                    print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")
                    print(f"   Description: {task['description']}")
                    print(f"   Priority: {task['priority'].upper()}")
                    print(f"   Tags: {', '.join(task['tags']) if task['tags'] else 'None'}")
                    print("-" * 80)

        elif choice == 3:
            # Update a task
            if not tasks:
                print("No tasks found to update.")
            else:
                print("\nCurrent Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else "○"
                    print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")

                try:
                    task_index = get_int_input("Enter the task number to update: ") - 1
                    if 0 <= task_index < len(tasks):
                        task = tasks[task_index]
                        print(f"Updating task: {task['title']}")

                        new_title = get_user_input(f"Enter new title (current: '{task['title']}'): ")
                        if new_title:
                            if validate_task_title(new_title):
                                task['title'] = new_title.strip()
                            else:
                                print("Invalid title. Title not updated.")
                                continue

                        new_description = get_user_input(f"Enter new description (current: '{task['description']}'): ")
                        if new_description != task['description']:
                            task['description'] = new_description.strip()

                        print(f"Task updated successfully!")

                        # Save tasks after modification
                        if save_tasks(tasks):
                            print("Tasks saved successfully!")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Invalid input!")

        elif choice == 4:
            # Delete a task
            if not tasks:
                print("No tasks found to delete.")
            else:
                print("\nCurrent Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else "○"
                    print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")

                try:
                    task_index = get_int_input("Enter the task number to delete: ") - 1
                    if 0 <= task_index < len(tasks):
                        deleted_task = tasks.pop(task_index)
                        print(f"Task '{deleted_task['title']}' deleted successfully!")

                        # Save tasks after modification
                        if save_tasks(tasks):
                            print("Tasks saved successfully!")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Invalid input!")

        elif choice == 5:
            # Mark task as complete/incomplete
            if not tasks:
                print("No tasks found to update.")
            else:
                print("\nCurrent Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else "○"
                    print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")

                try:
                    task_index = get_int_input("Enter the task number to toggle completion: ") - 1
                    if 0 <= task_index < len(tasks):
                        task = tasks[task_index]
                        task['completed'] = not task['completed']
                        status = "completed" if task['completed'] else "incomplete"
                        print(f"Task '{task['title']}' marked as {status}!")

                        # Save tasks after modification
                        if save_tasks(tasks):
                            print("Tasks saved successfully!")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Invalid input!")

        elif choice == 6:
            # Search tasks
            if not tasks:
                print("No tasks found to search.")
            else:
                keyword = get_user_input("Enter keyword to search in task titles: ").lower()
                if not keyword:
                    print("Keyword cannot be empty!")
                    continue

                matching_tasks = []
                for task in tasks:
                    if keyword in task['title'].lower() or keyword in task['description'].lower():
                        matching_tasks.append(task)

                if matching_tasks:
                    print(f"\nFound {len(matching_tasks)} task(s) matching '{keyword}':")
                    print("-" * 80)
                    for i, task in enumerate(matching_tasks, 1):
                        status = "✓" if task["completed"] else "○"
                        print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")
                        print(f"   Description: {task['description']}")
                        print(f"   Priority: {task['priority'].upper()}")
                        print(f"   Tags: {', '.join(task['tags']) if task['tags'] else 'None'}")
                        print("-" * 80)
                else:
                    print(f"No tasks found matching '{keyword}'.")

        elif choice == 7:
            # Filter tasks
            if not tasks:
                print("No tasks found to filter.")
            else:
                print("Filter by:")
                print("1. Status (completed/pending)")
                print("2. Priority (high/medium/low)")
                filter_choice = get_int_input("Enter filter type (1-2): ")

                filtered_tasks = []

                if filter_choice == 1:
                    status = get_user_input("Enter status to filter by (completed/pending): ").lower()
                    if status == "completed":
                        filtered_tasks = [task for task in tasks if task["completed"]]
                    elif status == "pending":
                        filtered_tasks = [task for task in tasks if not task["completed"]]
                    else:
                        print("Invalid status! Use 'completed' or 'pending'.")
                        continue

                elif filter_choice == 2:
                    priority = get_user_input("Enter priority to filter by (high/medium/low): ").lower()
                    if priority in ["high", "medium", "low"]:
                        filtered_tasks = [task for task in tasks if task["priority"] == priority]
                    else:
                        print("Invalid priority! Use 'high', 'medium', or 'low'.")
                        continue
                else:
                    print("Invalid filter choice!")
                    continue

                if filtered_tasks:
                    print(f"\nFiltered tasks ({len(filtered_tasks)} total):")
                    print("-" * 80)
                    for i, task in enumerate(filtered_tasks, 1):
                        status = "✓" if task["completed"] else "○"
                        print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")
                        print(f"   Description: {task['description']}")
                        print(f"   Priority: {task['priority'].upper()}")
                        print(f"   Tags: {', '.join(task['tags']) if task['tags'] else 'None'}")
                        print("-" * 80)
                else:
                    print("No tasks match the filter criteria.")

        elif choice == 8:
            # Sort tasks
            if not tasks:
                print("No tasks found to sort.")
            else:
                print("Sort by:")
                print("1. Priority (high to low)")
                print("2. Title (alphabetically)")
                sort_choice = get_int_input("Enter sort type (1-2): ")

                if sort_choice == 1:
                    # Sort by priority (high > medium > low)
                    priority_order = {"high": 0, "medium": 1, "low": 2}
                    sorted_tasks = sorted(tasks, key=lambda x: priority_order.get(x["priority"], 3))
                elif sort_choice == 2:
                    # Sort by title alphabetically
                    sorted_tasks = sorted(tasks, key=lambda x: x["title"].lower())
                else:
                    print("Invalid sort choice!")
                    continue

                if sorted_tasks:
                    print(f"\nSorted tasks ({len(sorted_tasks)} total):")
                    print("-" * 80)
                    for i, task in enumerate(sorted_tasks, 1):
                        status = "✓" if task["completed"] else "○"
                        print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")
                        print(f"   Description: {task['description']}")
                        print(f"   Priority: {task['priority'].upper()}")
                        print(f"   Tags: {', '.join(task['tags']) if task['tags'] else 'None'}")
                        print("-" * 80)

        elif choice == 9:
            # View analytics
            if not tasks:
                print("No tasks available for analytics.")
            else:
                # Calculate analytics
                total_todos = len(tasks)
                completed_todos = len([task for task in tasks if task["completed"]])
                pending_todos = total_todos - completed_todos
                completion_percentage = (completed_todos / total_todos) * 100 if total_todos > 0 else 0

                # Additional analytics
                priority_counts = {"high": 0, "medium": 0, "low": 0}
                for task in tasks:
                    priority_counts[task["priority"]] += 1

                print("\n" + "="*40)
                print("           ANALYTICS & STATISTICS")
                print("="*40)
                print(f"Total Tasks: {total_todos}")
                print(f"Completed Tasks: {completed_todos}")
                print(f"Pending Tasks: {pending_todos}")
                print(f"Completion Rate: {completion_percentage:.2f}%")
                print("-" * 40)
                print("Tasks by Priority:")
                print(f"  High Priority: {priority_counts['high']}")
                print(f"  Medium Priority: {priority_counts['medium']}")
                print(f"  Low Priority: {priority_counts['low']}")
                print("="*40)

       

        elif choice == 10:
            # Add tags to task
            if not tasks:
                print("No tasks found to add tags to.")
            else:
                print("\nCurrent Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else "○"
                    print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")

                try:
                    task_index = get_int_input("Enter the task number to add tags to: ") - 1
                    if 0 <= task_index < len(tasks):
                        task = tasks[task_index]
                        print(f"Selected task: {task['title']}")

                        tags_input = get_user_input("Enter tags to add (separated by commas): ")
                        if tags_input.strip():
                            new_tags = [tag.strip() for tag in tags_input.split(",")]

                            # Attempt to add tags to the task
                            success = add_tags_to_task(task["id"], new_tags)

                            if success:
                                print(f"Tags added successfully to task: {task['title']}")
                                print(f"Updated tags: {', '.join(task['tags']) if task['tags'] else 'None'}")

                                # Save tasks after modification
                                if save_tasks(tasks):
                                    print("Tasks saved successfully!")
                            else:
                                print("Failed to add tags to the task.")
                        else:
                            print("No tags provided.")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Invalid input!")

        elif choice == 11:
            # Remove tags from task
            if not tasks:
                print("No tasks found to remove tags from.")
            else:
                print("\nCurrent Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else "○"
                    print(f"{i}. [{status}] {task['title']} (ID: {task['id'][:8]}...)")

                try:
                    task_index = get_int_input("Enter the task number to remove tags from: ") - 1
                    if 0 <= task_index < len(tasks):
                        task = tasks[task_index]
                        print(f"Selected task: {task['title']}")
                        print(f"Current tags: {', '.join(task['tags']) if task['tags'] else 'None'}")

                        if not task['tags']:
                            print("This task has no tags to remove.")
                            continue

                        tags_input = get_user_input("Enter tags to remove (separated by commas): ")
                        if tags_input.strip():
                            tags_to_remove = [tag.strip() for tag in tags_input.split(",")]

                            # Attempt to remove tags from the task
                            success = remove_tags_from_task(task["id"], tags_to_remove)

                            if success:
                                print(f"Tags removed successfully from task: {task['title']}")
                                print(f"Updated tags: {', '.join(task['tags']) if task['tags'] else 'None'}")

                                # Save tasks after modification
                                if save_tasks(tasks):
                                    print("Tasks saved successfully!")
                            else:
                                print("Failed to remove tags from the task.")
                        else:
                            print("No tags provided to remove.")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Invalid input!")

        elif choice == 12:
            # Exit
            print("Saving tasks and exiting...")
            if save_tasks(tasks):
                print("Tasks saved successfully!")
            print("Thank you for using the Todo Application!")
            break
        else:
            print(f"Choice {choice} is not implemented yet. Please select from 1-12.")


if __name__ == "__main__":
    main()
