# Final Project

*SDEV 1100, Modules 14 and 15. These instructions match the Canvas assignments. Canvas has the due dates and the rubrics.*

## Sprint 1 (Module 14)

### What you will do

For the last two weeks you run a small project from start to finish: a command-line Python application for a campus client. You will play every role on the team: product owner (requirements), developer (code), tester (tests), and reviewer (reading your own pull requests carefully). Sprint 1 is this week; Sprint 2 is next week.

### Choose a client brief

**Client briefs to choose from**

| Client | What they need |
|---|---|
| Lost and Found Desk | The student center keeps lost items in a box with sticky notes. Staff want to log found items (description, category, where and when found), search them, mark items as claimed (by whom and when), and list items unclaimed for more than 30 days so they can be donated. |
| Gym Equipment Checkout | The fitness center lends out basketballs, yoga mats, and rackets. Staff want to add equipment, check items out to a student ID, check them back in, see what is currently out and for how long, and see which students have overdue items (more than 3 hours). |
| Recipe Scaler | The culinary club wants to store recipes (name, servings, ingredients with amounts and units), scale any recipe to a new number of servings, convert between teaspoons, tablespoons, and cups, and build a combined shopping list for several recipes. |

You may propose your own idea instead, if it is about the same size. Message me by Tuesday of this week with a three-sentence description, and wait for my approval before you start.

### Sprint 1 steps

1. Create a folder inside `final-project` named after your app, for example `final-project/lost-and-found`. All of your project files go in it.
2. Write `requirements.md` (reuse the Project 2 template): a requirements summary, at least eight user stories with Given / When / Then acceptance criteria, priorities, and size estimates.
3. Create an issue for each story, add them to your project board, and choose at least three Must stories for Sprint 1. Write a one-sentence sprint goal at the top of `sprint-1.md`.
4. Build each story on its own branch and merge it through its own pull request that closes the story's issue. Store data in a JSON file, as in the Club Tracker, so it survives between runs.
5. Write pytest tests for every story's acceptance criteria. Keep your logic in functions that take data and return results, so they are easy to test, and keep input() and print() in one menu module.
6. Keep Ruff clean (`ruff check .` and `ruff format --check .`).
7. Finish `sprint-1.md` with a sprint review (what was done and demonstrated) and a short retrospective (what went well, what to change).

### Client feedback

After the Sprint 1 deadline, I will act as your client and leave feedback on your project as a GitHub Issue (or a Canvas comment). Sprint 2 must respond to it, just as a real team responds to user feedback after every iteration.

### What to submit

Submit the URL of your project folder on GitHub and a screenshot of your project board.

## Sprint 2 and demo (Module 15)

### What you will do

Sprint 2 turns your Sprint 1 work into a finished product. You will respond to the client's feedback, build more stories, automate your checks, document the app, and show it working.

### Sprint 2 steps

1. Read the client feedback on your project. Create an issue for each feedback item, plan how you will respond, and write a Sprint 2 goal at the top of `sprint-2.md`.
2. Address every feedback item (or explain in its issue why you chose not to, as you would to a real client).
3. Finish at least two more stories, each through its own branch and pull request, with tests.
4. Add a GitHub Actions workflow (like Project 11) that runs Ruff and your tests when files in your project folder change. Pin your dependencies in `requirements.txt`. The checks must be green on your final pull request.
5. Write `README.md` for your app (like Project 8): description, installation, usage with examples, running the tests, and credits, plus a `CHANGELOG.md` with your 1.0.0 release.
6. Demonstrate the app. Choose one:
    - a screen recording of 3 to 5 minutes, with captions or a transcript, that walks through each finished story and shows your tests and checks passing (link it from your README; Canvas Studio, YouTube as unlisted, or a file in Canvas all work); or
    - a written demo, `DEMO.md`, that walks through each finished story with the commands you typed and the output you saw, plus screenshots with descriptive alt text.
7. Finish `sprint-2.md` with a sprint review and a retrospective that covers the whole project.

### What to submit

Submit the URL of your project folder on GitHub, the URL of a passing workflow run, and a link to your demo video (if you chose a video).
