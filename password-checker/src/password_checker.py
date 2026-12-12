import getpass
import sys
import warnings


def check_password(password: str) -> str:
    if len(password) < 8 or "password" in password.casefold():
        return "weak"

    has_capital = any(char.isalpha() and char.isupper() for char in password)
    has_lowercase = any(char.isalpha() and char.islower() for char in password)
    has_number = any(char.isnumeric() for char in password)
    has_symbol = any(
        not char.isalpha() and not char.isnumeric() and not char.isspace()
        for char in password
    )

    if len(password) >= 12 and has_capital and has_lowercase and has_number and has_symbol:
        return "strong"
    return "medium"


def main() -> int:
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("Password: ")
    except getpass.GetPassWarning:
        print("Error: This terminal cannot hide your password.", file=sys.stderr)
        return 1
    except (EOFError, KeyboardInterrupt):
        print("\nError: Password entry was cancelled.", file=sys.stderr)
        return 1

    print(check_password(password))
    return 0


if __name__ == "__main__":
    sys.exit(main())
