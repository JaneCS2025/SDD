# Spec-Driven Development with Spec Kit

This repo shows how the [password-checker](password-checker/) project was built
step by step with [Spec Kit](https://github.com/github/spec-kit) and GitHub
Copilot. Follow the steps below to build it again from scratch.

For how to use the finished password checker, see
[password-checker/Readme.md](password-checker/Readme.md).

## 1. Install uv and Spec Kit

Install [uv](https://docs.astral.sh/uv/), then check that it works:

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
uv --version
```

Install the Spec Kit command-line tool, then check that it works:

```sh
uv tool install specify-cli
specify version
```

## 2. Check your Python version

```sh
python3 --version
```

If the version is lower than 3.11, install Python 3.12 with uv:

```sh
uv python install 3.12
```

## 3. Create the Spec Kit project

Create a new project set up for GitHub Copilot, then open it in VS Code:

```sh
specify init password-checker --integration copilot
code password-checker
```

## 4. Build the project with Copilot

Open Copilot Chat in VS Code and run these commands in order. Wait for each one
to finish, and read what it made, before running the next.

### Constitution: set the project rules

```text
/speckit-constitution Create principles for a student project: keep it simple, Python standard library only, no internet or files, every rule must have a test, clear names a Year 7 student can read.
```

### Specify: describe what to build

```text
/speckit-specify Build a password checker for students. It says if a password is weak, medium or strong. Fewer than 8 characters is weak. Containing the word "password" is weak. 12+ characters with a capital, a lowercase letter, a number and a symbol is strong. Anything else is medium.
```

### Clarify: answer questions about the spec

```text
/speckit-clarify
```

### Plan: choose how to build it

```text
/speckit-plan Use Python 3 with the standard library only. One file src/password_checker.py with check_password(password) returning "weak", "medium" or "strong". Use unittest for tests.
```

### Tasks: break the plan into steps

```text
/speckit-tasks
```

### Analyze: check the spec, plan and tasks agree

```text
/speckit-analyze
```

### Implement: write the code and tests

```text
/speckit-implement
```

### Converge: check the code matches the spec

```text
/speckit-converge
```

## 5. Run all tests

From the `password-checker` folder:

```sh
python -m pytest -v
```

pytest is not part of the standard library. If it is not installed, run the
tests with uv instead, or use the built-in unittest runner:

```sh
uv run --with pytest pytest -v
python3 -m unittest discover -s tests -v
```

## What gets created

| Path | What it is |
| --- | --- |
| `password-checker/.specify/` | Spec Kit settings, scripts and the constitution |
| `password-checker/specs/001-check-password-strength/` | Spec, plan, tasks and other design notes |
| `password-checker/src/password_checker.py` | The password checker |
| `password-checker/tests/test_password_checker.py` | Tests for every rule |
