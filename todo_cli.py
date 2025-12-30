#!/usr/bin/env python3
"""
Todo CLI Application - Phase-1

A command-line interface todo application with in-memory storage.
"""

from src.cli.controller import CLIController


def main():
    """Main entry point for the Todo CLI application."""
    controller = CLIController()
    controller.run()


if __name__ == "__main__":
    main()