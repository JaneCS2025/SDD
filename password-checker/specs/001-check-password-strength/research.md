# Research: Student Password Checker

## Rating rules

**Decision**: Check length and the case-insensitive `password` substring first.
Only if neither weak rule matches, check the strong requirements; otherwise return
medium. Use Python's Unicode-aware character checks, count Python string code
points for length, and retain whitespace exactly as entered. A capital or
lowercase character must also be a letter. Treat a Unicode numeric character as a
number; a symbol is neither a letter, a number, nor whitespace.

**Rationale**: This preserves weak-rule priority, includes non-English letters
and numbers, and gives deterministic behavior for boundaries and symbols.

**Alternatives considered**: ASCII-only matching would contradict the spec's
non-English assumption. Checking the strong rule first would misclassify inputs
that also contain `password`.

## Hidden terminal input

**Decision**: Use standard-library `getpass.getpass` with
`warnings.catch_warnings()` and convert `getpass.GetPassWarning` into an exception
for the duration of the prompt. Catch that specific warning, report a clear error,
and stop without reading a visible password. Handle input interruption or end of
input as an error without printing the password. Keep terminal restoration errors
visible rather than treating them as successful checks.

**Rationale**: The standard-library fallback emits `GetPassWarning` before
reading visibly. Turning that warning into an exception stops the fallback before
it reads input, while `getpass` handles normal terminal echo restoration.

**Alternatives considered**: Plain `input()` exposes the password. Allowing
`getpass`'s normal warning-and-fallback behavior also permits visible input and
contradicts the clarified requirement.

## Tests

**Decision**: Use `unittest` for classification cases and for terminal behavior,
including hidden-input failure. Use mocks for targeted failure paths and verify
real hidden input in an interactive terminal; use a pseudo-terminal integration
test where supported.

**Rationale**: Standard-library tools satisfy the project constraints while
testing both the pure function and the user-facing privacy rule.

**Alternatives considered**: Third-party test tools are outside the constitution;
testing only the pure function would miss the terminal privacy requirement.
