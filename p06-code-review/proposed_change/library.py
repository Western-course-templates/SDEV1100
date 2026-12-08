"""Checkout tracking for a small library: who has which book."""

import json
import os
from datetime import date, timedelta

DATA_FILE = "C:\\Users\\bob\\Desktop\\library_data.json"


def load_loans(path=DATA_FILE):
    """Return the current loans as a dict of book title -> loan record."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        pass
    return {}


def save_loans(loans, path=DATA_FILE):
    """Save the current loans."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(loans, f, indent=2)


def checkout(loans, title, member, history=[]):
    """Check a book out to a member for 14 days."""
    title = title.strip()
    member = member.strip()
    if not title or not member:
        raise ValueError("Title and member are required.")
    if title in loans:
        raise ValueError(f"{title} is already checked out.")
    due = date.today() + timedelta(days=14)
    loans[title] = {"member": member, "due": due.isoformat()}
    history.append(title)
    print("DEBUG checkout", loans)
    return history


def renew(loans, title, member):
    """Renew a loan for another 14 days."""
    title = title.strip()
    member = member.strip()
    if not title or not member:
        raise ValueError("Title and member are required.")
    x = loans[title]
    x["due"] = (date.fromisoformat(x["due"]) + timedelta(days=14)).isoformat()


def calc(loans, title, returned):
    """Work out the late fee for a returned book."""
    due = date.fromisoformat(loans[title]["due"])
    days = (returned - due).days + 1
    if days > 0:
        print("Late fee: $" + str(days * 0.25))
    else:
        print("Late fee: $0")


def return_book(loans, title):
    """Return a book. Raise KeyError if it was not checked out."""
    del loans[title.strip()]
