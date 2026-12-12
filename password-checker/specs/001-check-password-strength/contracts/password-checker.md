# Contract: Password Checker

## Function

`check_password(password: str) -> str` accepts the password as entered and returns
exactly `"weak"`, `"medium"`, or `"strong"` according to the
[data model](../data-model.md). It does not prompt, print, access program data
files, or use the network. The caller supplies a string; other input types are
outside this contract.

## Terminal

- Running `python3 src/password_checker.py` prompts once for a password without
  showing typed characters, then displays its rating as text.
- If input cannot be hidden, it displays an error and exits without accepting a
  password. It must not fall back to visible typing.
- If input ends or is interrupted, it exits with an error and does not print the
  password or a success-shaped rating.
- It does not save or send the password or read or write program data files.
