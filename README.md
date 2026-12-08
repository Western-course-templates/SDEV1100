# SDEV 1100: Software Development Skills II

This repository holds the starter files and instructions for every project in SDEV 1100, Software Development Skills II, at Western Wyoming Community College. Create your own private copy from the course template, as described in the Module 1 setup assignment, and do all of your work here.

## Getting started

In your cloud development environment, open a terminal and run:

```
cd SDEV1100
python -m pip install -r requirements.txt
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Use the email address on your GitHub account, or your GitHub no-reply address (GitHub Settings, then Emails).

## Projects

**Projects in this repository**

| Project | Module | Folder | Title |
|---|---|---|---|
| Project 1 | 2 | `p01-git-workflow/` | Branches, Commits, and Pull Requests |
| Project 2 | 3 | `p02-requirements/` | Requirements and User Stories |
| Project 3 | 4 | `p03-sprint-one/` | Sprint 1: Plan and Build |
| Project 4 | 5 | `p04-clean-code/` | Clean Up the Code |
| Project 5 | 6 | `p05-testing/` | Test Plan, Unit Tests, and Bug Reports |
| Project 6 | 7 | `p06-code-review/` | Review a Pull Request |
| Project 7 | 9 | `p07-bug-hunt/` | Bug Hunt: Debugging and Logging |
| Project 8 | 10 | `p08-documentation/` | Document the Club Tracker |
| Project 9 | 11 | `p09-refactor/` | Refactor into Modules |
| Project 10 | 12 | `p10-merge-conflicts/` | Merge Conflicts |
| Project 11 | 13 | `p11-automation/` | Virtual Environments and Automated Checks |
| Final, Sprint 1 | 14 | `final-project/` | Final Project, Sprint 1 |
| Final, Sprint 2 | 15 | `final-project/` | Final Project, Sprint 2 and Demo |

Each project folder has a README.md with its full instructions, except Project 8, where the instructions are in INSTRUCTIONS.md because writing the README is part of the project.

## Everyday commands

```
git pull                     # get the latest changes
git checkout -b my-branch    # start a branch
python -m pytest -v          # run the tests in the current folder
ruff check .                 # check code quality
ruff format .                # fix code layout
```

## Rules for this repository

- Keep this repository **private**. Future students complete the same projects.
- Do not change the provided test files unless a project tells you to.
- Work on a branch and merge through a pull request, as practiced in Project 1.
- Do not commit virtual environments, caches, or data files the apps create. The `.gitignore` file already excludes them.
