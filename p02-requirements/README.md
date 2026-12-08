# Project 2: Requirements and User Stories

*SDEV 1100, Module 3. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Before anyone writes code, a team has to understand what the client actually needs. In this project you read an email from a client (the president of a student club) and turn it into a requirements document, user stories with testable acceptance criteria, and a GitHub Issue for each story. You will build some of these stories in later projects.

## Steps

1. Pull the latest changes (`git pull`) and create a branch named `p02-requirements`.
2. Read `client-email.md` in the `p02-requirements` folder carefully. Highlight every need, wish, and constraint the client mentions.
3. Copy `requirements-template.md` to a new file named `requirements.md` in the same folder, and fill in every section.
4. Write at least six user stories in `requirements.md`. Each story needs:
    - the form "As a [kind of user], I want [goal], so that [reason]";
    - at least two acceptance criteria written as Given / When / Then;
    - a priority (Must, Should, or Could) and a size estimate (Small, Medium, or Large).
5. List at least three open questions you would ask the client, where the email is vague or contradicts itself.
6. Create one GitHub Issue for each user story in your repository (Issues tab, New issue, then the **User story** template). Add the label `user story`, and a label for its priority: `must`, `should`, or `could`. Create labels you do not have under Issues, then Labels.
7. Commit `requirements.md`, push the branch, open a pull request into `main`, and merge it.

## Tips

- A good acceptance criterion is testable: someone could check it and say "yes" or "no." "The list is easy to read" is not testable; "members are listed alphabetically by name" is.
- Keep stories small. If a story would take more than a few days, split it.
- Write requirements from the client's point of view, not as code. "Officers can see who attended an event" is a requirement; "a dictionary of attendees" is a design decision.

## What to submit

Submit two URLs in the text box: the link to `requirements.md` on GitHub, and the link to your repository's Issues page.
