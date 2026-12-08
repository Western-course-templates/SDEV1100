# Project 7: Bug Hunt: Debugging and Logging

*SDEV 1100, Module 9. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

`weather_stats.py` reads a month of Rock Springs-style daily temperatures from `temps.csv` and prints a summary. It is supposed to print exactly what is in `expected_output.txt`. Instead, it crashes. The program has six bugs. Your job is to find and fix all of them using real debugging tools, and to document each one.

## Steps

1. Create a branch named `p07-bug-hunt`.
2. Run the program from inside the folder: `python weather_stats.py`. Read the traceback from the bottom up: the last line says what went wrong, and the lines above say where.
3. Run the tests: `python -m pytest -v`. Each failing test points to one function and states the correct answer.
4. Use the VS Code debugger at least once: set a breakpoint (click left of a line number), start debugging with **Run and Debug**, then step through the code and watch the variables. Take a screenshot of the debugger paused at a breakpoint, with the variables panel visible, and save it in the folder as `debugger.png`.
5. Add logging: import the `logging` module, create `logger = logging.getLogger(__name__)`, and add at least two `logger.debug(...)` calls that would have helped you find a bug (for example, how many rows were read). In `main`, call `logging.basicConfig(level=logging.INFO)`. Leave no `print` statements that you added only for debugging.
6. Fix one bug at a time and commit each fix separately with a message that names the bug.
7. For each bug, add a row to `bug-log.md` (copy `bug-log-template.md`): the symptom, the cause, the fix, and how you found it.
8. When you are done, all tests pass and `python weather_stats.py` prints exactly the contents of `expected_output.txt`. Push, open a pull request, and merge it.

**Useful commands (the last one prints nothing when the output matches)**

```
python weather_stats.py
python -m pytest -v
python weather_stats.py | diff - expected_output.txt
```

## What to submit

Submit the URL of your merged pull request.
