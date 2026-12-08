# Project 11: Virtual Environments and Automated Checks

*SDEV 1100, Module 13. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Professional projects make sure every developer uses the same tool versions, and they run their checks automatically so problems are caught before anything is merged. You will set up a virtual environment for a small temperature-conversion module, record its dependencies, and write a continuous integration (CI) workflow that runs on GitHub's servers every time you push.

## Part 1: Virtual environment and dependencies

1. Create a branch named `p11-automation` and change into the `p11-automation` folder.
2. Create a virtual environment named `.venv`: `python -m venv .venv`. Activate it with `source .venv/bin/activate`. Your prompt now starts with `(.venv)`.
3. Install the tools inside it: `python -m pip install pytest ruff`.
4. Check the exact versions you got with `python -m pip show pytest ruff`, and create `requirements.txt` that pins both, one per line, in the form `pytest==X.Y.Z`.
5. Confirm the checks pass locally: `ruff check .` and `python -m pytest -v`.
6. Confirm `.venv` is not committed: `git status` should not list it, because the repository's `.gitignore` excludes it.

## Part 2: The workflow

1. Create the folder `.github/workflows` at the top level of your repository, next to `ruff.toml`. Copy `checks-workflow.yml` into it and rename the copy `p11-checks.yml`.
2. Replace each TODO:
    - `python-version`: a Python version in quotes, such as "3.12";
    - **Install dependencies**: install from your requirements.txt with pip;
    - **Lint with Ruff**: run ruff check on the folder;
    - **Run the tests**: run pytest in verbose mode.
3. Commit and push the branch. Open the **Actions** tab on GitHub and watch the workflow run. If it fails, open the failed step, read the log, fix the problem, and push again until the run is green.
4. Open a pull request into `main`. The checks appear on the pull request.
5. Now break something on purpose: on the same branch, change `c_to_f` so it returns a wrong value, commit with the message `Break c_to_f to test CI`, and push. Wait for the check to fail on the pull request. Take a screenshot of the failed check and save it as `ci-failed.png` in the folder.
6. Fix the function, commit, and push. When the check is green again, merge the pull request.

## What to submit

Submit the URL of your merged pull request and the URL of one successful workflow run from the Actions tab.
