"""
TodoManager service for the Todo CLI application.

This module provides the business logic for todo operations.
"""

from typing import List, Optional
from src.models.todo import Todo, TodoList


class TodoManager:
    """Manages todo operations and business logic."""

    def __init__(self):
        """Initialize the TodoManager with a TodoList."""
        self.todo_list = TodoList()

    def add_todo(self, title: str, description: Optional[str] = None) -> int:
        """
        Add a new todo.

        Args:
            title: Title of the todo (required)
            description: Optional description of the todo

        Returns:
            ID of the newly created todo

        Raises:
            ValueError: If title is empty or None
        """
        if not title:
            raise ValueError("Title is required and cannot be empty")

        return self.todo_list.add_todo(title, description)

    def list_todos(self) -> List[Todo]:
        """
        Get all todos.

        Returns:
            List of all todos
        """
        return self.todo_list.list_todos()

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Get a todo by ID.

        Args:
            todo_id: ID of the todo to retrieve

        Returns:
            Todo object if found, None otherwise
        """
        return self.todo_list.get_todo(todo_id)

    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a todo's title and/or description.

        Args:
            todo_id: ID of the todo to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if update was successful, False if todo doesn't exist

        Raises:
            ValueError: If title is empty
        """
        if title is not None and not title:
            raise ValueError("Title cannot be empty")

        return self.todo_list.update_todo(todo_id, title, description)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: ID of the todo to delete

        Returns:
            True if deletion was successful, False if todo doesn't exist
        """
        return self.todo_list.delete_todo(todo_id)

    def toggle_completion(self, todo_id: int, completed: Optional[bool] = None) -> bool:
        """
        Toggle the completion status of a todo.

        Args:
            todo_id: ID of the todo to update
            completed: New completion status (optional, if None toggle current status)

        Returns:
            True if update was successful, False if todo doesn't exist
        """
        return self.todo_list.toggle_completion(todo_id, completed)

    def validate_todo_id(self, todo_id: int) -> bool:
        """
        Validate if a todo ID exists.

        Args:
            todo_id: ID to validate

        Returns:
            True if the todo exists, False otherwise
        """
        return self.todo_list.get_todo(todo_id) is not None