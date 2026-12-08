"""Tests for clubtracker/events.py. Do not change this file."""

import pytest

from clubtracker.events import add_event, attendance_count, attendance_report, record_attendance
from clubtracker.members import add_member


@pytest.fixture
def data():
    d = {"members": [], "events": []}
    add_member(d, "Amy", "amy@x.com")
    add_member(d, "Bo", "bo@x.com")
    add_event(d, "Kickoff", "2027-01-21")
    add_event(d, "Hackathon", "2027-02-13")
    return d


@pytest.mark.parametrize(
    "title, date", [("", "2027-01-01"), ("Party", "01/02/2027"), ("Kickoff", "2027-03-01")]
)
def test_add_event_rejects_bad_input(data, title, date):
    with pytest.raises(ValueError):
        add_event(data, title, date)


def test_record_attendance_and_count(data):
    record_attendance(data, "kickoff", "AMY@x.com")
    record_attendance(data, "Kickoff", "amy@x.com")  # recording twice has no effect
    record_attendance(data, "Hackathon", "amy@x.com")
    assert attendance_count(data, "amy@x.com") == 2
    assert attendance_count(data, "bo@x.com") == 0


def test_record_attendance_errors(data):
    with pytest.raises(ValueError):
        record_attendance(data, "Nope", "amy@x.com")
    with pytest.raises(ValueError):
        record_attendance(data, "Kickoff", "nobody@x.com")


def test_attendance_report(data):
    record_attendance(data, "Kickoff", "bo@x.com")
    assert attendance_report(data) == [("Bo", 1), ("Amy", 0)]
