# Phase-1 Todo – In-Memory Python CLI Application Constitution

## Core Principles

### Spec-Driven Development (SDD)
Spec-Driven Development (spec → plan → tasks → implementation). Zero boilerplate thinking (Claude generates code from specs). All features traceable to written specs.

### Simplicity First
Simplicity first, extensibility later. Deterministic behavior (no randomness, no hidden state). Start simple, YAGNI principles. Minimal viable implementation for each feature.

### Human-Readable CLI UX
Human-readable CLI UX. Clean, modular Python code (single responsibility). Console application (no web, no GUI) with intuitive command structure and clear feedback.

### In-Memory Storage Constraint
In-memory storage only (no database, no files). Python 3.13+ required. No external frameworks (standard library only) to maintain simplicity and determinism.

### Quality Standards
Clean, modular Python code (single responsibility). Predictable CLI commands and outputs. All features traceable to written specs with clear task lifecycle (create → update → complete → delete).

### Extensibility Ready
Codebase is spec-compliant and readable. Ready to evolve into Phase-2 (DB / API) without rewrite. Small, testable changes with precise code references.

## Quality Standards
- All features traceable to written specs
- Clean, modular Python code (single responsibility)
- Predictable CLI commands and outputs
- Clear task lifecycle (create → update → complete → delete)

## Constraints
- In-memory storage only (no database, no files)
- Python 3.13+
- Console application (no web, no GUI)
- No external frameworks (standard library only)
- Include uv package manager

## Governance

All development must follow the spec-driven approach: spec → plan → tasks → implementation. Code changes require traceability to written specifications. Quality standards must be maintained with clean, modular Python code. The constitution supersedes all other practices and any amendments require documentation and approval.

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30
