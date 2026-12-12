# Password Checker

This student project checks a password and says whether it is weak, medium, or
strong. It works offline and does not save or send passwords.

## What you need

- Python 3
- A terminal

No extra packages are needed.

## Run the checker

Open a terminal in the `password-checker` folder and run:

```sh
python3 -B src/password_checker.py
```

Type a password and press Enter. Your typing will be hidden. The program stops
with an error if your terminal cannot hide it.

## How passwords are rated

- **Weak:** Fewer than 8 characters, or contains `password` in any mix of
  capital and lowercase letters. This rule comes first.
- **Strong:** At least 12 characters, with a capital letter, a lowercase
  letter, a number, and a symbol, as long as it is not weak.
- **Medium:** Anything else.

A symbol is not a letter, number, or whitespace. Spaces count towards the length,
but not as symbols.

| Example | Rating |
| --- | --- |
| `short` | weak |
| `Password12!x` | weak |
| `abcdefgh` | medium |
| `Abcdefgh12!x` | strong |

Use example passwords when practising. A strong rating does not guarantee that a
password is safe.

## Run the tests

From the same folder, run:

```sh
python3 -B -m unittest discover -s tests -v
```
