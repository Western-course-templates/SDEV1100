"""A small inventory module for a campus bookstore.

The inventory is a dictionary that maps an item name to a dictionary with the
item's quantity and price, for example:

    {"notebook": {"qty": 12, "price": 2.5}}

The requirements for every function are in README.md. This code has bugs.
Your job is to find them with tests, report them, and then fix them.
"""


def add_item(inventory, name, qty, price):
    """Add qty of an item at the given price."""
    if not isinstance(qty, int) or qty <= 0:
        raise ValueError("Quantity must be a positive whole number.")
    if price < 0:
        raise ValueError("Price cannot be negative.")
    name = name.strip().lower()
    if not name:
        raise ValueError("Name cannot be blank.")
    inventory[name] = {"qty": qty, "price": price}


def remove_item(inventory, name, qty):
    """Remove qty of an item."""
    name = name.strip().lower()
    if name not in inventory:
        raise KeyError(name)
    if not isinstance(qty, int) or qty <= 0:
        raise ValueError("Quantity must be a positive whole number.")
    if qty >= inventory[name]["qty"]:
        raise ValueError("Not enough in stock.")
    inventory[name]["qty"] -= qty
    if inventory[name]["qty"] == 0:
        del inventory[name]


def total_value(inventory):
    """Return the total value of all stock, rounded to cents."""
    return round(sum(item["qty"] * item["price"] for item in inventory.values()), 2)


def low_stock(inventory, threshold=5):
    """Return the names of items that need reordering, in alphabetical order."""
    return sorted(name for name, item in inventory.items() if item["qty"] < threshold)
