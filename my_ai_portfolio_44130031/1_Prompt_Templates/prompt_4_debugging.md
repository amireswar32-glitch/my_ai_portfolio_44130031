# Prompt 4 — Debugging code

## Before
Fix my Python code.

## After
Act as a patient Python tutor. Review the code I provide. First identify the exact error and explain why it happens. Then show the smallest corrected version, explain the change and provide two test cases, including one edge case. Do not rewrite unrelated parts of the program.

## Example result
If code uses `numbers[3]` when a list has only three items, explain that valid indexes are 0, 1 and 2. Replace the invalid index or add a suitable length check, depending on the intended behaviour.

## Self-evaluation
Before: 1/5 — No code, error details or expected behaviour are specified.
After: 5/5 — The prompt requests diagnosis, minimal repair and tests.
