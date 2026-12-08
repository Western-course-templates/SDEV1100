# Project 6: Review a Pull Request

*SDEV 1100, Module 7. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

A teammate has proposed a change that adds due dates, renewals, and late fees to a small library app. The new version is in `proposed_change/library.py`. It runs, but it has problems ranging from a real bug to unclear names and risky habits. You will put the change into a pull request and review it on GitHub, exactly as you would review a teammate's work.

## Steps

1. Create a branch named `p06-late-fees`.
2. Copy the proposed file over the current one: `cp proposed_change/library.py library.py` (run this inside the `p06-code-review` folder). Commit with the message `Add due dates, renewals, and late fees`, push, and open a pull request into `main` titled **Add due dates and late fees**. Do not merge it.
3. On the pull request, open the **Files changed** tab. Read the whole change once before commenting, to understand what it is trying to do.
4. Leave at least eight review comments on specific lines (hover over a line and click the **+** button). Each comment must:
    - start with a label: **[Must fix]**, **[Suggestion]**, or **[Question]**;
    - explain what the problem is and why it matters;
    - suggest a specific fix, ideally with a short code example.
5. Look for the kinds of problems in the review checklist below. Some problems Ruff can find, but most need a human reader.
6. When you finish, click **Review changes** and submit the review with a summary: what the change does well, the most important problems, and whether it is ready to merge. (GitHub does not let you approve or request changes on your own pull request, so submit it as **Comment**.)
7. Leave the pull request open.

## Review checklist

- **Correctness:** Does the code do what it claims for every case, including boundaries such as returning a book exactly on its due date?
- **Error handling:** Are errors reported, or silently hidden?
- **Design:** Is anything duplicated? Does each function have one clear job? Does anything break data saved by the old version?
- **Names and constants:** Do names say what things are? Are there unexplained numbers?
- **Portability:** Would this code work on another person's computer?
- **Leftovers:** Is there debugging output, unused code, or a risky default value?
- **Tests:** Does the change come with tests for the new features?

## Writing good review comments

Comment on the code, not the person. "This `except` hides errors" is better than "You hid the errors." Be specific: "rename `x` to `loan`" helps more than "bad names." Mention what is done well, too.

## What to submit

Submit the URL of your open pull request.
