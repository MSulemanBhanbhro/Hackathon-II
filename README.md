# Todo CLI - Phase-1

A command-line interface todo application with in-memory storage, built with Python 3.13+.

## Features

- **Add Todos**: Create new todos with titles and optional descriptions
- **View Todos**: List all todos with their ID and completion status
- **Update Todos**: Modify existing todo titles and descriptions
- **Delete Todos**: Remove todos by ID
- **Mark Complete/Incomplete**: Toggle completion status of todos

## Requirements

- Python 3.13+
- No external dependencies (uses standard library only)

## Installation

1. Clone or download the repository
2. Ensure Python 3.13+ is installed
3. Run the application directly with Python

## Usage

Run the application:

```bash
python todo_cli.py
```

The application will present a menu with the following options:

1. **Add Todo**: Create a new todo with a title and optional description
2. **View Todos**: Display all todos with their ID and status
3. **Update Todo**: Modify an existing todo by ID
4. **Delete Todo**: Remove a todo by ID
5. **Mark Complete/Incomplete**: Toggle the completion status of a todo
6. **Exit**: Quit the application

## Architecture

The application follows a clean architecture pattern:

- **Models** (`src/models/`): Contains the Todo entity and TodoList collection
- **Services** (`src/services/`): Contains business logic in TodoManager
- **CLI** (`src/cli/`): Contains user interface logic in CLIController

## Data Storage

Todos are stored in-memory using a dictionary for O(1) lookup by ID. Data persists only during the runtime session.

## Design Principles

- **Simplicity First**: Clean, modular code with single responsibility
- **Human-Readable CLI UX**: Clear menu-based interface with intuitive commands
- **In-Memory Storage**: Fast operations without persistence complexity
- **Extensibility Ready**: Architecture prepared for Phase-2 database integration

## File Structure

```
todo_cli.py              # Main entry point
src/
├── models/
│   └── todo.py          # Todo entity and TodoList
├── services/
│   └── todo_manager.py  # TodoManager business logic
└── cli/
    └── controller.py    # CLI interface and menu system
```