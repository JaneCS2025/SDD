# Data Model: Student Password Checker

## Password

- A Python `str`, examined exactly as entered; whitespace is not trimmed.
- Length is the number of Python string code points.
- Held in memory for the check; never saved or sent.
- An empty string is valid input and is rated weak.

## Rating

- Exactly one string: `"weak"`, `"medium"`, or `"strong"`.
- Weak takes priority if length is under 8 or `password` appears ignoring case.
- Otherwise strong requires length at least 12 and a capital letter, a lowercase
  letter, a Unicode numeric character, and a non-letter, non-number,
  non-whitespace symbol.
- Every remaining password is medium.

Each password is checked independently; there are no persistent entities or
state transitions.
