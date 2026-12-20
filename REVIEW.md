# Lab 10 Code Review — `ranking.py`

1. **`top_student` (zero highest mark):** `highest` starts at `0.0` and the check uses `percentage > highest`, so if the highest percentage is `0` (for example `{"Ayesha": 0.0}`), the loop never updates `best` and returns `""` instead of `"Ayesha"`. This breaks Rule 1. Seed `best` and `highest` from the first item (or use `max(marks, key=...)` after checking for empty input).
2. **`top_student` (empty class):** Calling `top_student({})` returns `""` instead of raising `ValueError`. This breaks Rule 2 and hides missing data as an empty name. Check `if not marks:` first and raise `ValueError("marks must not be empty")`.
3. **`class_average` (empty class):** Calling `class_average({})` divides by `len(marks)` (`0`) and raises `ZeroDivisionError`. Rule 2 asks for `ValueError`. Check `if not marks:` first and raise `ValueError("marks must not be empty")`.
4. **`honour_list` (mutable default list):** `names: list[str] = []` reuses the same list across calls when `names` is omitted, so the second call includes names from the first call. This breaks Rule 3. Change the parameter default to `names: list[str] | None = None` and create a new `[]` inside the function when `names is None`.

## `ruff check .` result

Ruff reported **1 error**:

- `B006 Do not use mutable data structures for argument defaults` at `ranking.py:20:47` (`honour_list`).

Ruff caught the mutable default list bug, but it did **not** catch the `top_student` zero-score bug, the missing `ValueError` in `top_student`, or the `ZeroDivisionError` in `class_average`.
