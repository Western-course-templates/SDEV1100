"""Menu text for a campus events app."""


def banner():
    """Return the greeting shown when the app starts."""
    return "Welcome to Campus Events!"


def menu_options():
    """Return the menu lines in order."""
    return ["1. List events", "2. Add an event", "3. Quit"]


if __name__ == "__main__":
    print(banner())
    for line in menu_options():
        print(line)
