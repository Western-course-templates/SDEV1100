# Project 10: Merge Conflicts

*SDEV 1100, Module 12. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

When two people change the same lines on different branches, Git cannot decide which version to keep. That is a merge conflict, and resolving one calmly is an everyday team skill. A script in this folder creates two branches that both edit the menu's welcome message, as if two teammates had worked on it at the same time. You will merge them and keep both changes.

## Steps

1. Make sure you are on `main` with no uncommitted changes (`git status` should say "nothing to commit"). Run `git pull`.
2. Run the setup script: `bash p10-merge-conflicts/setup_conflict.sh`. It creates the branches `p10-welcome-message` and `p10-help-option` and merges the first one.
3. Look at what each branch changed: `git log --oneline --all --graph -8` and `git diff main p10-help-option`.
4. Start the second merge: `git merge p10-help-option`. Git reports a conflict in `menu.py`.
5. Run `git status` and open `menu.py`. Find the conflict markers: the lines starting with `<<<<<<<`, `=======`, and `>>>>>>>`. The part above `=======` is your branch (main); the part below is the branch you are merging.
6. Resolve the conflict so both features survive: the welcome message must greet Mustangs and mention the Help option. The tests define the exact result. Remove all three markers.
7. Check your work from inside the folder with `python -m pytest -v`. All three tests must pass.
8. Finish the merge: `git add p10-merge-conflicts/menu.py`, then `git commit` (keep or improve the default merge message). Push `main`.
9. Write `resolution.md` in the folder: what each branch changed, why Git could not merge them automatically, how you decided on the final version, and how a team could reduce conflicts like this one. Commit and push it.
10. Optional practice: GitHub Skills has a free, guided course on resolving merge conflicts in the GitHub web editor, linked in the Module 12 Overview.

## What to submit

Submit the URL of your merge commit (open your repository's commit history and click the merge commit) and the URL of `resolution.md`.
