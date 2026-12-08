# Project 9: Refactor into Modules

*SDEV 1100, Module 11. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

`club_tracker_monolith.py` works, but all of its logic is inside one giant loop that reads from the keyboard and changes a global variable. That makes it impossible to test and painful to change. You will restructure it into a package of small modules with functions that take data and return results. The tests in the `tests` folder describe exactly what the new structure must provide.

## Target structure

**Package layout to create inside p09-refactor**

| File | What goes in it |
|---|---|
| clubtracker/__init__.py | A one-line docstring that describes the package. |
| clubtracker/storage.py | load_data(path) and save_data(data, path). |
| clubtracker/members.py | find_member, add_member, remove_member, and list_members, with the same rules as Project 3. |
| clubtracker/events.py | find_event, add_event, record_attendance, attendance_count, and attendance_report. |
| clubtracker/cli.py | main(), the text menu. It is the only module that uses input() and print(). |

Every function except `main` takes the data dictionary as an argument instead of using a global variable, raises `ValueError` for bad input instead of printing an error, and returns its result.

## Steps

1. Create a branch named `p09-refactor`. From inside the folder, run `python -m pytest`. Every test fails because the package does not exist yet.
2. Create the `clubtracker` folder and `storage.py`. Move the load and save code into functions. Run the tests; the storage tests should pass. Commit.
3. Create `members.py` one function at a time, running the tests after each. Remove repeated code, such as the three places that search for a member by email, by having one function call another. Commit.
4. Create `events.py` the same way. Commit.
5. Create `cli.py` with the menu. It calls your functions and prints results or error messages. Check that `python -m clubtracker.cli` runs the app. Commit.
6. Delete `club_tracker_monolith.py` in its own commit, since everything it did now lives in the package.
7. Run `ruff check .` and `ruff format --check .` from the folder and fix anything they report.
8. Write `REFACTORING.md` (a short page): which problems the old structure had, how the new structure solves them, and one thing you would still improve.
9. Push, open a pull request, and merge it.

## What to submit

Submit the URL of your merged pull request.
