# Lab 03 - Task 2: Breaking the service

The requests below were run against the unmodified starter service on
`localhost:8018` on 2026-10-20. For each scenario, the service was restarted
when the task says to restart it.

## (a) Unknown student

Command:

```powershell
curl.exe -i http://localhost:8018/students/NOPE
```

Result: HTTP 200 with `{"error": "not found"}`. The server did not log an error.
The expected result is a not-found status, not 200.

## (b) JSON body is the number 5

Command:

```powershell
curl.exe -i -X POST http://localhost:8018/students -H "Content-Type: application/json" -d "5"
```

Result: `curl` reported `(52) Empty reply from server`. The server raised
`TypeError: argument of type 'int' is not iterable` while checking for the
`id` field in `do_POST`.

## (c) Non-numeric score

Commands:

```powershell
curl.exe -i -X POST http://localhost:8018/students -H "Content-Type: application/json" -d '{"id":"S1","name":"Ayesha"}'
curl.exe -i -X POST http://localhost:8018/assessments -H "Content-Type: application/json" -d '{"id":"A1","title":"Quiz 1","weight":"10","total":"20"}'
curl.exe -i -X POST http://localhost:8018/marks -H "Content-Type: application/json" -d '{"student":"S1","assessment":"A1","score":"abc"}'
curl.exe -i http://localhost:8018/students/S1
```

Results: the student, assessment, and mark requests each returned HTTP 200.
The mark was saved even though its score was `"abc"`. The student GET got no
reply (`curl` error 52); the server raised
`ValueError: could not convert string to float: 'abc'` while calculating the
percentage.

## (d) Zero assessment total

The service was stopped, `gradebook.json` was deleted, and the service was
restarted before these commands:

```powershell
curl.exe -i -X POST http://localhost:8018/students -H "Content-Type: application/json" -d '{"id":"S1","name":"Ayesha"}'
curl.exe -i -X POST http://localhost:8018/assessments -H "Content-Type: application/json" -d '{"id":"A0","title":"Zero","weight":"10","total":"0"}'
curl.exe -i -X POST http://localhost:8018/marks -H "Content-Type: application/json" -d '{"student":"S1","assessment":"A0","score":"0"}'
curl.exe -i http://localhost:8018/report
```

Results: all three POST requests returned HTTP 200 and the invalid assessment
and mark were saved. The report GET got no reply (`curl` error 52); the server
raised `ZeroDivisionError: float division by zero`.

## (e) Mark for an unknown assessment

The service was stopped, `gradebook.json` was deleted again, and the service
was restarted. A student was created because the starter checks that the
student exists before recording a mark.

Commands:

```powershell
curl.exe -i -X POST http://localhost:8018/students -H "Content-Type: application/json" -d '{"id":"S1","name":"Ayesha"}'
curl.exe -i -X POST http://localhost:8018/marks -H "Content-Type: application/json" -d '{"student":"S1","assessment":"NOPE","score":"1"}'
```

Results: both requests returned HTTP 200. The mark for the unknown assessment
was accepted and saved; the server logged `recorded mark for S1 score 1`.

`gradebook.json` stores state across restarts. Deleting it was necessary to
start each scenario with a clean gradebook, avoid conflicts with previously
created students and assessments, and reproduce the lab's first-run condition.

## Ruff and bare `except` findings

Command:

```powershell
ruff check .
```

Result: Ruff reported 8 errors (2 auto-fixable): unsorted imports, unused
`os`, non-context-managed file opens, three bare `except` clauses, and a
`try`/`except` that silently ignores errors.

Bare `except` line numbers in `gradebook.py`: **19, 28, and 84**.

## Task 8: Repeat of the failure requests after the fixes

These requests were repeated with the updated service on 2026-10-20. The
service used a temporary working directory so the checks did not change the
project's gradebook data.

| Case | Request | Result |
|---|---|---|
| (a) | `curl.exe -i http://localhost:<port>/students/NOPE` | HTTP 404, `{"error": "student not found"}` |
| (b) | `curl.exe -i -X POST http://localhost:<port>/students -H "Content-Type: application/json" -d "5"` | HTTP 400, `{"error": "request body must be a JSON object"}` |
| (c) | Create student S1 and assessment A1 using the README request bodies, then POST a mark with score `"abc"` | Student and assessment returned HTTP 200; invalid mark returned HTTP 400, `{"error": "score must be a finite number"}` |
| (c) | `curl.exe -i http://localhost:<port>/students/S1` | HTTP 200; percentage was `"0"`, confirming the rejected mark was not saved |
| (d) | After deleting the temporary `gradebook.json` and restarting, create S1, then create assessment A0 with total `"0"` | Student returned HTTP 200; invalid assessment returned HTTP 400, `{"error": "total must be above 0"}` |
| (d) | POST a mark for S1 and the rejected A0, then GET `/report` | Mark returned HTTP 404, `{"error": "assessment not found"}`; report returned HTTP 200 with S1 at `"0"` percent |
| (e) | After deleting the temporary `gradebook.json` and restarting, create S1, then POST a mark for assessment NOPE | Student returned HTTP 200; mark returned HTTP 404, `{"error": "assessment not found"}` |

