# Research: Todo CLI – Phase-1

**Feature**: 1-todo-cli
**Date**: 2025-12-30
**Plan**: specs/1-todo-cli/plan.md

## Decision: Data Structure for Todo Storage
**Rationale**: Using dictionary (dict) for O(1) lookup by ID instead of list for better performance when accessing todos by ID
**Alternatives considered**:
- List of todos (O(n) lookup time)
- List with binary search (O(log n) but requires sorted data)
- Dictionary (hash map) with ID as key (O(1) lookup time)

## Decision: ID Generation Strategy
**Rationale**: Using incremental integer counter starting from 1 for simplicity and predictability
**Alternatives considered**:
- UUID strings (more complex, longer IDs)
- Random integers (potential for collisions)
- Incremental integers (simple, predictable, no collisions)

## Decision: CLI Interface Style
**Rationale**: Menu-based CLI chosen over command-line flags for beginner usability as specified in requirements
**Alternatives considered**:
- Command-line flags (e.g., `todo add --title "Task"`) - more complex for beginners
- Menu-based interface (interactive, clear options) - beginner-friendly as required
- Mixed approach (both flags and menu) - unnecessary complexity for Phase-1

## Decision: In-Memory Storage Only
**Rationale**: Following specification requirement for Phase-1 to focus on core functionality without persistence
**Alternatives considered**:
- File-based persistence (JSON/CSV) - would complicate Phase-1
- Database storage (SQLite) - would complicate Phase-1
- In-memory only - keeps Phase-1 focused as required

## Decision: Domain-Driven Design Architecture
**Rationale**: Following specified architecture with clear separation between Domain Model (Todo), Service Layer (TodoManager), and Interface Layer (CLI Controller)
**Alternatives considered**:
- Monolithic approach (all code in one file) - harder to maintain
- Domain-driven design with separation - cleaner, more maintainable as specified