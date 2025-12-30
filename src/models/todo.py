"""
Todo domain model for the Todo CLI application.

This module defines the Todo entity and TodoList collection with in-memory storage.
"""

from datetime import datetime
from typing import Dict, List, Optional


class Todo:
    """Represents a single todo item."""

    def __init__(self, id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a Todo item.

        Args:
            id: Unique identifier for the todo
            title: Title of the todo (required)
            description: Optional description of the todo
            completed: Completion status (default: False)
        """
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        self.id = id
        self.title = title.strip()
        self.description = description.strip() if description else None
        self.completed = completed
        self.created_at = datetime.now()

    def __str__(self) -> str:
        """String representation of the todo."""
        status = "✔" if self.completed else "✗"
        return f"[{self.id}] {self.title} - {status}"

    def to_dict(self) -> Dict:
        """Convert todo to dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }


class TodoList:
    """Collection of todos with in-memory storage."""

    def __init__(self):
        """Initialize an empty todo list with auto-incrementing ID counter."""
        self.todos: Dict[int, Todo] = {}
        self.next_id = 1

    def add_todo(self, title: str, description: Optional[str] = None) -> int:
        """
        Add a new todo to the list.

        Args:
            title: Title of the todo (required)
            description: Optional description of the todo

        Returns:
            ID of the newly created todo
        """
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        todo_id = self.next_id
        self.next_id += 1

        todo = Todo(id=todo_id, title=title, description=description)
        self.todos[todo_id] = todo

        return todo_id

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Get a todo by its ID.

        Args:
            todo_id: ID of the todo to retrieve

        Returns:
            Todo object if found, None otherwise
        """
        return self.todos.get(todo_id)

    def list_todos(self) -> List[Todo]:
        """
        Get all todos in the list.

        Returns:
            List of all todos
        """
        return list(self.todos.values())

    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a todo's title and/or description.

        Args:
            todo_id: ID of the todo to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if update was successful, False if todo doesn't exist
        """
        if todo_id not in self.todos:
            return False

        todo = self.todos[todo_id]

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            todo.title = title.strip()

        if description is not None:
            todo.description = description.strip() if description else None

        return True

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: ID of the todo to delete

        Returns:
            True if deletion was successful, False if todo doesn't exist
        """
        if todo_id not in self.todos:
            return False

        del self.todos[todo_id]
        return True

    def toggle_completion(self, todo_id: int, completed: Optional[bool] = None) -> bool:
        """
        Toggle the completion status of a todo.

        Args:
            todo_id: ID of the todo to update
            completed: New completion status (optional, if None toggle current status)

        Returns:
            True if update was successful, False if todo doesn't exist
        """
        if todo_id not in self.todos:
            return False

        if completed is None:
            # Toggle current status
            self.todos[todo_id].completed = not self.todos[todo_id].completed
        else:
            self.todos[todo_id].completed = completed

        return True