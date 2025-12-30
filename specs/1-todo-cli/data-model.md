# Data Model: Todo CLI – Phase-1

**Feature**: 1-todo-cli
**Date**: 2025-12-30
**Spec**: specs/1-todo-cli/spec.md

## Entities

### Todo
**Description**: Represents a task with an auto-generated numeric ID, title (required), description (optional), and completion status (pending/completed)

**Fields**:
- `id`: integer (required, auto-generated, unique)
- `title`: string (required, non-empty)
- `description`: string (optional, can be empty)
- `completed`: boolean (required, default: false)
- `created_at`: timestamp (optional, for future enhancement)

**Validation Rules**:
- Title must not be empty or null
- ID must be unique within the system
- ID must be a positive integer

**State Transitions**:
- `pending` → `completed` (when marked complete)
- `completed` → `pending` (when marked incomplete)

### TodoList
**Description**: Collection of todos that persists in memory during the runtime session

**Fields**:
- `todos`: dictionary mapping ID to Todo objects
- `next_id`: integer (auto-incrementing counter for new IDs)

**Operations**:
- Add todo (with auto-generated ID)
- Get todo by ID
- Update todo by ID
- Delete todo by ID
- List all todos
- Mark todo complete/incomplete by ID

## Relationships
- TodoList contains multiple Todo entities
- Each Todo has a unique ID within the TodoList