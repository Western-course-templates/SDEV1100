# Project 1: Branches, Commits, and Pull Requests

*SDEV 1100, Module 2. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Professional teams almost never commit straight to `main`. Each change starts on its own branch, is saved in small commits with clear messages, and is merged through a pull request (PR) that someone can review. In this project you practice that whole cycle in your own repository.

## Before you start

Open your cloud development environment, open a terminal, and make sure Git knows who you are. Use the email address on your GitHub account (or your GitHub no-reply address, found under GitHub Settings, then Emails). You only need to do this once.

**Commands**

```
cd SDEV1100
git pull
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## Steps

1. Create and switch to a new branch named `p01-about-me`: `git checkout -b p01-about-me`
2. In the `p01-git-workflow` folder, create a file named `about_me.md`. Give it a level-one heading with your name, then three level-two headings: **Background**, **Goals for this course**, and **A tool I want to learn**. Write two or three sentences under each.
3. Commit the file: `git add p01-git-workflow/about_me.md`, then `git commit`. Follow the commit message rules below.
4. Make at least two more small commits on the branch. For example, add a short **Fun fact** section in one commit, and fix a typo or improve a sentence in another. Each commit should do one thing.
5. Push the branch to GitHub: `git push -u origin p01-about-me`
6. On GitHub, open your repository. Use the **Compare & pull request** button (or the **Pull requests** tab, then **New pull request**) to open a PR from `p01-about-me` into `main`. The repository includes a pull request template; fill in every section of it.
7. Read your own PR on the **Files changed** tab as if you were the reviewer. If you spot a problem, fix it with another commit on the branch and push again.
8. Merge the PR on GitHub with **Merge pull request**, then click **Delete branch**.
9. Back in your terminal, update your local `main`: `git checkout main`, then `git pull`.

## Commit message rules

- Write the subject line in the imperative mood, as if completing the sentence "If applied, this commit will..." For example: `Add goals section to about me`.
- Keep the subject line to 50 characters or fewer, start it with a capital letter, and do not end it with a period.
- Make each commit one logical change. "Add fun fact" and "Fix typo in goals" are two commits, not one.
- Messages like `update`, `stuff`, or `asdf` earn no credit for that commit.

## What to submit

Submit the URL of your merged pull request (it looks like `https://github.com/yourname/SDEV1100/pull/1`).
