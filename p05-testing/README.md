# Project 5: Test Plan, Unit Tests, and Bug Reports

*SDEV 1100, Module 6. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

`inventory.py` is a small module for a campus bookstore. Its requirements are listed below, and the code contains exactly three bugs. You will plan your tests, write them, use them to find the bugs, report each bug the way a professional tester would, and then fix the bugs.

## Requirements

**Requirements for inventory.py**

| ID | Requirement |
|---|---|
| R1 | add_item stores a new item under its name with surrounding spaces removed and in lowercase, with the given quantity and price. |
| R2 | Adding an item that already exists increases its quantity by the amount added and updates its price to the new price. |
| R3 | add_item raises ValueError if the quantity is not a positive whole number, the price is negative, or the name is blank. A price of 0 is allowed. |
| R4 | remove_item reduces an item's quantity. |
| R5 | Removing exactly the quantity in stock deletes the item from the inventory. |
| R6 | Removing more than is in stock raises ValueError and changes nothing. |
| R7 | remove_item raises KeyError for an item that does not exist, and ValueError for a quantity that is not a positive whole number. |
| R8 | total_value returns the sum of quantity times price for every item, rounded to cents. An empty inventory is worth 0. |
| R9 | low_stock returns the names of items whose quantity is at or below the threshold (5 by default). |
| R10 | low_stock returns names in alphabetical order and accepts a custom threshold. |

## Steps

1. Create a branch named `p05-testing`.
2. Copy `test-plan-template.md` to `test-plan.md` and fill in at least one row for every requirement, R1 to R10. Include edge cases: zero, negative numbers, exact boundaries such as a quantity of exactly 5, and names with spaces or capital letters.
3. Turn each row of your test plan into a test in `test_inventory.py`. Two example tests are already there. Name each test after its requirement, for example `test_r6_remove_too_many_raises`. Aim for at least 15 tests.
4. Run `python -m pytest -v`. Tests that fail point to bugs (or to a mistake in a test, so double-check against the requirements).
5. For each of the three bugs, open a GitHub Issue using the **Bug report** template. Fill in every section: steps to reproduce, expected result, actual result, and the requirement it breaks. Add the label `bug`.
6. Commit your test plan and tests before fixing anything, so the history shows the tests failing first.
7. Fix each bug in its own commit, with a message that closes its issue, for example `Increase quantity when re-adding an item (closes #9)`.
8. Run the tests again; all of them should pass. Push, open a pull request, and merge it.

## What to submit

Submit the URL of your merged pull request and the URL of your repository's Issues page (filtered to the `bug` label if you like).
