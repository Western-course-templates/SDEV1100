"""Behavior tests for the cleaned-up grades module. Do not change this file.

These tests import from grades.py (the cleaned-up file you create) using the
clear function names listed in README.md. Run them with:  python -m pytest
"""

import pytest

from grades import average, class_summary, drop_lowest, letter_grade, student_report

DATA = {
    "Ana": [88, 92, 79, 95],
    "Ben": [72, 65, 80, 70],
    "Cy": [95, 98, 100, 91],
    "Dee": [55, 62, 58, 70],
}


def test_average():
    assert average([80, 90, 100]) == 90
    assert average([]) == 0


def test_drop_lowest_removes_only_one_copy():
    assert drop_lowest([70, 50, 50, 90]) == [70, 50, 90]


def test_drop_lowest_short_lists_and_none():
    assert drop_lowest([42]) == [42]
    assert drop_lowest([]) == []
    assert drop_lowest(None) == []


def test_drop_lowest_does_not_change_the_original():
    scores = [3, 1, 2]
    drop_lowest(scores)
    assert scores == [3, 1, 2]


@pytest.mark.parametrize(
    "score, letter",
    [(95, "A"), (90, "A"), (89.9, "B"), (80, "B"), (75, "C"), (60, "D"), (59.9, "F"), (0, "F")],
)
def test_letter_grade(score, letter):
    assert letter_grade(score) == letter


def test_student_report_drops_lowest_by_default():
    assert student_report("Ana", DATA["Ana"]) == "Ana: 91.7 (A)"


def test_student_report_without_drop():
    assert student_report("Ana", DATA["Ana"], drop=False) == "Ana: 88.5 (B)"


def test_class_summary():
    assert class_summary(DATA) == {
        "class_average": 81.7,
        "top_student": "Cy",
        "letter_counts": {"A": 2, "C": 1, "D": 1},
    }


def test_class_summary_empty():
    assert class_summary({}) == {"class_average": 0, "top_student": None, "letter_counts": {}}
