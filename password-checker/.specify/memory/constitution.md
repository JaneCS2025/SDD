<!--
Sync Impact Report
Version: unversioned scaffold -> 1.0.0
Modified principles: scaffold placeholders -> five initial principles
Added sections: Project Limits, Development and Review
Removed sections: none
Follow-up TODOs: none
Remove this report before committing the constitution.
-->

# Password Checker Constitution

## Core Principles

### I. Keep It Simple

Build only what the project needs now. Choose straightforward Python code over extra
layers, clever shortcuts, or features added for possible future use. A student should
be able to follow the steps.

### II. Python Standard Library Only

The program and its tests MUST use only Python and its standard library. Do not
require third-party packages, frameworks, or services.

### III. No Internet or File Access

The program MUST work offline. It MUST NOT make network connections or read, write,
or store program data in files. Keep data in memory while the program runs. Python
may load program and test code and standard-library modules from disk.

### IV. Test Every Rule

Every program rule MUST have at least one automated test that checks its expected
result. Tests MUST include passing and failing examples and boundary cases where
those apply. Use the Python standard library to run the tests. All tests MUST pass
before a change is complete.

### V. Names Students Can Read

Use clear, descriptive names for variables, functions, and classes that a Year 7
student can understand. Prefer familiar words and avoid unexplained abbreviations
and jargon. Keep explanations short and in plain English.

## Project Limits

- The no-file rule applies to the running program's data, not to source code,
  documentation, or test files needed to develop and run the project.
- Do not save or send a user's input; it stays in memory during the running program.

## Development and Review

- Describe each new or changed program rule and add or update its automated tests.
- Run the tests without internet access or program data files.
- Review each change for simple design, standard-library-only dependencies, offline
  and file-free program behavior, test coverage of rules, and student-readable names.

## Governance

This constitution takes precedence over other project guidance. To change it, propose
the wording and reason, obtain project owner approval, and update any affected work.
Review changes against these principles before accepting them.

Use semantic versioning: increase the major version for incompatible rule changes or
removals, the minor version for new or expanded rules, and the patch version for
clarifications that do not change the rules.

**Version**: 1.0.0 | **Ratified**: 2026-12-11 | **Last Amended**: 2026-12-11
