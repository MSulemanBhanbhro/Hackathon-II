# Quickstart: Todo CLI – Phase-1

**Feature**: 1-todo-cli
**Date**: 2025-12-30
**Plan**: specs/1-todo-cli/plan.md

## Getting Started

This guide helps you understand and run the Todo CLI application.

### Prerequisites
- Python 3.13+ installed
- No external dependencies required (uses standard library only)

### Project Structure
```
src/
├── models/
│   └── todo.py          # Todo entity and TodoList
├── services/
│   └── todo_manager.py  # TodoManager business logic
└── cli/
    └── controller.py    # CLI interface and menu system

todo_cli.py              # Main entry point
```

### Running the Application
1. Navigate to the project root directory
2. Run: `python todo_cli.py`
3. The menu-based interface will start, allowing you to:
   - Add new todos
   - View all todos
   - Update existing todos
   - Delete todos
   - Mark todos as complete/incomplete

### Key Components
- **Todo Model**: Represents individual todo items with ID, title, description, and completion status
- **TodoManager Service**: Handles all business logic for todo operations
- **CLI Controller**: Manages user interface and input/output operations
- **Main Entry Point**: Coordinates the application flow

### Development
To extend functionality:
1. Add new methods to TodoManager for business logic
2. Update CLI controller to handle new user interactions
3. Follow the same architectural pattern for consistency