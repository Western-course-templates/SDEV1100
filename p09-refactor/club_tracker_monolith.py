# Club Tracker - everything in one file. It works, but it is hard to test,
# hard to change, and repeats itself. See README.md for the refactoring task.
import json
import os
from datetime import datetime

DATA = {"members": [], "events": []}
if os.path.exists("club_data.json"):
    with open("club_data.json", encoding="utf-8") as f:
        DATA = json.load(f)

while True:
    print("1 add member  2 list  3 remove  4 add event  5 attendance  6 report  7 quit")
    c = input("> ").strip()
    if c == "1":
        n = input("Name: ").strip()
        e = input("Email: ").strip().lower()
        r = input("Role: ").strip() or "member"
        ok = True
        if not n:
            print("Error: name cannot be blank")
            ok = False
        if "@" not in e:
            print("Error: email must contain @")
            ok = False
        if r not in ("member", "officer"):
            print("Error: bad role")
            ok = False
        for m in DATA["members"]:
            if m["email"] == e:
                print("Error: duplicate email")
                ok = False
        if ok:
            DATA["members"].append({"name": n, "email": e, "role": r})
    elif c == "2":
        ms = sorted(DATA["members"], key=lambda m: m["name"].lower())
        for m in ms:
            print(m["name"], m["email"], m["role"])
    elif c == "3":
        e = input("Email: ").strip().lower()
        found = None
        for m in DATA["members"]:
            if m["email"] == e:
                found = m
        if found:
            DATA["members"].remove(found)
            print("Removed.")
        else:
            print("Not found.")
    elif c == "4":
        t = input("Title: ").strip()
        d = input("Date (YYYY-MM-DD): ").strip()
        ok = True
        if not t:
            print("Error: title cannot be blank")
            ok = False
        try:
            datetime.strptime(d, "%Y-%m-%d")
        except ValueError:
            print("Error: bad date")
            ok = False
        for ev in DATA["events"]:
            if ev["title"].lower() == t.lower():
                print("Error: duplicate event")
                ok = False
        if ok:
            DATA["events"].append({"title": t, "date": d, "attendees": []})
    elif c == "5":
        t = input("Title: ").strip()
        e = input("Email: ").strip().lower()
        event = None
        for ev in DATA["events"]:
            if ev["title"].lower() == t.lower():
                event = ev
        member = None
        for m in DATA["members"]:
            if m["email"] == e:
                member = m
        if event is None:
            print("Error: no such event")
        elif member is None:
            print("Error: no such member")
        elif e not in event["attendees"]:
            event["attendees"].append(e)
    elif c == "6":
        rows = []
        for m in DATA["members"]:
            count = 0
            for ev in DATA["events"]:
                if m["email"] in ev["attendees"]:
                    count += 1
            rows.append((m["name"], count))
        rows.sort(key=lambda row: (-row[1], row[0].lower()))
        for name, count in rows:
            print(name, count)
    elif c == "7":
        with open("club_data.json", "w", encoding="utf-8") as f:
            json.dump(DATA, f, indent=2)
        break
