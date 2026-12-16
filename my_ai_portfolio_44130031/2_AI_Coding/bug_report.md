# AI-Assisted Coding: Bug Found and Fixed

## Task
Write a Python function that calculates the average of a list of numbers.

## Bug found
The original code used `len(number)` instead of `len(numbers)`. Here, `number` is an individual item from the loop, not the list. Calling `len()` on an integer causes a `TypeError`.

## Fix
Use `len(numbers)` to get the number of items in the list. The corrected version also checks for an empty list to avoid division by zero.

## Tests
Run:
```bash
python fixed_code.py
```
Expected output:
```text
20.0
```

Additional checks:
```python
assert calculate_average([2, 4]) == 3
assert calculate_average([5]) == 5
```
The empty-list case should raise `ValueError`.

## How AI helped
AI can explain error messages, suggest a minimal correction and propose test cases. I still need to run the code and verify that the result is correct.
