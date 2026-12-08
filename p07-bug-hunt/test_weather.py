"""Tests for weather_stats.py. Do not change this file.

Each test builds a tiny CSV file so you can see exactly what the right answer is.
Run them from inside this folder with:  python -m pytest -v
"""

from weather_stats import (
    average_high,
    days_below_freezing,
    hottest_day,
    read_temps,
    report,
    temperature_range,
)

SMALL = "date,high,low\n2027-01-01,30,10\n2027-01-02,41,32\n2027-01-03,25,-4\n"
ROWS = [
    {"date": "2027-01-01", "high": 30, "low": 10},
    {"date": "2027-01-02", "high": 41, "low": 32},
    {"date": "2027-01-03", "high": 25, "low": -4},
]


def write(tmp_path, text):
    path = tmp_path / "temps.csv"
    path.write_text(text)
    return path


def test_read_temps_keeps_every_data_row(tmp_path):
    rows = read_temps(write(tmp_path, SMALL))
    assert [r["date"] for r in rows] == ["2027-01-01", "2027-01-02", "2027-01-03"]


def test_read_temps_converts_numbers(tmp_path):
    rows = read_temps(write(tmp_path, SMALL))
    assert rows[2] == {"date": "2027-01-03", "high": 25, "low": -4}


def test_read_temps_skips_blank_lines(tmp_path):
    rows = read_temps(write(tmp_path, SMALL + "\n\n"))
    assert len(rows) == 3


def test_average_high_keeps_decimals():
    rows = ROWS
    assert average_high(rows) == 32.0
    assert average_high([{"high": 30}, {"high": 31}]) == 30.5


def test_hottest_day():
    rows = ROWS
    assert hottest_day(rows) == "2027-01-02"


def test_days_below_freezing_is_strictly_below_32():
    rows = ROWS
    assert days_below_freezing(rows) == 2


def test_temperature_range_is_highest_high_minus_lowest_low():
    rows = ROWS
    assert temperature_range(rows) == 45


def test_report_for_the_sample_file():
    with open("expected_output.txt", encoding="utf-8") as f:
        expected = f.read().splitlines()
    assert report(read_temps("temps.csv")) == expected
