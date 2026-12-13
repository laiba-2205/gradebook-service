# What AI generated

- Added `report.py` with report, weighted-score, and letter-grade functions.
- Added report and boundary tests in `tests/test_report.py`.
- Added the report-refactoring smell table to `NOTES.md`.
- For Lab 08, added the GET `/report` characterization test and updated
  `pct()` to receive gradebook state explicitly; updated its production and
  test callers, isolation coverage, and the Lab 08 notes.

# What I checked

- Ran the full pytest suite; all 59 tests passed.
- Ran `ruff check .` and `mypy report.py`; both passed.
- Checked report output for students with marks and students with multiple marks.
- Checked letter-grade boundaries at 85, 70, and 50.
- For Lab 08, confirmed the report contract before and after the signature
  change (62 tests passed), reviewed every `pct()` call site, and ran
  `ruff check .` and `mypy gradebook.py`; all checks passed.

# What I rejected and why

- Rejected adding persistence behavior to report generation; reporting should not change stored gradebook state.
- Rejected duplicate grade-threshold logic; one helper is used for both total and average grades.
- Rejected returning a success-shaped report for malformed student data; records without valid IDs are skipped.
- Rejected changing the existing percentage formula or the HTTP response shape;
  the lab is limited to making the state dependency explicit.
- Left `report.py` unchanged because the Lab 08 task explicitly excludes it.

# Lab 09 - What AI did

- Added `export.py` with CSV, JSON, and text formatters.
- Added a formatter dispatch dictionary and dependency-injected file writer.
- Added export tests covering format output, unknown formats, text output, and fake writers.
- Documented the SOLID principles used in Tasks 2-5 in `NOTES.md`.
- Created `Lab 09 Report.docx` and screenshot-style evidence in `Lab 09 Evidence/`.

# Lab 09 - What I checked

- Ran the export test file: 6 tests passed.
- Ran the full pytest suite: 68 tests passed.
- Ran `ruff check .`: all checks passed.
- Ran `mypy export.py tests/test_export.py`: no issues found.
- Created commits for each export task, merged `solid` into `main`, and pushed `main`.
