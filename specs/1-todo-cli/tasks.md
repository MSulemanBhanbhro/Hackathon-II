---
description: "Task list for Todo CLI - Phase-1 implementation"
---

# Tasks: Todo CLI – Phase-1

**Input**: Design documents from `/specs/[###-feature-name]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No automated tests requested for Phase-1 (manual testing per feature)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize project with uv and Python 3.13+ in pyproject.toml
- [x] T002 Create project structure: src/, src/models/, src/services/, src/cli/
- [x] T003 [P] Create main entry point file todo_cli.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Define Todo domain model with id, title, description, completed in src/models/todo.py
- [x] T005 [P] Implement TodoList in-memory storage using dict in src/models/todo.py
- [x] T006 Implement deterministic ID generation in src/models/todo.py
- [x] T007 [P] Create TodoManager service skeleton in src/services/todo_manager.py
- [x] T008 [P] Create CLI controller skeleton in src/cli/controller.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view them with ID, title, and status

**Independent Test**: User can add a todo and view it in the list with correct ID and status

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement add_todo() method in src/services/todo_manager.py
- [x] T010 [P] [US1] Implement list_todos() method in src/services/todo_manager.py
- [x] T011 [US1] Implement add todo CLI command in src/cli/controller.py
- [x] T012 [US1] Implement view todos CLI command in src/cli/controller.py
- [x] T013 [US1] Connect CLI to TodoManager in src/cli/controller.py
- [x] T014 [US1] Add input validation for required title in src/services/todo_manager.py
- [x] T015 [US1] Format output display for todo list in src/cli/controller.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Delete Todos (Priority: P2)

**Goal**: Enable users to update or delete existing todos by ID

**Independent Test**: User can update or delete a todo by its ID

### Implementation for User Story 2

- [x] T016 [P] [US2] Implement update_todo() method in src/services/todo_manager.py
- [x] T017 [P] [US2] Implement delete_todo() method in src/services/todo_manager.py
- [x] T018 [US2] Implement update todo CLI command in src/cli/controller.py
- [x] T019 [US2] Implement delete todo CLI command in src/cli/controller.py
- [x] T020 [US2] Add ID validation for update/delete in src/services/todo_manager.py
- [x] T021 [US2] Connect update/delete CLI to TodoManager in src/cli/controller.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todos Complete/Incomplete (Priority: P3)

**Goal**: Enable users to toggle completion status of todos by ID

**Independent Test**: User can mark a todo as complete or incomplete by its ID

### Implementation for User Story 3

- [x] T022 [P] [US3] Implement toggle_completion() method in src/services/todo_manager.py
- [x] T023 [US3] Implement mark complete/incomplete CLI command in src/cli/controller.py
- [x] T024 [US3] Add ID validation for toggle in src/services/todo_manager.py
- [x] T025 [US3] Connect toggle CLI to TodoManager in src/cli/controller.py
- [x] T026 [US3] Update display to show completion status (✔/✗) in src/cli/controller.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T027 [P] Implement graceful error handling for invalid IDs in src/services/todo_manager.py
- [x] T028 [P] Add clear CLI messages for every action in src/cli/controller.py
- [x] T029 [P] Implement graceful handling of wrong input in src/cli/controller.py
- [x] T030 [P] Create menu-based CLI interface in src/cli/controller.py
- [x] T031 [P] Add exit handling in main application in todo_cli.py
- [x] T032 [P] Add status indicators in todo output display in src/cli/controller.py
- [x] T033 [P] Add graceful error messages for all operations in src/cli/controller.py
- [x] T034 [P] Verify all Phase-1 success criteria in todo_cli.py
- [x] T035 [P] Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all implementation tasks for User Story 1 together:
Task: "Implement add_todo() method in src/services/todo_manager.py"
Task: "Implement list_todos() method in src/services/todo_manager.py"
Task: "Implement add todo CLI command in src/cli/controller.py"
Task: "Implement view todos CLI command in src/cli/controller.py"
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence