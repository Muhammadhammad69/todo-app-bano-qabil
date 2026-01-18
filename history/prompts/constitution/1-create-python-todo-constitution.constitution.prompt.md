---
id: 1
title: "Create Python Todo Constitution"
stage: "constitution"
date_iso: "2026-01-17"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "none"
branch: "001-todo-app"
user: "user"
command: "sp.constitution"
labels: ["constitution", "governance", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
---

# Prompt History Record: Create Python Todo Constitution

## Original Prompt
```
You are a Spec-Kit-Plus Architect and Governance Expert.

Write the **CONSTITUTION / RULES & GOVERNANCE** for a
**Console-Based Python Todo Application** project
managed via Spec-Kit-Plus.

────────────────────────────────────────
1️⃣ REPOSITORY STRUCTURE
────────────────────────────────────────
- Root Level (Spec-Kit-Plus workspace):
    - specs/
    - history/
    - adr/
    - prompt-history/
- Application Code Directory:
    - All code must live inside: todo-app/
    - No application code at root level
- Root level is strictly for Spec-Kit-Plus intelligence and governance artifacts

────────────────────────────────────────
2️⃣ PROJECT SETUP RULES
────────────────────────────────────────
- Python project MUST be initialized using uv inside todo-app/
- Virtual environment must be managed via uv
- main.py or entry script must live inside todo-app/
- Project must run from terminal / console

────────────────────────────────────────
3️⃣ TASK & GIT GOVERNANCE
────────────────────────────────────────
- Each feature / functionality = one atomic task
- Every task MUST result in exactly ONE Git commit
- Commit messages MUST be descriptive and follow:
    - "chore: ..." for setup/maintenance
    - "feat: ..." for features
    - "fix: ..." for bug fixes
- Tasks should never combine unrelated changes
- Git history = official project intelligence

────────────────────────────────────────
4️⃣ SPEC-KIT-PLUS GOVERNANCE
────────────────────────────────────────
- specs/ contains all formal specifications
- history/ records plan & execution steps
- adr/ contains architectural decision records
- prompt-history/ tracks AI prompts & outputs
- Spec-Kit-Plus must remain active at root level only
- All AI planning, tasking, and implementation references must respect this structure

────────────────────────────────────────
5️⃣ CODING STANDARDS
────────────────────────────────────────
- Use functions for modularity
- Use clear variable names (e.g., task_id, task_title)
- Error handling with try/except
- JSON persistence with proper file handling
- Keep CLI menu simple, readable, beginner-friendly
- Follow PEP8 Python style guide for formatting
- Each module or function should have clear purpose

────────────────────────────────────────
6️⃣ DATA PERSISTENCE & ANALYTICS
────────────────────────────────────────
- todos.json stores all task data
- Load todos on application startup
- Save todos after every change
- Calculate and store simple analytics:
    - Total todos
    - Completed tasks
    - Pending tasks
    - Completion percentage

────────────────────────────────────────
7️⃣ EDUCATIONAL / LEARNING RULES
────────────────────────────────────────
- Every step should be incremental and educational
- Beginner-friendly concepts must be explained in comments if possible
- Introduce new Python concepts gradually (variables → loops → functions → JSON)
- Tasks should build confidence and clarity in Python

────────────────────────────────────────
OUTPUT EXPECTATION
────────────────────────────────────────
- A full governance "constitution" for the project
- Rules, directory structure, tasking & commit policy, coding standards
- No actual implementation code
- Must ensure clean Spec-Kit-Plus integration
```

## Response Summary
Created a comprehensive constitution for the Console-Based Python Todo Application project that incorporates all specified requirements. The constitution includes:

- Core principles covering repository structure, Python project setup, atomic task governance, modularity, error handling, and educational approach
- Coding standards following PEP8 guidelines
- Data persistence rules using JSON storage
- Development workflow aligned with Spec-Kit-Plus
- Governance procedures for amendments and compliance

The constitution was written to the file `.specify/memory/constitution.md` and establishes the foundational governance for the project.

## Outcome
Successfully created a project constitution that captures all governance requirements and establishes clear principles for the development of the console-based Python todo application.