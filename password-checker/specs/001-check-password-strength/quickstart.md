# Quickstart: Student Password Checker

These commands are for after implementation, from the `password-checker` project
directory. Python 3 is required; no packages or internet connection are needed.

## Run the tests

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

All tests must pass. They cover the rating rules, boundaries, and hidden-input
failure behavior.

## Try the terminal checker

Run this in an interactive terminal that can hide input:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 src/password_checker.py
```

The characters typed at the prompt must not be shown. Try one example per run:

| Example input | Expected rating |
|--------------|-----------------|
| `short` | weak |
| `Password12!x` | weak |
| `abcdefgh` | medium |
| `Abcdefgh12!x` | strong |

Use example passwords, not real passwords. On a terminal where input cannot be
hidden, the program must show an error and stop without accepting input. See the
[contract](./contracts/password-checker.md) for the full interface.
