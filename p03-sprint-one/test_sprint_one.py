"""Acceptance tests for Sprint 1. Do not change this file.

Run them from inside this folder with:  python -m pytest
"""

import pytest

from club_tracker import add_member, list_members


def empty():
    return {"members": [], "events": []}


# ----- User story 1: add a member -------------------------------------------


def test_add_member_stores_and_returns_the_member():
    data = empty()
    member = add_member(data, "Ada Lovelace", "ada@example.com")
    assert member == {"name": "Ada Lovelace", "email": "ada@example.com", "role": "member"}
    assert data["members"] == [member]


def test_add_member_trims_spaces_and_lowercases_email():
    data = empty()
    member = add_member(data, "  Grace Hopper ", "  Grace@Example.COM ")
    assert member["name"] == "Grace Hopper"
    assert member["email"] == "grace@example.com"


def test_add_member_accepts_officer_role():
    data = empty()
    assert add_member(data, "Alan Turing", "alan@example.com", "officer")["role"] == "officer"


@pytest.mark.parametrize(
    "name, email, role",
    [
        ("", "x@example.com", "member"),  # blank name
        ("   ", "x@example.com", "member"),  # name of only spaces
        ("Pat", "not-an-email", "member"),  # email without @
        ("Pat", "pat@example.com", "president"),  # unknown role
    ],
)
def test_add_member_rejects_bad_input(name, email, role):
    data = empty()
    with pytest.raises(ValueError):
        add_member(data, name, email, role)
    assert data["members"] == []


def test_add_member_rejects_duplicate_email_in_any_case():
    data = empty()
    add_member(data, "Ada Lovelace", "ada@example.com")
    with pytest.raises(ValueError):
        add_member(data, "Someone Else", "ADA@example.com")
    assert len(data["members"]) == 1


# ----- User story 2: list members --------------------------------------------


def test_list_members_sorted_by_name_ignoring_case():
    data = empty()
    add_member(data, "zoe", "z@example.com")
    add_member(data, "Adam", "a@example.com")
    add_member(data, "Maria", "m@example.com")
    assert [m["name"] for m in list_members(data)] == ["Adam", "Maria", "zoe"]


def test_list_members_can_filter_by_role():
    data = empty()
    add_member(data, "Adam", "a@example.com", "officer")
    add_member(data, "Bea", "b@example.com")
    add_member(data, "Cal", "c@example.com", "officer")
    assert [m["name"] for m in list_members(data, "officer")] == ["Adam", "Cal"]
    assert [m["name"] for m in list_members(data, "member")] == ["Bea"]


def test_list_members_empty_club_returns_empty_list():
    assert list_members(empty()) == []


def test_list_members_does_not_change_the_stored_order():
    data = empty()
    add_member(data, "Zed", "z@example.com")
    add_member(data, "Amy", "a@example.com")
    list_members(data)
    assert [m["name"] for m in data["members"]] == ["Zed", "Amy"]
