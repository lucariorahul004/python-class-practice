# Dictionary Practice Programs

## 1. Count Number Frequencies (`1 count freq.py`)
This program counts how many times each number appears (frequency) in a list using a Python dictionary.

### Logic:
- Initialize an empty dictionary `freq = {}`.
- Loop through each number in the list and update its count using `freq.get(x, 0) + 1`.

### Example:
- **Input:** `[2, 1, 2, 3, 2]`
- **Output:** `{2: 3, 1: 1, 3: 1}`