No request crashed the server. These outcomes show that malformed values and
unknown resources are now rejected before they can corrupt stored gradebook
data.

## Lab 07 - Report Refactoring Notes

| Smell | Where | Refactoring |
|---|---|---|
| Unclear names | Early `build_report` draft used `r`, `t`, `g`, `m`, `sum_all`, `avg`, `ag`, and `text` | Rename to `student`, `score`, `grade`, `mark`, `total_score`, `average`, `average_grade`, and `report` |
| Long function | `build_report` handles input normalization, mark selection, grade calculation, and formatting | Extract `weighted_score(marks)` and `letter_grade(score)` |
| Duplicate code | Grade thresholds were repeated for total and average score | Call the shared `letter_grade(score)` function at both sites |
| Magic numbers | Grade cutoffs 85, 70, and 50 | Name them `GRADE_A`, `GRADE_B`, and `GRADE_C` |

## Lab 05 - Task 1: Coverage baseline

The initial test suite has **64% total coverage**. `gradebook.py` has the
lowest coverage at **41%**.

## Lab 05 - Task 2: Assessment weight rule TDD

- Cycle 1 failure: `ModuleNotFoundError: No module named 'rules'`. The
  empty-weights test passed after adding the initial no-op function.
- Cycle 2 failure: `Failed: DID NOT RAISE ValidationError`. The test passed
  after rejecting totals above 100.
- Cycle 3: `[60] + 40` passed on the first run; it did not fail first.
- Cycle 4 failure: `errors.ValidationError: total assessment weight must not
  exceed 100`. The decimal total was rejected because of float rounding; it
  passed after allowing a `1e-9` tolerance.

## Lab 05 - Task 5: Coverage is not quality

The full suite now has **69% total coverage**, up from 64%; the single weak
test exercised almost every line in `pct()`. Coverage showed which lines ran,
but it could not show that the test checked the result: the weak test still
passed when division in `pct()` was changed to multiplication.

The `main()` function in `gradebook.py` has no test.

## Lab 05 - Task 6: Boundary tests

The exact upper-score boundary test, `test_add_mark_score_boundaries_are_accepted[maximum]`,
failed when the score comparison was temporarily changed from `>` to `>=`.
The comparison was restored, and the full suite passed.

## Lab 05 - Task 7: Hypothesis property test

Hypothesis found `scores=[1, 20]`: `pct("S1")` returned `10.5`, exceeding the
assessment's 10% weight. Duplicate marks for one assessment are all counted,
so recording more than one mark can push the percentage above that assessment's weight.
Task 8 fixes this by replacing an existing mark for the same student and
assessment.

## Lab 05 - Task 8: Duplicate mark fix and final checks

The final full suite has **72% total coverage**. The duplicate-mark regression
test confirms that recording scores 5 and then 18 for the same student and
assessment leaves one mark with score 18. The Hypothesis property test now
passes without an xfail marker.

## lab-06 -task 01
## Bug Fixes

| Bug | Cause | Fix |
|---|---|---|
| Unknown student returned HTTP 200 | No not-found check or incorrect route handling | Return a 404 response |
| Invalid JSON body crashed the server | The payload was not validated as an object | Return HTTP 400 |
| Invalid mark corrupted gradebook state | Mark values were not validated | Reject invalid marks before saving |
| Zero assessment total caused division by zero | Assessment totals were not validated | Require a positive assessment total |
| Unknown assessment mark was accepted | `add_mark()` did not validate the assessment | Raise `NotFoundError` |
| Query strings and trailing slashes broke routes | `_get()` used the raw path | Normalize or check the route safely |

## lab-06 - task 03

### Bug A: Trailing slash and query string routes

The first bad commit was `89ba3ce` (`Add centralized HTTP error handling`).
The `check_trailing_slash.py` script exits with status 1 on the bug and 0
when both `/students/S1/` and `/students/S1?format=json` return HTTP 200.

## Lab 06 - Task 5: Bug C

UnicodeDecodeError: 'utf-8' codec can't decode byte 0x80 in position 0: invalid start byte

