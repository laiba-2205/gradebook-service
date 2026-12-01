# What AI generated

- Added `report.py` with `weighted_score()`, `letter_grade()`, and `build_report()`.
- Added boundary and report tests in `tests/test_report.py`.
- Documented code smells and refactorings in `NOTES.md`.

# What I checked

- Ran the complete pytest suite.
- Verified report output for lists of students and mark dictionaries.
- Verified letter-grade boundaries for 85, 70, and 50.
- Inspected the repository status and commit history.

# What I rejected and why

- Rejected adding invented data persistence behavior to `report.py`; reporting should not write or modify gradebook state.
- Rejected silently changing report output when no data is present; the implementation returns an empty string.
- Rejected using duplicate grade-threshold code by centralizing it in `letter_grade()`.
