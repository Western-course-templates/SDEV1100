# Project 3: Sprint 1: Plan and Build

*SDEV 1100, Module 4. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

This is your first sprint. You plan the work on a board, build two user stories for the Club Tracker app, track progress as you go, and finish with a short sprint review. The folder already has a working menu and save/load code. Two functions are left for you: `add_member` and `list_members`.

## The two stories for this sprint

### Story 1: Add a member

As a club officer, I want to add a member with a name, email, and role, so that the club has an accurate roster.

- Given a name, an email, and a role, when I add the member, then the member is stored and returned as a dictionary with the keys `name`, `email`, and `role`.
- Given a name or email with extra spaces, when I add the member, then the spaces are removed and the email is stored in lowercase.
- Given a blank name, an email without `@`, or a role other than `member` or `officer`, when I add the member, then a `ValueError` is raised and nothing is stored.
- Given an email that already belongs to a member (in any mix of upper and lowercase), when I add the member, then a `ValueError` is raised.
- If no role is given, the role is `member`.

### Story 2: List members

As a club officer, I want to see the roster sorted by name, optionally only officers or only members, so that I can find people quickly.

- Given members in any order, when I list them, then they are sorted by name, ignoring upper and lowercase.
- Given a role, when I list members, then only members with that role are included.
- Given an empty club, when I list members, then I get an empty list.
- Listing members does not change the order in which they are stored.

## Steps

1. Create a GitHub project for the course: on your GitHub profile, open the **Projects** tab, choose **New project**, then the **Board** layout. Name it `SDEV1100 Board`. Make sure it has the columns **Todo**, **In Progress**, and **Done**.
2. Create two issues, one for each story above (use the **User story** template and paste the acceptance criteria), and add them to the board in **Todo**.
3. Create a branch named `p03-sprint-one`. Move Story 1 to **In Progress**.
4. Install the course tools if you have not already: `python -m pip install -r requirements.txt` from the top of your repository.
5. In the `p03-sprint-one` folder, run the acceptance tests with `python -m pytest -v`. They all fail at first. That is expected.
6. Write `add_member` in `club_tracker.py`. Run the tests often. Commit when the Story 1 tests pass, with a message such as `Add member with validation (closes #4)`, using your issue's number. Move the card to **Done**.
7. Repeat for Story 2 and `list_members`.
8. Run the app with `python club_tracker.py`, add a few members, list them, and quit. Do not commit the `club_data.json` file it creates; the `.gitignore` file already excludes it.
9. Create `sprint-review.md` in the folder with three short sections: **What we finished**, **What got in the way**, and **What I would change next sprint**.
10. Push the branch, open a pull request that links both issues (write `Closes #4` and `Closes #5` in the description, using your numbers), and merge it.

**Run the tests from inside the project folder**

```
cd p03-sprint-one
python -m pytest -v
```

## What to submit

Submit the URL of your merged pull request, and a screenshot of your project board with both cards in **Done**.
