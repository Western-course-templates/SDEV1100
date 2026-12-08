"""Club Tracker, Sprint 1: the start of an app for a student club.

Data is stored in a JSON file so it survives between runs.
"""

import json
import os

DATA_FILE = "club_data.json"
ROLES = ("member", "officer")


def load_data(path=DATA_FILE):
    """Load club data from a JSON file, or return empty data if the file does not exist."""
    if not os.path.exists(path):
        return {"members": [], "events": []}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_data(data, path=DATA_FILE):
    """Save club data to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def find_member(data, email):
    """Return the member with this email (case-insensitive), or None."""
    email = email.strip().lower()
    for member in data["members"]:
        if member["email"] == email:
            return member
    return None


def add_member(data, name, email, role="member"):
    """User story #1: add a member. See README.md for the acceptance criteria."""
    # TODO: implement this function so the tests in test_sprint_one.py pass.
    raise NotImplementedError("add_member is not written yet")


def list_members(data, role=None):
    """User story #2: list members. See README.md for the acceptance criteria."""
    # TODO: implement this function so the tests in test_sprint_one.py pass.
    raise NotImplementedError("list_members is not written yet")


MENU = """
Club Tracker (Sprint 1)
 1. Add a member
 2. List members
 3. Save and quit
"""


def main():
    """Run the text menu."""
    data = load_data()
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                name = input("Name: ")
                email = input("Email: ")
                role = input("Role (member or officer) [member]: ").strip() or "member"
                add_member(data, name, email, role)
                print("Member added.")
            elif choice == "2":
                for m in list_members(data):
                    print(f"{m['name']:<25} {m['email']:<30} {m['role']}")
            elif choice == "3":
                save_data(data)
                print("Saved. Goodbye!")
                break
            else:
                print("Please choose a number from 1 to 3.")
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
