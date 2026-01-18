<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.0.0 (initial constitution)
Modified principles: None (new constitution)
Added sections: All sections added for initial constitution
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->

# Console-Based Python Todo Application Constitution

## Core Principles

### I. Repository Structure
All application code must reside inside the todo-app/ directory; root level is reserved for Spec-Kit-Plus governance artifacts only. This ensures clear separation between project intelligence and application code.

### II. Python Project Setup
Python projects must be initialized using uv inside todo-app/ directory with virtual environment management via uv. Applications must run from terminal/console environment to maintain simplicity and accessibility.

### III. Atomic Task Governance
Each feature/functionality must correspond to exactly one atomic task resulting in a single Git commit. Commit messages must follow conventional format: "chore: ..." for maintenance, "feat: ..." for features, "fix: ..." for bug fixes. Unrelated changes must never be combined in a single task.

### IV. Modularity Through Functions
Code must be organized using functions for modularity with clear variable names (e.g., task_id, task_title). This promotes maintainability, readability, and follows Python best practices for beginners.

### V. Error Handling and Data Persistence
All file operations and user inputs must include proper error handling with try/except blocks. JSON persistence must use proper file handling with data saved after every change to prevent data loss.

### VI. Educational Approach
Every implementation step must be incremental and educational with beginner-friendly concepts introduced gradually (variables → loops → functions → JSON). Code should include explanatory comments where beneficial for learning.

## Coding Standards
All code must follow PEP8 Python style guide with simple, readable CLI menus designed for beginner-friendliness. Each module or function must serve a clear, singular purpose to promote understanding and maintainability.

## Data Persistence & Analytics
Application must use todos.json as the sole data store for all task information. Todos must be loaded on application startup and saved after every modification. Simple analytics must be calculated and stored: total todos, completed tasks, pending tasks, and completion percentage.

## Development Workflow
All AI planning, tasking, and implementation must respect the Spec-Kit-Plus structure with specs/ containing formal specifications, history/ recording plan execution steps, adr/ storing architectural decision records, and prompt-history/ tracking AI interactions. Git history serves as the official project intelligence.

## Governance
This constitution supersedes all other practices and development guidelines. Any amendments require formal documentation, approval process, and migration plan. All tasks and implementations must verify compliance with these principles. Version control must follow semantic versioning, and all code reviews must validate adherence to these standards.

**Version**: 1.0.0 | **Ratified**: 2026-01-17 | **Last Amended**: 2026-01-17
