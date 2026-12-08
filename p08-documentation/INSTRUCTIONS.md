# Project 8: Document the Club Tracker

*SDEV 1100, Module 10. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

The `p08-documentation` folder holds a complete, working version of the Club Tracker app with no documentation at all. Good software is only useful if people can install it, use it, and change it safely. You will write the documentation for two audiences: people who use the app, and developers who will maintain it.

## Steps

1. Create a branch named `p08-documentation`. Run the app (`python club_tracker.py`) and try every menu option so you understand it.
2. Write `README.md` in the folder with these sections:
    - **Club Tracker** (a one-paragraph description of what it does and who it is for);
    - **Requirements** and **Installation** (what someone needs and how to set it up);
    - **Usage** (how to run it, and a walkthrough of each menu option with a short example);
    - **Data file** (where data is saved and what happens if the file is missing);
    - **Running the tests** (how to run them, assuming a test file is added later);
    - **License** and **Credits**.
3. Add a docstring to the module and to every function. Each function docstring says what the function does, what it returns, and any errors it raises. Check your work with `ruff check --select D1 club_tracker.py`, which lists anything missing a docstring.
4. Write `CHANGELOG.md` in the Keep a Changelog format with a 1.0.0 entry that lists the app's features under **Added**.
5. Write `CONTRIBUTING.md` (half a page) with your team rules: how to set up the project, branch names, commit messages, running Ruff and the tests before a pull request, and how reviews work.
6. Ask someone who has not seen the app (a friend or family member) to follow your README. Note anything that confused them and fix it. Mention who you asked and what you changed in your pull request description.
7. Push, open a pull request, and merge it.

## What to submit

Submit the URL of your merged pull request.
