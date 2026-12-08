"""Tests for clubtracker/members.py. Do not change this file."""

import pytest

from clubtracker.members import add_member, find_member, list_members, remove_member


def empty():
    return {"members": [], "events": []}


def test_add_and_find():
    data = empty()
    add_member(data, " Ada ", "ADA@example.com")
    assert find_member(data, "ada@EXAMPLE.com") == {
        "name": "Ada",
        "email": "ada@example.com",
        "role": "member",
    }


@pytest.mark.parametrize(
    "name, email, role",
    [("", "a@b.c", "member"), ("Al", "nope", "member"), ("Al", "a@b.c", "boss")],
)
def test_add_rejects_bad_input(name, email, role):
    with pytest.raises(ValueError):
        add_member(empty(), name, email, role)


def test_add_rejects_duplicate():
    data = empty()
    add_member(data, "Ada", "ada@example.com")
    with pytest.raises(ValueError):
        add_member(data, "Other", "Ada@Example.com")


def test_list_sorted_and_filtered():
    data = empty()
    add_member(data, "zed", "z@x.com", "officer")
    add_member(data, "Amy", "a@x.com")
    assert [m["name"] for m in list_members(data)] == ["Amy", "zed"]
    assert [m["name"] for m in list_members(data, "officer")] == ["zed"]


def test_remove():
    data = empty()
    add_member(data, "Amy", "a@x.com")
    assert remove_member(data, "A@X.com") is True
    assert remove_member(data, "a@x.com") is False
    assert data["members"] == []
