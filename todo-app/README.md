# Console-Based Todo Application

A simple and effective console-based todo application built in Python that helps you manage your daily tasks efficiently.

## Features

- **Add Tasks**: Create new tasks with titles, descriptions, priorities, and tags
- **View Tasks**: Display all your tasks with their status and details
- **Update Tasks**: Modify existing task titles and descriptions
- **Delete Tasks**: Remove unwanted tasks from your list
- **Mark Complete/Incomplete**: Track your progress by toggling task completion status
- **Search Tasks**: Find specific tasks by keyword in titles or descriptions
- **Filter Tasks**: Filter tasks by status (completed/pending) or priority (high/medium/low)
- **Sort Tasks**: Sort tasks by priority or alphabetically by title
- **Analytics**: View statistics about your tasks including completion rate and priority distribution
- **Data Persistence**: All tasks are saved to a JSON file and persist between sessions

## Requirements

- Python 3.9 or higher
- `uv` package manager (recommended)

## Installation

1. Clone or download this repository
2. Navigate to the `todo-app` directory
3. Install dependencies (if any) using `uv sync` or `pip install -r requirements.txt`

## Usage

Run the application with:
```bash
python main.py
```

or Run the application with uv :
```bash
uv run main.py
```

Or if installed as a package:
```bash
todo-app
```

## How to Use

1. Run the application
2. Select an option from the main menu by entering the corresponding number
3. Follow the prompts to interact with your tasks
4. Your tasks will be automatically saved to `todos.json` file

### Menu Options

- **1. Add a new task**: Create a new task with title, description, priority, and tags
- **2. View all tasks**: Display all tasks in your list
- **3. Update a task**: Modify the title or description of an existing task
- **4. Delete a task**: Remove a task from your list
- **5. Mark task as complete/incomplete**: Toggle the completion status of a task
- **6. Search tasks**: Find tasks containing a specific keyword
- **7. Filter tasks**: Show only tasks matching certain criteria
- **8. Sort tasks**: Arrange tasks by priority or title
- **9. View analytics**: See statistics about your tasks
- **10. Exit**: Save and quit the application

## Data Storage

All tasks are stored in a `todos.json` file in the application directory. The file is automatically created and managed by the application.

## License

This project is open source and available under the MIT License.