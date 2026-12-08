"""Your tests for inventory.py. Two examples are written for you; add the rest.

Name each test after the requirement it checks (see README.md), for example
test_r4_remove_some. Run all tests from inside this folder with:

    python -m pytest -v
"""

import pytest

from inventory import add_item, low_stock, remove_item, total_value  # noqa: F401


def test_r1_add_new_item_normalizes_name():
    stock = {}
    add_item(stock, "  Notebook ", 10, 2.50)
    assert stock == {"notebook": {"qty": 10, "price": 2.50}}


def test_r3_add_rejects_zero_quantity():
    with pytest.raises(ValueError):
        add_item({}, "eraser", 0, 1.00)


# Write your other tests below this line.
