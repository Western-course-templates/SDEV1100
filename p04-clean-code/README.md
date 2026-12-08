# Project 4: Clean Up the Code

*SDEV 1100, Module 5. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

`grades_messy.py` calculates student grades correctly, but it is hard to read and maintain: one-letter names, deep nesting, duplicated logic, unused code, and dozens of style problems. Your job is to clean it up without changing what it does. This is called refactoring.

## Your target

Create a new file named `grades.py` with these five functions. The provided tests in `test_grades.py` import them by these names, so they are your definition of "same behavior."

**Rename map: old messy names and the clean names to use**

| Old name | New name | What it does |
|---|---|---|
| a(l) | average(scores) | Mean of a list of scores; 0 for an empty list. |
| dl(l) | drop_lowest(scores) | A copy of the scores with one lowest score removed. |
| LG(n) | letter_grade(score) | Letter grade A, B, C, D, or F with cutoffs 90, 80, 70, 60. |
| rep(nm, l, d) | student_report(name, scores, drop=True) | One line like Ana: 91.7 (A). |
| stuff(d) | class_summary(students) | Class average, top student, and letter counts. |

## Steps

1. Create a branch named `p04-clean-code`.
2. Run Ruff on the messy file to see what it finds: `ruff check grades_messy.py`. It reports about 30 problems.
3. Copy `grades_messy.py` to `grades.py` and commit the copy unchanged, so the pull request shows exactly what you improved.
4. Clean up `grades.py` in small steps, committing after each kind of change. For example: rename functions and variables; remove unused imports and variables; replace the nested if/else chain with a clear structure; remove duplicated work; add a module docstring and a docstring for every function.
5. After every step, run the tests: `python -m pytest`. If a test fails, your change altered the behavior; undo it or fix it.
6. When you are done, these three commands must all succeed with no problems: `ruff check grades.py`, `ruff format --check grades.py`, and `python -m pytest`.
7. Create `CHANGES.md` that lists at least six specific improvements you made and why each one makes the code better (for example, "Renamed `LG` to `letter_grade` so the name says what it returns").
8. Leave `grades_messy.py` unchanged. Push, open a pull request into `main`, and merge it.

## Hints

- `ruff format grades.py` fixes spacing and layout automatically. It does not fix names or logic; that part is yours.
- Python already has tools for some of this work: `sum`, `min`, `max`, `dict.get`, and `list.remove` can each replace several lines.
- A constant such as `GRADE_CUTOFFS = [(90, "A"), (80, "B"), (70, "C"), (60, "D")]` replaces magic numbers spread through the code.

## What to submit

Submit the URL of your merged pull request.
