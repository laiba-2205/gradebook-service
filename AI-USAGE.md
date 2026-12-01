# What AI generated

- Added `report.py` with report, weighted-score, and letter-grade functions.
- Added report and boundary tests in `tests/test_report.py`.
- Added the report-refactoring smell table to `NOTES.md`.

# What I checked

- Ran the full pytest suite; all 59 tests passed.
- Ran `ruff check .` and `mypy report.py`; both passed.
- Checked report output for students with marks and students with multiple marks.
- Checked letter-grade boundaries at 85, 70, and 50.

# What I rejected and why

- Rejected adding persistence behavior to report generation; reporting should not change stored gradebook state.
- Rejected duplicate grade-threshold logic; one helper is used for both total and average grades.
- Rejected returning a success-shaped report for malformed student data; records without valid IDs are skipped.
