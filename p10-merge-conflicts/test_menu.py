"""Checks that the merge conflict was resolved so both features survive. Do not change this file."""

from pathlib import Path

from menu import banner, menu_options


def test_no_conflict_markers_left():
    text = Path(__file__).with_name("menu.py").read_text()
    for marker in ("<<<<<<<", "=======", ">>>>>>>"):
        assert marker not in text


def test_banner_keeps_both_changes():
    assert banner() == "Welcome to Campus Events, Mustangs! Choose 3 for help."


def test_menu_has_help_option():
    assert menu_options() == ["1. List events", "2. Add an event", "3. Help", "4. Quit"]
