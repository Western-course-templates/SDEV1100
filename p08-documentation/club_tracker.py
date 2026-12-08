import json
import os
from datetime import datetime

DATA_FILE = "club_data.json"
ROLES = ("member", "officer")


def load_data(path=DATA_FILE):
    if not os.path.exists(path):
        return {"members": [], "events": []}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_data(data, path=DATA_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def find_member(data, email):
    email = email.strip().lower()
    for member in data["members"]:
        if member["email"] == email:
            return member
    return None


def add_member(data, name, email, role="member"):
    name = name.strip()
    email = email.strip().lower()
    if not name:
        raise ValueError("Name cannot be blank.")
    if "@" not in email:
        raise ValueError("Email must contain @.")
    if role not in ROLES:
        raise ValueError(f"Role must be one of {ROLES}.")
    if find_member(data, email) is not None:
        raise ValueError(f"A member with email {email} already exists.")
    member = {"name": name, "email": email, "role": role}
    data["members"].append(member)
    return member


def remove_member(data, email):
    member = find_member(data, email)
    if member is None:
        return False
    data["members"].remove(member)
    return True


def list_members(data, role=None):
    members = [m for m in data["members"] if role is None or m["role"] == role]
    return sorted(members, key=lambda m: m["name"].lower())


def find_event(data, title):
    for event in data["events"]:
        if event["title"].lower() == title.strip().lower():
            return event
    return None


def add_event(data, title, date):
    title = title.strip()
    if not title:
        raise ValueError("Title cannot be blank.")
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must look like YYYY-MM-DD.") from None
    if find_event(data, title) is not None:
        raise ValueError(f"An event named {title} already exists.")
    event = {"title": title, "date": date, "attendees": []}
    data["events"].append(event)
    return event


def record_attendance(data, title, email):
    event = find_event(data, title)
    if event is None:
        raise ValueError(f"No event named {title}.")
    member = find_member(data, email)
    if member is None:
        raise ValueError(f"No member with email {email}.")
    if member["email"] not in event["attendees"]:
        event["attendees"].append(member["email"])


def attendance_count(data, email):
    email = email.strip().lower()
    return sum(1 for event in data["events"] if email in event["attendees"])


def attendance_report(data):
    rows = [(m["name"], attendance_count(data, m["email"])) for m in data["members"]]
    return sorted(rows, key=lambda row: (-row[1], row[0].lower()))


MENU = """
Club Tracker
 1. Add a member
 2. List members
 3. Remove a member
 4. Add an event
 5. Record attendance
 6. Attendance report
 7. Save and quit
"""


def main():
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
                email = input("Email of member to remove: ")
                if remove_member(data, email):
                    print("Removed.")
                else:
                    print("No member with that email.")
            elif choice == "4":
                add_event(data, input("Event title: "), input("Date (YYYY-MM-DD): "))
                print("Event added.")
            elif choice == "5":
                record_attendance(data, input("Event title: "), input("Member email: "))
                print("Attendance recorded.")
            elif choice == "6":
                for name, count in attendance_report(data):
                    print(f"{name:<25} {count}")
            elif choice == "7":
                save_data(data)
                print("Saved. Goodbye!")
                break
            else:
                print("Please choose a number from 1 to 7.")
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
