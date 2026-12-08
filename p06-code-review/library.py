"""Checkout tracking for a small library: who has which book."""

import json
import os

DATA_FILE = "library_data.json"


def load_loans(path=DATA_FILE):
    """Return the current loans as a dict of book title -> member name."""
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_loans(loans, path=DATA_FILE):
    """Save the current loans."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(loans, f, indent=2)


def checkout(loans, title, member):
    """Check a book out to a member. Raise ValueError if it is already checked out."""
    title = title.strip()
    member = member.strip()
    if not title or not member:
        raise ValueError("Title and member are required.")
    if title in loans:
        raise ValueError(f"{title} is already checked out.")
    loans[title] = member


def return_book(loans, title):
    """Return a book. Raise KeyError if it was not checked out."""
    del loans[title.strip()]
