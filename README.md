# Python Basics: Data Types & User Input

## Overview

This project contains two beginner Python scripts that practice core language fundamentals:

1. **`data_types.py`** — Declares variables of different data types (string, integer, float, boolean), prints their values, and prints their types using the built-in `type()` function.
2. **`greeting.py`** — Asks the user for their name, age, and favorite programming language via `input()`, prints a personalized greeting, and calculates the year they will turn 100.

## Files

```
.
├── data_types.py   # Data type declaration and inspection
├── greeting.py     # Interactive user input and calculation
└── README.md       # This file
```

## Setup Instructions

### Prerequisites
- Python 3.6 or higher installed on your system.
- Check your version:
  ```bash
  python3 --version
  ```

### Running the scripts

1. Clone or download this folder to your machine.
2. Open a terminal and navigate to the folder:
   ```bash
   cd path/to/folder
   ```
3. Run either script:
   ```bash
   python3 data_types.py
   python3 greeting.py
   ```
   (On Windows, you may need `python` instead of `python3`.)
4. For `greeting.py`, you'll be prompted to type your name, age, and favorite language — enter each and press Enter.

## Summary of Python Syntax Rules Learned

### 1. Variables and Data Types
- Python is **dynamically typed** — you don't declare a type; it's inferred from the value assigned.
  ```python
  name = "Zunera"     # str
  age = 18             # int
  height = 5.4          # float
  is_student = True     # bool
  ```
- **String (`str`)**: text, wrapped in quotes (`" "` or `' '`).
- **Integer (`int`)**: whole numbers, no decimal point.
- **Float (`float`)**: numbers with a decimal point.
- **Boolean (`bool`)**: only two values, `True` or `False` (capitalized, no quotes).

### 2. The `type()` Function
- `type(variable)` returns the data type of a variable, e.g. `<class 'str'>`.
- Useful for debugging and understanding how Python interprets values.

### 3. `print()` Function
- Outputs text/values to the console.
- Multiple items can be passed separated by commas: `print("Value:", age)` — Python inserts a space between them automatically.
- An empty `print()` outputs a blank line for spacing.

### 4. `input()` Function
- `input("prompt text")` pauses the program, shows the prompt, and returns whatever the user types **as a string**.
- Because input is always a string, numeric input must be **explicitly converted**:
  ```python
  age = int(input("How old are you? "))
  ```
  Without `int()`, `age` would be the string `"18"` instead of the number `18`, and arithmetic would fail or behave incorrectly.

### 5. Type Conversion (Casting)
- `int(x)` — converts to integer.
- `float(x)` — converts to float.
- `str(x)` — converts to string.
- Casting is necessary whenever you mix types (e.g., using input in a calculation).

### 6. f-strings (Formatted String Literals)
- Prefix a string with `f` to embed variables directly inside `{}`:
  ```python
  print(f"Hello, {name}! You are {age} years old.")
  ```
- Cleaner and more readable than string concatenation with `+`.

### 7. Basic Arithmetic
- Standard operators: `+`, `-`, `*`, `/`, `//` (integer division), `%` (modulus), `**` (exponent).
- Used here to calculate: `year_turns_100 = current_year + (100 - age)`.

### 8. The `datetime` Module
- `import datetime` brings in Python's built-in date/time tools.
- `datetime.datetime.now().year` retrieves the current year dynamically, so the script stays accurate regardless of when it's run.

### 9. Comments and Docstrings
- `#` starts a single-line comment.
- Triple-quoted strings (`"""..."""`) at the top of a file act as a **module docstring**, describing what the script does.

## Notes
- Both scripts are self-contained and require no external libraries beyond Python's standard library.
- `greeting.py` is interactive and requires manual input when run — it will not produce output until you respond to each prompt.
