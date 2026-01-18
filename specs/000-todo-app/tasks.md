---
description: "Task list for Console-Based Python Todo Application implementation"
---

# Tasks: Console-Based Python Todo Application

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Application code**: All code goes in `todo-app/` directory
- **Entry point**: `todo-app/main.py`
- **Configuration**: `todo-app/pyproject.toml` (created by uv)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create `todo-app/` directory structure per implementation plan
- [X] T002 Initialize Python project using `uv` inside `todo-app/` directory
- [X] T003 [P] Create `main.py` entry point file in `todo-app/main.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Define Task data structure in `todo-app/main.py` using dictionary format
- [X] T005 Create global tasks list in `todo-app/main.py` to store todos in memory
- [X] T006 Implement unique ID generation mechanism in `todo-app/main.py`
- [X] T007 Create basic menu display function in `todo-app/main.py`
- [X] T008 Implement main application loop in `todo-app/main.py`
- [X] T009 Create user input handling functions in `todo-app/main.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and Manage Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks with titles and descriptions, view all tasks, update task details, mark tasks as complete, and delete unwanted tasks

**Independent Test**: Can be fully tested by adding a task, viewing the task list, updating a task, marking it complete, and deleting it. Delivers the essential value of task management.

### Implementation for User Story 1

- [X] T010 [US1] Implement Add Task functionality in `todo-app/main.py`
- [X] T011 [US1] Implement View Tasks functionality in `todo-app/main.py`
- [X] T012 [US1] Implement Update Task functionality in `todo-app/main.py`
- [X] T013 [US1] Implement Delete Task functionality in `todo-app/main.py`
- [X] T014 [US1] Implement Mark Complete functionality in `todo-app/main.py`
- [X] T015 [US1] Integrate menu options for all US1 features in `todo-app/main.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Enhanced Task Organization (Priority: P2)

**Goal**: Allow users to better organize their tasks by assigning priorities (high/medium/low), adding tags/categories (work, home, study), and being able to search, filter, and sort their tasks

**Independent Test**: Can be fully tested by adding tasks with priorities and tags, searching for specific tasks, filtering by status/priority, and sorting tasks by priority or alphabetically.

### Implementation for User Story 2

- [X] T016 [US2] Extend Task structure to include priority field in `todo-app/main.py`
- [X] T017 [US2] Extend Task structure to include tags field in `todo-app/main.py`
- [X] T018 [US2] Implement Search functionality by keyword in title in `todo-app/main.py`
- [X] T019 [US2] Implement Filter functionality by status in `todo-app/main.py`
- [X] T020 [US2] Implement Filter functionality by priority in `todo-app/main.py`
- [X] T021 [US2] Implement Sort functionality by priority in `todo-app/main.py`
- [X] T022 [US2] Implement Sort functionality by title alphabetically in `todo-app/main.py`
- [X] T023 [US2] Add menu options for US2 features in `todo-app/main.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Analytics and Statistics (Priority: P3)

**Goal**: Allow users to track their productivity by viewing statistics about their tasks, including total count, completed count, pending count, and completion percentage

**Independent Test**: Can be fully tested by creating various tasks, completing some, and viewing the analytics section to confirm accurate statistics.

### Implementation for User Story 3

- [X] T024 [US3] Implement total tasks counter in `todo-app/main.py`
- [X] T025 [US3] Implement completed tasks counter in `todo-app/main.py`
- [X] T026 [US3] Implement pending tasks counter in `todo-app/main.py`
- [X] T027 [US3] Implement completion percentage calculator in `todo-app/main.py`
- [X] T028 [US3] Create analytics display function in `todo-app/main.py`
- [X] T029 [US3] Add menu option for analytics in `todo-app/main.py`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Data Persistence (Cross-cutting concern)

**Goal**: Persist tasks to JSON file between application sessions

- [X] T030 Create `load_tasks()` function to read from `todos.json` in `todo-app/main.py`
- [X] T031 Create `save_tasks()` function to write to `todos.json` in `todo-app/main.py`
- [X] T032 Implement error handling for missing/corrupt JSON files in `todo-app/main.py`
- [X] T033 Integrate persistence with all task operations in `todo-app/main.py`

**Checkpoint**: Data is now persisted between application sessions

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T034 [P] Add input validation to all user input functions in `todo-app/main.py`
- [X] T035 [P] Improve error handling and user feedback messages in `todo-app/main.py`
- [X] T036 Add documentation comments to all functions in `todo-app/main.py`
- [X] T037 Code cleanup and refactoring of `todo-app/main.py`
- [X] T038 Run application to validate all features work together
- [X] T039 Update `todo-app/pyproject.toml` with proper metadata

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Persistence (Phase 6)**: Depends on all user stories being complete
- **Polish (Phase 7)**: Depends on all desired user stories and persistence being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks can run sequentially as they build on each other
- Once Foundational phase completes, all user stories can start sequentially
- All polish tasks marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all US1 implementations sequentially:
Task: "Implement Add Task functionality in todo-app/main.py"
Task: "Implement View Tasks functionality in todo-app/main.py"
Task: "Implement Update Task functionality in todo-app/main.py"
Task: "Implement Delete Task functionality in todo-app/main.py"
Task: "Implement Mark Complete functionality in todo-app/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add Persistence → Test all features → Deploy/Demo
6. Polish and refine → Final deploy
7. Each story adds value without breaking previous stories

### Sequential Team Strategy

With a single developer:

1. Complete Setup + Foundational
2. Complete User Story 1
3. Complete User Story 2
4. Complete User Story 3
5. Add Persistence
6. Polish and refine

---

## Notes

- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- All application code goes in the `todo-app/` directory
- The `main.py` file will contain all functionality for this simple application