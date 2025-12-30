# Todo API Contract: Todo CLI – Phase-1

**Feature**: 1-todo-cli
**Date**: 2025-12-30
**Plan**: specs/1-todo-cli/plan.md

## Todo Management API

### Core Operations

#### Add Todo
- **Method**: `add_todo(title: str, description: str = None) -> int`
- **Input**:
  - `title` (required): string, non-empty
  - `description` (optional): string
- **Output**: integer ID of the created todo
- **Behavior**: Creates a new todo with auto-generated ID and pending status
- **Validation**: Title must not be empty
- **Error Cases**: Raises exception if title is empty

#### Get Todo by ID
- **Method**: `get_todo(todo_id: int) -> Todo`
- **Input**: `todo_id` (required): integer ID
- **Output**: Todo object with all properties
- **Behavior**: Returns the todo with the specified ID
- **Error Cases**: Raises exception if ID doesn't exist

#### List All Todos
- **Method**: `list_todos() -> List[Todo]`
- **Input**: None
- **Output**: List of all todos
- **Behavior**: Returns all todos in the system
- **Error Cases**: None

#### Update Todo
- **Method**: `update_todo(todo_id: int, title: str = None, description: str = None) -> bool`
- **Input**:
  - `todo_id` (required): integer ID
  - `title` (optional): string to update
  - `description` (optional): string to update
- **Output**: boolean indicating success
- **Behavior**: Updates specified fields of the todo
- **Error Cases**: Raises exception if ID doesn't exist

#### Delete Todo
- **Method**: `delete_todo(todo_id: int) -> bool`
- **Input**: `todo_id` (required): integer ID
- **Output**: boolean indicating success
- **Behavior**: Removes the todo from the system
- **Error Cases**: Raises exception if ID doesn't exist

#### Mark Todo Complete/Incomplete
- **Method**: `mark_complete(todo_id: int, completed: bool = True) -> bool`
- **Input**:
  - `todo_id` (required): integer ID
  - `completed` (optional): boolean, default True
- **Output**: boolean indicating success
- **Behavior**: Sets the completion status of the todo
- **Error Cases**: Raises exception if ID doesn't exist

### Todo Entity Contract

#### Properties
- `id`: integer, unique, auto-generated
- `title`: string, required, non-empty
- `description`: string, optional
- `completed`: boolean, required, default False
- `created_at`: timestamp, optional

#### Validation Rules
- ID must be positive integer
- Title must not be empty or None
- ID must be unique within the system