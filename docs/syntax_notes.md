# Python Basics: Indentation and Data Types


## Indentation in Python
Python uses **indentation** (spaces at the beginning of a line) to define code blocks.

- Standard: 4 spaces per level
- Misaligned indentation → `IndentationError`

### Example
```python
if True:
    print("Correct indentation")
    if False:
        print("Still correct")


# python Data Types

Python has several built-in data types. Below is a quick reference in Markdown format:

| Data Type   | Description                          | Example                          |
|-------------|--------------------------------------|----------------------------------|
| **int**     | Integer numbers                      | `x = 10`                         |
| **float**   | Decimal numbers                      | `y = 3.14`                       |
| **complex** | Complex numbers                      | `z = 2 + 3j`                     |
| **str**     | Strings (text)                       | `name = "Zunera"`                |
| **bool**    | Boolean values (`True` / `False`)    | `is_active = True`               |
| **list**    | Ordered, mutable collection          | `fruits = ["apple", "banana"]`   |
| **tuple**   | Ordered, immutable collection        | `coordinates = (10, 20)`         |
| **set**     | Unordered, unique elements           | `unique = {1, 2, 3}`             |
| **dict**    | Key-value pairs                      | `student = {"name": "Zunera"}`   |

---

# Notes
- **Mutable types**: `list`, `set`, `dict` (can be changed after creation).
- **Immutable types**: `int`, `float`, `complex`, `str`, `tuple`, `bool` (cannot be changed once created).
- **Ordered types**: `list`, `tuple`, `dict` (Python 3.7+ preserves insertion order).
- **Unordered types**: `set`.

