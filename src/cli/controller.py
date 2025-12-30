"""
CLI Controller for the Todo CLI application.

This module handles user input/output and connects CLI commands to the TodoManager.
"""

from typing import Optional
from src.services.todo_manager import TodoManager


class CLIController:
    """Handles CLI interface and user interactions."""

    def __init__(self):
        """Initialize the CLI controller with a TodoManager."""
        self.todo_manager = TodoManager()

    def display_welcome(self):
        """Display welcome message and available commands."""
        print("\n" + "="*50)
        print("Welcome to Todo CLI - Phase-1")
        print("="*50)
        print("Available commands:")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print("="*50)

    def get_user_choice(self) -> str:
        """
        Get user's menu choice.

        Returns:
            User's choice as a string
        """
        return input("\nEnter your choice (1-6): ").strip()

    def handle_add_todo(self):
        """Handle adding a new todo."""
        print("\n--- Add New Todo ---")
        title = input("Enter todo title: ").strip()

        if not title:
            print("Error: Title is required!")
            return

        description = input("Enter description (optional, press Enter to skip): ").strip()
        description = description if description else None

        try:
            todo_id = self.todo_manager.add_todo(title, description)
            print(f"Todo added successfully with ID: {todo_id}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_todos(self):
        """Handle viewing all todos."""
        print("\n--- All Todos ---")
        todos = self.todo_manager.list_todos()

        if not todos:
            print("No todos found.")
            return

        for todo in todos:
            status = "✔ Completed" if todo.completed else "✗ Pending"
            print(f"[{todo.id}] {todo.title} - {status}")
            if todo.description:
                print(f"    Description: {todo.description}")

    def handle_update_todo(self):
        """Handle updating a todo."""
        print("\n--- Update Todo ---")
        try:
            todo_id = int(input("Enter todo ID to update: "))
        except ValueError:
            print("Error: Please enter a valid number for todo ID.")
            return

        # Check if todo exists
        if not self.todo_manager.validate_todo_id(todo_id):
            print(f"Error: Todo with ID {todo_id} does not exist.")
            return

        title = input("Enter new title (or press Enter to keep current): ").strip()
        title = title if title else None

        description = input("Enter new description (or press Enter to keep current): ").strip()
        description = description if description else None

        try:
            success = self.todo_manager.update_todo(todo_id, title, description)
            if success:
                print("Todo updated successfully!")
            else:
                print("Error: Todo update failed.")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete_todo(self):
        """Handle deleting a todo."""
        print("\n--- Delete Todo ---")
        try:
            todo_id = int(input("Enter todo ID to delete: "))
        except ValueError:
            print("Error: Please enter a valid number for todo ID.")
            return

        # Check if todo exists
        if not self.todo_manager.validate_todo_id(todo_id):
            print(f"Error: Todo with ID {todo_id} does not exist.")
            return

        confirm = input(f"Are you sure you want to delete todo {todo_id}? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            success = self.todo_manager.delete_todo(todo_id)
            if success:
                print("Todo deleted successfully!")
            else:
                print("Error: Todo deletion failed.")
        else:
            print("Deletion cancelled.")

    def handle_toggle_completion(self):
        """Handle toggling todo completion status."""
        print("\n--- Toggle Completion Status ---")
        try:
            todo_id = int(input("Enter todo ID to toggle: "))
        except ValueError:
            print("Error: Please enter a valid number for todo ID.")
            return

        # Check if todo exists
        if not self.todo_manager.validate_todo_id(todo_id):
            print(f"Error: Todo with ID {todo_id} does not exist.")
            return

        # Get current status to show to user
        todo = self.todo_manager.get_todo(todo_id)
        current_status = "completed" if todo.completed else "pending"
        new_status = "pending" if todo.completed else "completed"

        success = self.todo_manager.toggle_completion(todo_id)
        if success:
            print(f"Todo status changed from {current_status} to {new_status}!")
        else:
            print("Error: Failed to update todo status.")

    def handle_exit(self):
        """Handle application exit."""
        print("\nThank you for using Todo CLI - Phase-1!")
        print("Goodbye!")
        return True  # Indicate exit

    def run(self):
        """Main CLI loop."""
        while True:
            self.display_welcome()
            choice = self.get_user_choice()

            if choice == '1':
                self.handle_add_todo()
            elif choice == '2':
                self.handle_view_todos()
            elif choice == '3':
                self.handle_update_todo()
            elif choice == '4':
                self.handle_delete_todo()
            elif choice == '5':
                self.handle_toggle_completion()
            elif choice == '6':
                if self.handle_exit():
                    break
            else:
                print("Invalid choice. Please enter a number between 1-6.")

            input("\nPress Enter to continue...")