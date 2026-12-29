---

# multiple.py

A Python program that checks whether the first number is a multiple of the second number.

### How It Works

The program reads two integers with `int(input(...))`. If the second number is zero, it prints a message instead of dividing. Otherwise, it checks `first % second == 0`: if there is no remainder, the first number is a multiple of the second.

### Features

- User input converted with `int(input(...))`
- Modulo operator `%` to check the remainder
- Zero check with `if / elif / else`
- Formatted output with `%d`

### How to Run

```bash
python multiple.py
```

### Example

```
Enter first integer
10
Enter second integer
5
The number 10 is multiple of the number 5
```

```
Enter first integer
10
Enter second integer
3
The number 10 is not multiple of the number 3
```
