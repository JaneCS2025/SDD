# Feature Specification: Student Password Checker

**Feature Branch**: `main` (existing branch; no feature branch created)

**Created**: 2026-12-11

**Status**: Draft

**Input**: A student password checker that reports weak, medium, or strong using
the requested length, word, and character rules.

## Clarifications

### Session 2026-12-11

- Q: How should students enter a password and see its rating? → A: Use a terminal prompt and text result.
- Q: Should the password be visible while the student types it in the terminal? → A: Hide it.
- Q: What should happen if the terminal cannot hide the password while it is typed? → A: Stop and show an error.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Check a Password (Priority: P1)

As a student, I want to enter a password and see its strength so I can understand
how it matches the project's rules. I enter it at a terminal prompt and see the
rating as text.

**Why this priority**: This is the complete purpose of the checker.

**Independent Test**: Enter passwords covering each rating and compare each result
with the rules below.

**Acceptance Scenarios**:

1. **Given** a password shorter than 8 characters, **When** the student checks it,
   **Then** the result is weak.
2. **Given** a password containing `password` in any mix of capital and lowercase
   letters, **When** the student checks it, **Then** the result is weak, even if it
   also meets every strong rule.
3. **Given** a password of at least 12 characters with a capital letter, a
   lowercase letter, a number, and a symbol, and without `password`, **When** the
   student checks it, **Then** the result is strong.
4. **Given** a password that meets neither the weak nor strong rules, **When** the
   student checks it, **Then** the result is medium.
5. **Given** the password prompt, **When** the student types a password,
   **Then** the characters are not displayed.
6. **Given** a terminal that cannot hide typing, **When** the student starts a
   check, **Then** the checker shows an error and does not accept a password.

### Edge Cases

- An empty password is weak.
- A 7-character password is weak; an 8-character password without `password` is
  medium. An 11-character password without `password` is medium, even if it has
  all four character types.
- A 12-character password is strong only if it has all four character types and
  does not contain `password`.
- Spaces and other whitespace count toward length but do not count as symbols.
- `password` matches anywhere in the input, including within a longer word, and
  the match ignores letter case.
- If hidden input is unavailable, the checker stops without accepting a password
  and explains the problem.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The checker MUST accept a password and report exactly one rating:
  weak, medium, or strong. It MUST prompt for the password in the terminal and
  show the rating there as text. It MUST hide the password while the student types;
  if it cannot, it MUST show an error and stop without accepting the password.
- **FR-002**: A password with fewer than 8 characters MUST be rated weak.
- **FR-003**: A password containing `password` anywhere, ignoring letter case,
  MUST be rated weak.
- **FR-004**: A password not rated weak MUST be rated strong if it has at least
  12 characters and includes a capital letter, a lowercase letter, a number,
  and a symbol.
- **FR-005**: A symbol is a character that is not a letter, a number, or whitespace.
- **FR-006**: Any password not rated weak or strong MUST be rated medium.
- **FR-007**: The checker MUST work offline and MUST NOT read or write program data
  files, save the password, or send it elsewhere.
- **FR-008**: Each rating rule MUST have automated tests, including relevant
  passing, failing, and boundary examples.

### Key Entities

- **Password**: The text entered for checking; its characters determine the rating.
- **Rating**: Exactly one of weak, medium, or strong.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Every password in a test set covering all three ratings receives the
  expected single rating.
- **SC-002**: Test cases at lengths 0, 7, 8, 11, and 12 produce the rating required
  by the rules.
- **SC-003**: Test cases cover each missing strong character type, mixed-case
  `password`, and the overlap between weak and strong conditions.
- **SC-004**: Students can complete a check and see a rating without an internet
  connection or program data files.

## Assumptions

- Passwords are checked as entered, without trimming whitespace.
- The checker reports strength only; it does not create accounts, authenticate
  users, or guarantee that a password is safe.
- Letter and number characters include those beyond the English alphabet.