## Lab 06 - Task 6: Final checks

The route fix normalizes the query string and trailing slash before student
lookup. The HTTP regression test passes, the full pytest suite passes, Ruff
reports no issues, and mypy reports no issues. The `bad.bin` file and
root-level bisect script were removed or relocated.

## Lab 07 - Report Refactoring Notes

| Smell | Where | Refactoring |
|---|---|---|
| Unclear names | Initial `build_report` draft: `r`, `t`, `g`, `m`, `sum_all`, `avg`, `ag`, and `text` | Rename to `student`, `score`, `grade`, `mark`, `total_score`, `average`, `average_grade`, and `report` |
| Long function | `build_report` combines input normalization, mark lookup, score calculation, grading, and output formatting | Extract `weighted_score(marks)` and `letter_grade(score)` |
| Duplicate code | The initial report calculated a grade for total score and average score with duplicate threshold chains | Use `letter_grade(score)` for both calculations |
| Magic numbers | Grade thresholds `85`, `70`, and `50` | Use `GRADE_A`, `GRADE_B`, and `GRADE_C` constants |

## Lab 08 - Characterisation Tests and Seams

### Task 3: `pct()` callers

The percentage function read `STATE["marks"]` and `STATE["assessments"]`
implicitly. The following callers and tests depended on that global; each
listed call site now supplies its state explicitly:

| Caller | Hidden dependency | Change made |
|---|---|---|
| `gradebook.py`, student detail route (`Handler._get`) | `pct()` previously read module-level `STATE` | Calls `pct(STATE, student_id)` |
| `gradebook.py`, `/report` route (`Handler._get`) | `pct()` previously read module-level `STATE` | Calls `pct(STATE, student_id)` |
| `tests/test_pct.py`, percentage and unknown-assessment tests | The former `loaded` fixture patched `gradebook.STATE` | Uses the local `state` fixture and calls `pct(state, "S1")` |
| `tests/test_properties.py`, percentage-weight property | Formerly patched `gradebook.STATE` before calling `pct()` | Passes the local state directly; removed `patch.object` |

`report.py` is outside the Lab 08 task and was not changed.

### Task 2 and Task 5: Observed behavior

The GET `/report` characterization response was HTTP 200 and retained student
insertion order: S2/Bilal had percentage `"7.5"`, followed by S1/Ayesha with
percentage `"0"`. The formula and response shape remain unchanged after the
seam change.

### Separate behavior to consider later

Duplicate marks for one student and assessment are currently counted more than
once by `pct()`. This lab preserves that existing calculation; any policy
decision or behavior change should be handled separately.

Repository: https://github.com/laiba-2205/gradebook-service

## Lab 09 - SOLID Export Design

| Task | SOLID principle | Use |
|---|---|---|
| Task 2 | Single Responsibility | `to_csv()` and `to_json()` own one output format, while `export_report()` coordinates export. |
| Task 3 | Open/Closed | `FORMATTERS` dispatch lets existing format behavior stay closed from edit for the addition of more formats. |
| Task 4 | Open/Closed | Adding `to_text()` and registering `"text"` adds behavior without changing `render()` or the old formatters. |
| Task 5 | Dependency Inversion | `export_report()` depends on the injected `write(path, text)` function and receives the concrete `write_file` function as the default. |

An abstract `Formatter` base class or one subclass per format was not created.
Python's formatter callables already share the small `rows -> str` interface,
so a dictionary and functions provide the required extension point without
inheritance. `write_file` is also intentionally separate so tests can supply a
small fake writer and perform no file operations.

# Lab 10 notes

## Task 4: First bad commit

`f14b820a5e67681f7c52c0cce98dc07145f8c753` — `Tidy can_sit_exam`

It changed `percent >= MINIMUM` to `percent > MINIMUM`, which made `can_sit_exam(75)` return `False`.

## Task 6: Questions

- **(a) How is merge different from rebase?**
  A merge keeps both branches as they happened and adds a merge commit to join them together. A rebase moves your branch's commits onto the latest commit of `main`, so the history looks like one straight line.

- **(b) Why must you not rebase pushed commits?**
  Rebasing rewrites commits and gives them new hashes. If someone else already pulled the old commits, your rewritten history will conflict with theirs and cause duplicate commits or messy merges.

- **(c) Why did the given test of `ranking.py` pass although the code had problems?**
  `test_normal_class()` only tried the easy case: two students with positive marks (`84.0` and `40.0`) and a single call to `honour_list("Ayesha")`. It never tested a `0` top score, an empty dictionary, or calling `honour_list` a second time without passing a list.