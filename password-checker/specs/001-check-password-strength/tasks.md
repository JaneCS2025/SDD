---
description: "Implementation tasks for the student password checker"
---

# Tasks: Student Password Checker

**Input**: [spec.md](./spec.md), [plan.md](./plan.md), [research.md](./research.md),
[data-model.md](./data-model.md), [contract](./contracts/password-checker.md),
and [quickstart.md](./quickstart.md)

**Tests**: Required by the specification and constitution. Write the tests before
the corresponding implementation.

## Phase 1: Setup

- [X] T001 Create or update `.gitignore` in the project root to ignore Python bytecode, virtual environments, and build artifacts.

## Phase 2: Foundational

No separate foundation is needed for this single-file project.

## Phase 3: User Story 1 - Check a Password (Priority: P1)

**Goal**: Check one password in a terminal and show its rating without displaying,
saving, or sending the password.

**Independent Test**: Check weak, medium, and strong examples; verify hidden typing
and that unavailable hidden input produces an error without accepting input.

### Tests for User Story 1

- [X] T002 [US1] Create `tests/test_password_checker.py` with `unittest` cases for all ratings, lengths 0, 7, 8, 11, and 12, mixed-case and embedded `password`, weak-rule priority, each missing strong character type, whitespace, and Unicode letters and numbers; verify the new tests fail before implementation.
- [X] T003 [US1] Extend `tests/test_password_checker.py` with tests for the function contract and terminal behavior: correct result, no password output, hidden-input failure before visible input, end-of-input and interruption errors, and a real pseudo-terminal echo check where supported; verify these tests fail before implementation.

### Implementation for User Story 1

- [X] T004 [US1] Implement `check_password(password)` in `src/password_checker.py` using the password and rating rules in `specs/001-check-password-strength/data-model.md`, including Unicode-aware character checks and weak-rule priority; return only the three specified strings without input, output, network access, or program data files.
- [X] T005 [US1] Implement the single-run terminal entry point in `src/password_checker.py` using the hidden-input and fail-closed approach in `specs/001-check-password-strength/research.md` and the error and output contract in `specs/001-check-password-strength/contracts/password-checker.md`.

**Checkpoint**: The function and terminal flow meet the story and all rule tests
pass without third-party packages.

## Phase 4: Validation

- [X] T006 Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` from the project root and resolve failures in `src/password_checker.py` or `tests/test_password_checker.py`.
- [X] T007 Validate the interactive examples and hidden typing in `specs/001-check-password-strength/quickstart.md`, and review `src/password_checker.py` for offline operation, no program data files, and student-readable names.

## Dependencies & Execution Order

- Setup precedes the user story; there is no separate foundational work.
- T002 and T003 precede T004 and T005. T004 precedes T005. Validation follows both.
- There is one user story and one shared source file and test file; no concurrent
  editing tasks are planned.

## Implementation Strategy

The MVP is User Story 1 in full: rating function, hidden-input terminal flow, and
tests. Complete the tasks in order, then run the automated and interactive checks.
